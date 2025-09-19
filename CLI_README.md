# 🤖 Interactive Gemini CLI Tools

This directory contains interactive command-line interfaces for chatting with Google Gemini.

## 🚀 Quick Start

### Option 1: Use the Launcher (Recommended)
```bash
source .venv/bin/activate
python chat.py
```

### Option 2: Direct Access
```bash
# Basic chat (conversation only)
source .venv/bin/activate
python interactive_cli.py

# SQL chat (conversation + database queries)
source .venv/bin/activate
python sql_cli.py
```

## 📋 Available Tools

### 1. 💬 Basic Chat (`interactive_cli.py`)
- Simple conversation with Gemini
- No database access
- Perfect for general questions, coding help, explanations, etc.

**Commands:**
- `/help` - Show help
- `/clear` - Clear conversation history
- `/exit` or `/quit` - Exit

### 2. 🗄️ SQL Chat (`sql_cli.py`)
- Chat with Gemini + Database queries
- Ask natural language questions about your data
- Automatic SQL generation and execution

**Commands:**
- `/help` - Show help
- `/tables` - Show available database tables
- `/schema` - Show database schema
- `/clear` - Clear screen
- `/exit` or `/quit` - Exit

**Example Questions:**
- "Show me all customers from APAC region"
- "What's the total revenue by product category?"
- "Which customer has the highest order value?"
- "How many orders were placed last month?"

### 3. 🎯 Launcher (`chat.py`)
- Interactive menu to choose between Basic and SQL chat
- Easy switching between interfaces

## 🔧 Setup Requirements

Make sure you have:
1. ✅ Virtual environment activated: `source .venv/bin/activate`
2. ✅ Gemini API key in `.env` file
3. ✅ Dependencies installed: `pip install -r requirements.txt`

## 💡 Tips

- **Basic Chat**: Great for general AI assistance, coding help, explanations
- **SQL Chat**: Perfect for data analysis, business intelligence questions
- Use **Ctrl+C** to force quit if needed
- Commands are case-insensitive
- Empty input is ignored (just press Enter to continue)

## 🎯 Example Usage

### Basic Chat Example:
```
💬 You: Explain machine learning in simple terms
🤖 Gemini: Machine learning is like teaching a computer to recognize patterns...

💬 You: /help
📖 Help: [shows help information]

💬 You: /exit
👋 Goodbye!
```

### SQL Chat Example:
```
💬 You: /tables
📊 Available tables (6):
  1. customers
  2. order_items
  3. orders
  4. payments
  5. products
  6. refunds

💬 You: Show me the top 3 customers by total spending
🤖 Gemini: [analyzes database and returns results]

💬 You: /exit
👋 Goodbye!
```

## 🛠️ Troubleshooting

**"ModuleNotFoundError"**
- Make sure virtual environment is activated: `source .venv/bin/activate`

**"GOOGLE_API_KEY not found"**
- Check your `.env` file contains: `GOOGLE_API_KEY=your_key_here`

**"unable to open database file"**
- Make sure you're running from the correct directory
- Check that `sql_agent_class.db` exists

**Connection errors**
- Verify your internet connection
- Check your Gemini API key is valid
