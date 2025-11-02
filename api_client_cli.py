#!/usr/bin/env python3
"""
API Client CLI for SQL Agent

A command-line interface that interacts with the SQL Agent API.
This allows testing the API implementation.

Usage:
    python api_client_cli.py
"""

import os
import sys
import requests
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")


def print_banner():
    """Print welcome banner"""
    print("=" * 70)
    print("🌐 SQL Agent API Client CLI")
    print("=" * 70)
    print(f"📡 Connected to: {API_BASE_URL}")
    print("Ask questions about the database using the API!")
    print("\nExample questions:")
    print("  • 'Show me all customers from APAC region'")
    print("  • 'What's the total revenue by product category?'")
    print("  • 'Which customer has the highest order value?'")
    print("\nCommands:")
    print("  /help     - Show this help message")
    print("  /tables   - Show all available tables")
    print("  /schema   - Show database schema")
    print("  /health   - Check API health")
    print("  /clear    - Clear the screen")
    print("  /exit     - Exit the program")
    print("=" * 70)


def print_help():
    """Print help information"""
    print("\n📖 Help:")
    print("  • Ask natural language questions about the database")
    print("  • Questions are sent to the API which processes them")
    print("  • Use /tables to see available tables")
    print("  • Use /schema to see table structures")
    print("  • Use /health to check API status")
    print("  • Use /exit to leave")
    print()


def check_api_health() -> bool:
    """Check if API is available"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            health = response.json()
            print(f"\n✅ API is healthy")
            print(f"   Database: {health.get('database', 'N/A')}")
            print(f"   Model: {health.get('model', 'N/A')}")
            return True
        else:
            print(f"\n❌ API health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Cannot connect to API at {API_BASE_URL}")
        print("   Make sure the API server is running:")
        print("   python api_server.py")
        return False
    except Exception as e:
        print(f"\n❌ Error checking API health: {e}")
        return False


def get_tables():
    """Get list of available tables from API"""
    try:
        response = requests.get(f"{API_BASE_URL}/tables", timeout=10)
        if response.status_code == 200:
            data = response.json()
            tables = data.get("tables", [])
            count = data.get("count", 0)
            print(f"\n📊 Available tables ({count}):")
            for i, table in enumerate(tables, 1):
                print(f"  {i}. {table}")
            print()
        else:
            print(f"\n❌ Error getting tables: {response.status_code}")
    except Exception as e:
        print(f"\n❌ Error: {e}")


def get_schema():
    """Get database schema from API"""
    try:
        response = requests.get(f"{API_BASE_URL}/schema", timeout=10)
        if response.status_code == 200:
            data = response.json()
            schema = data.get("schema", "")
            print("\n🏗️  Database Schema:")
            print("=" * 50)
            print(schema)
            print("=" * 50)
        else:
            print(f"\n❌ Error getting schema: {response.status_code}")
    except Exception as e:
        print(f"\n❌ Error: {e}")


def query_api(query: str) -> Optional[str]:
    """Send query to API and return response"""
    try:
        payload = {"query": query}
        response = requests.post(
            f"{API_BASE_URL}/query",
            json=payload,
            timeout=30  # Longer timeout for agent processing
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success", False):
                return data.get("answer", "")
            else:
                error = data.get("error", "Unknown error")
                return f"❌ Error: {error}"
        else:
            error_detail = response.json().get("detail", "Unknown error") if response.headers.get("content-type", "").startswith("application/json") else response.text
            return f"❌ API Error ({response.status_code}): {error_detail}"
    except requests.exceptions.Timeout:
        return "❌ Request timed out. The query may be too complex."
    except requests.exceptions.ConnectionError:
        return f"❌ Cannot connect to API at {API_BASE_URL}. Is the server running?"
    except Exception as e:
        return f"❌ Error: {e}"


def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name == 'posix' else 'cls')


def main():
    """Main interactive loop"""
    print_banner()
    
    # Check API health on startup
    if not check_api_health():
        print("\n⚠️  Continuing anyway, but API may not be available.")
        input("Press Enter to continue or Ctrl+C to exit...")
    
    try:
        while True:
            # Get user input
            try:
                user_input = input("\n💬 You: ").strip()
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except EOFError:
                print("\n\n👋 Goodbye!")
                break
            
            # Handle empty input
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() in ['/exit', '/quit']:
                print("👋 Goodbye!")
                break
            elif user_input.lower() == '/help':
                print_help()
                continue
            elif user_input.lower() == '/tables':
                get_tables()
                continue
            elif user_input.lower() == '/schema':
                get_schema()
                continue
            elif user_input.lower() == '/health':
                check_api_health()
                continue
            elif user_input.lower() == '/clear':
                clear_screen()
                print_banner()
                continue
            
            # Show thinking indicator
            print("🤔 Sending query to API...", end="", flush=True)
            
            # Query the API
            result = query_api(user_input)
            
            # Clear the thinking indicator
            print("\r" + " " * 60 + "\r", end="")
            
            # Print response
            if result:
                print(f"🤖 API Response: {result}")
            else:
                print("❌ No response from API")
    
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())

