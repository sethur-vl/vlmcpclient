#!/usr/bin/env python3
"""
Test script for MCP Client
Verifies that all imports work correctly
"""

import asyncio
import sys
from pathlib import Path


def test_imports():
    """Test that all required modules can be imported."""
    try:
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        from anthropic import Anthropic
        from dotenv import load_dotenv

        print("✅ All imports successful!")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False


def test_client_creation():
    """Test that the MCPClient class can be created."""
    try:
        from client import MCPClient

        client = MCPClient()
        print("✅ MCPClient created successfully!")
        return True
    except Exception as e:
        print(f"❌ Client creation error: {e}")
        return False


async def test_basic_functionality():
    """Test basic async functionality."""
    try:
        from client import MCPClient

        client = MCPClient()
        await client.cleanup()
        print("✅ Basic async functionality works!")
        return True
    except Exception as e:
        print(f"❌ Async functionality error: {e}")
        return False


async def main():
    """Run all tests."""
    print("🧪 Testing MCP Client...")
    print("=" * 40)

    # Test imports
    if not test_imports():
        return False

    # Test client creation
    if not test_client_creation():
        return False

    # Test async functionality
    if not await test_basic_functionality():
        return False

    print("\n🎉 All tests passed! Client is ready to use.")
    print("\nTo use the client:")
    print("1. Copy env.example to .env and add your Claude API key")
    print("2. Run: python client.py <path_to_server_script>")

    return True


if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
