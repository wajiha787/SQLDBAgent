#!/usr/bin/env python3
"""
Chat Launcher - Choose your Gemini interface

This script helps you choose between different Gemini interfaces:
1. Basic chat (just conversation with Gemini)
2. SQL chat (conversation + database queries)
"""

import sys
import subprocess
import os

def print_menu():
    """Print the main menu"""
    print("=" * 60)
    print("🤖 Gemini Chat Interface Launcher")
    print("=" * 60)
    print("Choose your interface:")
    print()
    print("1. 💬 Basic Chat")
    print("   - Simple conversation with Gemini")
    print("   - No database access")
    print("   - Good for general questions and chat")
    print()
    print("2. 🗄️  SQL Chat")
    print("   - Chat with Gemini + Database queries")
    print("   - Ask questions about your data")
    print("   - Natural language to SQL conversion")
    print()
    print("3. ❌ Exit")
    print("=" * 60)

def run_basic_chat():
    """Run the basic interactive CLI"""
    print("🚀 Starting Basic Chat...")
    print("(Type /help for commands, /exit to quit)")
    print("-" * 40)
    try:
        subprocess.run([sys.executable, "interactive_cli.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running basic chat: {e}")
    except KeyboardInterrupt:
        print("\n👋 Basic chat ended.")

def run_sql_chat():
    """Run the SQL interactive CLI"""
    print("🚀 Starting SQL Chat...")
    print("(Type /help for commands, /exit to quit)")
    print("-" * 40)
    try:
        subprocess.run([sys.executable, "sql_cli.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running SQL chat: {e}")
    except KeyboardInterrupt:
        print("\n👋 SQL chat ended.")

def main():
    """Main launcher function"""
    while True:
        try:
            print_menu()
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == "1":
                run_basic_chat()
            elif choice == "2":
                run_sql_chat()
            elif choice == "3":
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please enter 1, 2, or 3.")
                input("Press Enter to continue...")
                os.system('clear' if os.name == 'posix' else 'cls')
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except EOFError:
            print("\n\n👋 Goodbye!")
            break

if __name__ == "__main__":
    main()
