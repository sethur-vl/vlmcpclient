# MCP Client

A Python client for interacting with Model Context Protocol (MCP) servers using Claude AI.

## Features

- Connect to any MCP server (Python or JavaScript)
- Interactive chat interface
- Automatic tool discovery and execution
- Claude AI integration for intelligent responses

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables in `.env`:
```env
ANTHROPIC_API_KEY=your_claude_api_key_here
```

## Usage

### Basic Usage

```bash
python client.py <path_to_server_script>
```

### Examples

Connect to the Visual Layer MCP server:
```bash
python client.py ../mcp-server/mcp_server/server.py
```

Connect to a JavaScript MCP server:
```bash
python client.py ../some-server/server.js
```

### Interactive Commands

Once connected, you can:
- Ask questions about available tools
- Request data from the server
- Have natural conversations with Claude AI
- Type `quit` to exit

## How It Works

1. **Connection**: Connects to the specified MCP server
2. **Tool Discovery**: Automatically discovers available tools
3. **Query Processing**: Sends your query to Claude AI
4. **Tool Execution**: Claude decides which tools to use and executes them
5. **Response**: Returns the final response with tool results

## Requirements

- Python 3.8+
- Claude API key
- MCP server to connect to

## Architecture

- `MCPClient`: Main client class
- `connect_to_server()`: Establishes connection to MCP server
- `process_query()`: Processes queries using Claude AI
- `chat_loop()`: Interactive chat interface
- `cleanup()`: Proper resource cleanup

## Example Session

```
MCP Client Started!
Type your queries or 'quit' to exit.

Connected to server with tools: ['get_all_datasets', 'health_check', 'get_dataset_info', 'search_by_labels']

Query: What datasets do you have available?
[Calling tool get_all_datasets with args {}]
Found 3 datasets:
Dataset 1:
ID: dataset_123
Name: My Image Dataset
Description: Collection of labeled images
...
``` 