#!/usr/bin/env python3
"""
Test script for Google Gemini integration

This script tests the basic Gemini API connection and functionality
before running the full SQL agent examples.
"""

import os
from dotenv import load_dotenv

def test_gemini_basic():
    """Test basic Gemini API connection"""
    print("🧪 Testing Google Gemini API connection...")
    
    try:
        # Load environment variables
        load_dotenv()
        
        # Check if API key is set
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            print("❌ GOOGLE_API_KEY not found in .env file")
            print("Please create a .env file with your Gemini API key:")
            print("GOOGLE_API_KEY=your_key_here")
            return False
        
        # Import Gemini
        from langchain_google_genai import ChatGoogleGenerativeAI
        
        # Initialize Gemini
        llm = ChatGoogleGenerativeAI(
            model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
            temperature=0,
            google_api_key=api_key
        )
        
        # Test with a simple query
        print("Sending test query to Gemini...")
        response = llm.invoke("Hello! Please respond with 'Gemini connection successful!'")
        
        print(f"✅ Gemini response: {response.content}")
        return True
        
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Please install required packages:")
        print("pip install langchain-google-genai python-dotenv")
        return False
    except Exception as e:
        print(f"❌ Gemini API test failed: {e}")
        return False

def test_sql_database():
    """Test SQLite database connection"""
    print("\n🗄️  Testing SQLite database connection...")
    
    try:
        from langchain_community.utilities import SQLDatabase
        
        # Test database connection
        db = SQLDatabase.from_uri("sqlite:///sql_agent_class.db")
        
        # Get table info
        tables = db.get_table_names()
        print(f"✅ Database connected. Found {len(tables)} tables: {tables}")
        
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 SQL Agent Gemini Integration Test")
    print("=" * 50)
    
    # Test Gemini API
    gemini_ok = test_gemini_basic()
    
    # Test database
    db_ok = test_sql_database()
    
    if gemini_ok and db_ok:
        print("\n🎉 All tests passed! You're ready to run the SQL agent examples.")
        print("\nNext steps:")
        print("1. python scripts/00_simple_llm.py")
        print("2. python scripts/01_simple_agent.py")
        print("3. python scripts/03_guardrailed_agent.py")
        print("4. python scripts/04_complex_queries.py")
    else:
        print("\n❌ Some tests failed. Please fix the issues above before proceeding.")
        return False
    
    return True

if __name__ == "__main__":
    main()
