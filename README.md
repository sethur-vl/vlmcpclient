# MCP Client

A flexible Python client for interacting with Model Context Protocol (MCP) servers using Claude or OpenAI.

## Features

- **Dual AI Provider Support**: Use Claude or OpenAI
- **Flexible Configuration**: Configure via environment variables
- **Connect to any MCP server** (Python or JavaScript)
- **Interactive chat interface**
- **Automatic tool discovery and execution**
- **Intelligent AI responses** with tool usage

## Quick Start

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Configure your AI provider in `.env`:**
```env
# Choose your AI provider
AI_PROVIDER=claude
AI_MODEL=claude-sonnet-4-20250514
AI_MAX_TOKENS=1000

# Set your API key
ANTHROPIC_API_KEY=your_api_key_here
```

3. **Run the client:**
```bash
python client.py <path_to_server_script>
```

## Supported AI Providers

### Claude (Default)
```env
AI_PROVIDER=claude
AI_MODEL=claude-sonnet-4-20250514
ANTHROPIC_API_KEY=your_key
```

### OpenAI
```env
AI_PROVIDER=openai
AI_MODEL=gpt-4o
OPENAI_API_KEY=your_key
```

## Installation

### Basic Installation
```bash
pip install -r requirements.txt
```

### Install Specific AI Providers
```bash
# For OpenAI
pip install openai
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


Use console script (if available):
```bash
python client.py visual-layer-mcp
```

### Interactive Commands

Once connected, you can:
- Ask questions about available tools
- Request data from the server
- Have natural conversations with your chosen AI provider
- Type `quit` to exit

## Configuration

### Environment Variables

Create a `.env` file with your configuration:

```env
# AI Provider Configuration
AI_PROVIDER=claude                       # claude, openai
AI_MODEL=claude-sonnet-4-20250514       # Model name for your provider
AI_MAX_TOKENS=1000                      # Maximum tokens per response

# API Keys (set the one for your chosen provider)
ANTHROPIC_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here
```

### Model Examples

**Claude Models:**
- `claude-sonnet-4-20250514` (latest)
- `claude-3-5-sonnet-20241022`
- `claude-3-haiku-20240307`

**OpenAI Models:**
- `gpt-4o`
- `gpt-4o-mini`
- `gpt-3.5-turbo`

## How It Works

1. **Connection**: Connects to the specified MCP server
2. **Tool Discovery**: Automatically discovers available tools
3. **AI Provider Selection**: Uses your configured AI provider
4. **Query Processing**: Sends your query to the chosen AI
5. **Tool Execution**: AI decides which tools to use and executes them
6. **Response**: Returns the final response with tool results

## Requirements

- Python 3.8+
- API key for your chosen AI provider
- MCP server to connect to
- Optional: Install specific AI provider packages as needed

## Architecture

- `MCPClient`: Main client class
- `connect_to_server()`: Establishes connection to MCP server
- `process_query()`: Processes queries using Claude AI
- `chat_loop()`: Interactive chat interface
- `cleanup()`: Proper resource cleanup

## Example Session

```
MCP Client Started!
AI Provider: CLAUDE
AI Model: claude-sonnet-4-20250514
Max Tokens: 1000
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

## Switching AI Providers

To switch between AI providers, simply update your `.env` file:

```env
# Switch to OpenAI
AI_PROVIDER=openai
AI_MODEL=gpt-4o
OPENAI_API_KEY=your_openai_key

# Switch back to Claude
AI_PROVIDER=claude
AI_MODEL=claude-sonnet-4-20250514
ANTHROPIC_API_KEY=your_anthropic_key
```

The client will automatically use the new provider on the next run. 