#!/usr/bin/env python3
"""
Interactive SQL CLI with Google Gemini

A command-line interface that allows you to ask questions about the database
and get natural language responses with SQL query execution.
"""

import os
import sys
import re
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent

def load_environment():
    """Load environment variables and initialize Gemini with SQL capabilities"""
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ Error: GOOGLE_API_KEY not found in .env file")
        return None, None, None
    
    try:
        # Initialize Gemini
        llm = ChatGoogleGenerativeAI(
            model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
            temperature=0.1,  # Low temperature for accurate SQL generation
            google_api_key=api_key
        )
        
        # Initialize database
        db = SQLDatabase.from_uri("sqlite:///sql_agent_class.db")
        
        # Create SQL agent
        agent = create_sql_agent(
            llm=llm,
            toolkit=SQLDatabaseToolkit(db=db, llm=llm),
            agent_type="openai-tools",
            verbose=False  # Set to True if you want to see the agent's thinking process
        )
        
        return llm, agent, db
        
    except Exception as e:
        print(f"❌ Error initializing: {e}")
        return None, None, None

def print_banner():
    """Print welcome banner"""
    print("=" * 70)
    print("🗄️  Interactive SQL CLI with Google Gemini")
    print("=" * 70)
    print("Ask questions about the database and get natural language answers!")
    print("\nExample questions:")
    print("  • 'Show me all customers from APAC region'")
    print("  • 'What's the total revenue by product category?'")
    print("  • 'Which customer has the highest order value?'")
    print("  • 'How many orders were placed last month?'")
    print("\nCommands:")
    print("  /help     - Show this help message")
    print("  /tables   - Show all available tables")
    print("  /schema   - Show database schema")
    print("  /clear    - Clear the screen")
    print("  /exit     - Exit the program")
    print("=" * 70)

def print_help():
    """Print help information"""
    print("\n📖 Help:")
    print("  • Ask natural language questions about the database")
    print("  • Gemini will generate and execute SQL queries automatically")
    print("  • Use /tables to see available tables")
    print("  • Use /schema to see table structures")
    print("  • Use /clear to clear the screen")
    print("  • Use /exit to leave")
    print()

def show_tables(db):
    """Show available tables"""
    try:
        tables = db.get_usable_table_names()
        print(f"\n📊 Available tables ({len(tables)}):")
        for i, table in enumerate(tables, 1):
            print(f"  {i}. {table}")
        print()
    except Exception as e:
        print(f"❌ Error getting tables: {e}")

def show_schema(db):
    """Show database schema"""
    try:
        tables = db.get_usable_table_names()
        print("\n🏗️  Database Schema:")
        print("=" * 50)
        
        for table in tables:
            print(f"\n📋 Table: {table}")
            schema = db.get_table_info([table])
            # Extract just the CREATE TABLE statement
            lines = schema.split('\n')
            for line in lines:
                if line.strip().startswith('CREATE TABLE') or line.strip().startswith('id') or line.strip().startswith('name') or line.strip().startswith('email') or line.strip().startswith('order') or line.strip().startswith('product') or line.strip().startswith('payment') or line.strip().startswith('refund'):
                    print(f"  {line}")
        print("=" * 50)
    except Exception as e:
        print(f"❌ Error getting schema: {e}")

def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name == 'posix' else 'cls')

def main():
    """Main interactive loop"""
    # Load environment
    llm, agent, db = load_environment()
    if not llm or not agent or not db:
        return 1
    
    # Print banner
    print_banner()
    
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
                show_tables(db)
                continue
            elif user_input.lower() == '/schema':
                show_schema(db)
                continue
            elif user_input.lower() == '/clear':
                clear_screen()
                print_banner()
                continue
            
            # Show thinking indicator
            print("🤔 Gemini is analyzing your question and querying the database...", end="", flush=True)
            
            try:
                # Get response from SQL agent
                response = agent.invoke({"input": user_input})
                result = response["output"]
                
                # Clear the thinking indicator
                print("\r" + " " * 60 + "\r", end="")
                
                # Print response
                print(f"🤖 Gemini: {result}")
                
            except Exception as e:
                print(f"\r❌ Error: {e}")
    
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
