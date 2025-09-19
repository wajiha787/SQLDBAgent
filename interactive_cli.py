#!/usr/bin/env python3
"""
Interactive CLI for Google Gemini

A simple command-line interface that allows you to have conversations
with Google Gemini directly in the terminal.
"""

import os
import sys
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

def load_environment():
    """Load environment variables and initialize Gemini"""
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ Error: GOOGLE_API_KEY not found in .env file")
        print("Please make sure your .env file contains: GOOGLE_API_KEY=your_key_here")
        return None
    
    try:
        llm = ChatGoogleGenerativeAI(
            model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
            temperature=0.7,  # Slightly more creative for interactive chat
            google_api_key=api_key
        )
        return llm
    except Exception as e:
        print(f"❌ Error initializing Gemini: {e}")
        return None

def print_banner():
    """Print welcome banner"""
    print("=" * 60)
    print("🤖 Interactive Gemini CLI")
    print("=" * 60)
    print("Type your questions and press Enter to chat with Gemini!")
    print("Commands:")
    print("  /help     - Show this help message")
    print("  /clear    - Clear the conversation history")
    print("  /exit     - Exit the program")
    print("  /quit     - Exit the program")
    print("=" * 60)

def print_help():
    """Print help information"""
    print("\n📖 Help:")
    print("  • Just type your question and press Enter")
    print("  • Gemini will respond with helpful information")
    print("  • Use /clear to start a fresh conversation")
    print("  • Use /exit or /quit to leave")
    print("  • Press Ctrl+C to force quit if needed")
    print()

def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name == 'posix' else 'cls')

def main():
    """Main interactive loop"""
    # Load Gemini
    llm = load_environment()
    if not llm:
        return 1
    
    # Print banner
    print_banner()
    
    # Conversation history
    conversation_history = []
    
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
            elif user_input.lower() == '/clear':
                conversation_history = []
                clear_screen()
                print_banner()
                print("🧹 Conversation history cleared!")
                continue
            
            # Add user message to history
            conversation_history.append(f"Human: {user_input}")
            
            # Show thinking indicator
            print("🤔 Gemini is thinking...", end="", flush=True)
            
            try:
                # Create context from conversation history
                context = "\n".join(conversation_history[-10:])  # Keep last 10 exchanges
                
                # Get response from Gemini
                response = llm.invoke(context)
                gemini_response = response.content
                
                # Clear the thinking indicator
                print("\r" + " " * 30 + "\r", end="")
                
                # Add Gemini response to history
                conversation_history.append(f"Assistant: {gemini_response}")
                
                # Print response
                print(f"🤖 Gemini: {gemini_response}")
                
            except Exception as e:
                print(f"\r❌ Error getting response: {e}")
                # Remove the failed user input from history
                conversation_history.pop()
    
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
