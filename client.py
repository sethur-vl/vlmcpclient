import asyncio
import os
from typing import Optional
from contextlib import AsyncExitStack

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from dotenv import load_dotenv

load_dotenv()  # load environment variables from .env


class MCPClient:
    def __init__(self):
        # Initialize session and client objects
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()

        # Load AI provider configuration from environment
        self.ai_provider = os.getenv("AI_PROVIDER", "claude").lower()
        self.ai_model = os.getenv("AI_MODEL", "claude-sonnet-4-20250514")
        self.max_tokens = int(os.getenv("AI_MAX_TOKENS", "1000"))

        # Initialize the appropriate AI client
        self.ai_client = self._initialize_ai_client()

    def _initialize_ai_client(self):
        """Initialize the appropriate AI client based on provider"""
        if self.ai_provider == "claude":
            try:
                from anthropic import Anthropic

                return Anthropic()
            except ImportError:
                raise ImportError(
                    "Anthropic package not installed. Run: pip install anthropic"
                )

        elif self.ai_provider == "openai":
            try:
                import openai

                return openai.OpenAI()
            except ImportError:
                raise ImportError(
                    "OpenAI package not installed. Run: pip install openai"
                )

        else:
            raise ValueError(
                f"Unsupported AI provider: {self.ai_provider}. Supported providers: claude, openai"
            )

    async def connect_to_server(self, server_script_path: str):
        """Connect to an MCP server

        Args:
            server_script_path: Path to the server script (.py or .js) or executable command
        """
        is_python = server_script_path.endswith(".py")
        is_js = server_script_path.endswith(".js")
        is_executable = not (is_python or is_js)

        if is_python:
            command = "python"
            args = [server_script_path]
        elif is_js:
            command = "node"
            args = [server_script_path]
        elif is_executable:
            # Treat as executable command
            command = server_script_path
            args = []
        else:
            raise ValueError(
                "Server script must be a .py or .js file or executable command"
            )

        server_params = StdioServerParameters(command=command, args=args, env=None)

        stdio_transport = await self.exit_stack.enter_async_context(
            stdio_client(server_params)
        )
        self.stdio, self.write = stdio_transport
        self.session = await self.exit_stack.enter_async_context(
            ClientSession(self.stdio, self.write)
        )

        await self.session.initialize()

        # List available tools
        response = await self.session.list_tools()
        tools = response.tools
        print("\nConnected to server with tools:", [tool.name for tool in tools])

    async def process_query(self, query: str) -> str:
        """Process a query using the configured AI provider and available tools"""
        messages = [{"role": "user", "content": query}]

        response = await self.session.list_tools()
        available_tools = [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.inputSchema,
            }
            for tool in response.tools
        ]

        # Initial AI API call
        response = await self._call_ai_api(messages, available_tools)

        # Process response and handle tool calls
        final_text = []

        for content in response.content:
            if content.type == "text":
                final_text.append(content.text)
            elif content.type == "tool_use":
                tool_name = content.name
                tool_args = content.input

                # Execute tool call
                result = await self.session.call_tool(tool_name, tool_args)
                final_text.append(f"[Calling tool {tool_name} with args {tool_args}]")
                final_text.append(f"Tool result: {result.content}")

                # Continue conversation with tool results
                if hasattr(content, "text") and content.text:
                    messages.append({"role": "assistant", "content": content.text})
                messages.append({"role": "user", "content": result.content})

                # Get next response from AI
                response = await self._call_ai_api(messages, [])

        return "\n".join(final_text)

    async def _call_ai_api(self, messages: list, tools: list = None):
        """Call the appropriate AI API based on provider"""
        if self.ai_provider == "claude":
            return self.ai_client.messages.create(
                model=self.ai_model,
                max_tokens=self.max_tokens,
                messages=messages,
                tools=tools or [],
            )

        elif self.ai_provider == "openai":
            # OpenAI uses different parameter names
            params = {
                "model": self.ai_model,
                "messages": messages,
                "max_tokens": self.max_tokens,
            }
            if tools:
                params["tools"] = tools
                params["tool_choice"] = "auto"

            return self.ai_client.chat.completions.create(**params)

        else:
            raise ValueError(f"Unsupported AI provider: {self.ai_provider}")

    async def chat_loop(self):
        """Run an interactive chat loop"""
        print(f"\nMCP Client Started!")
        print(f"AI Provider: {self.ai_provider.upper()}")
        print(f"AI Model: {self.ai_model}")
        print(f"Max Tokens: {self.max_tokens}")
        print("Type your queries or 'quit' to exit.")

        while True:
            try:
                query = input("\nQuery: ").strip()

                if query.lower() == "quit":
                    break

                response = await self.process_query(query)
                print("\n" + response)

            except Exception as e:
                print(f"\nError: {str(e)}")

    async def cleanup(self):
        """Clean up resources"""
        await self.exit_stack.aclose()


async def main():
    if len(sys.argv) < 2:
        print("Usage: python client.py <path_to_server_script>")
        sys.exit(1)

    client = MCPClient()
    try:
        await client.connect_to_server(sys.argv[1])
        await client.chat_loop()
    finally:
        await client.cleanup()


if __name__ == "__main__":
    import sys

    asyncio.run(main())
