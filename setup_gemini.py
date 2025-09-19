#!/usr/bin/env python3
"""
Setup script for SQL Agent with Google Gemini

This script helps you set up the SQL Agent project to use Google Gemini instead of OpenAI.
It will:
1. Check if required packages are installed
2. Create a .env file with your Gemini API key
3. Test the connection to Gemini API
"""

import os
import sys
import subprocess
from pathlib import Path

def check_package(package_name):
    """Check if a package is installed"""
    try:
        __import__(package_name)
        return True
    except ImportError:
        return False

def install_package(package_name):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        return True
    except subprocess.CalledProcessError:
        return False

def create_env_file():
    """Create .env file with Gemini API key"""
    env_path = Path(".env")
    
    if env_path.exists():
        print("✅ .env file already exists")
        return True
    
    print("\n🔑 Setting up Google Gemini API key...")
    print("Get your API key from: https://makersuite.google.com/app/apikey")
    
    api_key = input("Enter your Google Gemini API key: ").strip()
    
    if not api_key:
        print("❌ No API key provided. Please run this script again with a valid key.")
        return False
    
    # Create .env file
    env_content = f"""# Google Gemini API Configuration
GOOGLE_API_KEY={api_key}

# Optional: Specify which Gemini model to use
# Available models: gemini-1.5-flash, gemini-1.5-pro, gemini-1.0-pro
GEMINI_MODEL=gemini-1.5-flash
"""
    
    try:
        with open(env_path, 'w') as f:
            f.write(env_content)
        print("✅ .env file created successfully")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def test_gemini_connection():
    """Test connection to Gemini API"""
    print("\n🧪 Testing Gemini API connection...")
    
    try:
        from dotenv import load_dotenv
        from langchain_google_genai import ChatGoogleGenerativeAI
        
        load_dotenv()
        
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            print("❌ GOOGLE_API_KEY not found in .env file")
            return False
        
        llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            temperature=0,
            google_api_key=api_key
        )
        
        # Test with a simple query
        response = llm.invoke("Hello! Please respond with 'Gemini connection successful!'")
        print(f"✅ Gemini API test successful: {response.content}")
        return True
        
    except Exception as e:
        print(f"❌ Gemini API test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 SQL Agent Gemini Setup")
    print("=" * 40)
    
    # Check required packages
    required_packages = [
        ("dotenv", "python-dotenv"),
        ("langchain_google_genai", "langchain-google-genai"),
        ("langchain_community", "langchain-community"),
        ("sqlalchemy", "sqlalchemy")
    ]
    
    missing_packages = []
    for import_name, package_name in required_packages:
        if not check_package(import_name):
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"\n📦 Installing missing packages: {', '.join(missing_packages)}")
        for package in missing_packages:
            print(f"Installing {package}...")
            if not install_package(package):
                print(f"❌ Failed to install {package}")
                return False
        print("✅ All packages installed successfully")
    else:
        print("✅ All required packages are already installed")
    
    # Create .env file
    if not create_env_file():
        return False
    
    # Test Gemini connection
    if not test_gemini_connection():
        print("\n❌ Setup failed. Please check your API key and try again.")
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Run: python scripts/00_simple_llm.py")
    print("2. Run: python scripts/01_simple_agent.py")
    print("3. Run: python scripts/03_guardrailed_agent.py")
    print("4. Run: python scripts/04_complex_queries.py")
    print("\n⚠️  Skip scripts/02_risky_delete_demo.py unless you want to see dangerous patterns!")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
