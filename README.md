# 🤖 SQL Agent with Google Gemini

A comprehensive SQL agent system that uses Google Gemini AI to provide natural language interface for database queries. This project demonstrates the integration of LangChain with Google's Gemini API for intelligent SQL query generation and execution.

## 🎯 Project Overview

This project implements a secure SQL agent that can:
- Convert natural language questions into SQL queries
- Execute queries against a SQLite database
- Provide intelligent responses with data analysis
- Include multiple security layers to prevent malicious queries
- Offer REST API, programmatic, and interactive CLI interfaces

## 🚀 Features

### Core Functionality
- **REST API**: FastAPI-based API server for programmatic access
- **Natural Language to SQL**: Ask questions in plain English, get SQL results
- **Google Gemini Integration**: Uses Google's latest Gemini AI model
- **Security First**: Multiple layers of protection against SQL injection
- **Interactive CLI**: Command-line interface for real-time interaction (direct and API-based)
- **Educational Examples**: Progressive examples from basic to advanced

### Security Features
- ✅ Input validation using regex patterns
- ✅ Whitelist approach - only SELECT statements allowed
- ✅ Automatic LIMIT injection to prevent large result sets
- ✅ SQL injection protection through pattern matching
- ✅ Multiple statement prevention
- ✅ Comprehensive error handling

## 📁 Project Structure

```
sqlagent/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── .env.example                # Environment variables template
├── .gitignore                  # Git ignore rules
├── sql_agent_class.db          # Sample SQLite database
├── sql_agent_seed.sql          # Database schema and seed data
├── test_gemini.py              # Integration test script
├── api_server.py               # FastAPI REST API server
├── api_client_cli.py            # CLI client for API testing
├── interactive_cli.py          # Basic chat CLI
├── sql_cli.py                  # SQL-powered chat CLI (direct)
├── chat.py                     # Main launcher script
└── scripts/                    # Educational SQL agent examples
    ├── 00_simple_llm.py        # Basic LLM demo
    ├── 01_simple_agent.py      # Simple SQL agent
    ├── 02_risky_delete_demo.py # Dangerous patterns (educational)
    ├── 03_guardrailed_agent.py # Secure implementation
    ├── 04_complex_queries.py   # Advanced analytics
    └── reset_db.py             # Database reset utility
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- Google Gemini API key
- Basic understanding of SQL and Python

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/ajwa-asghar/sqlagent.git
   cd sqlagent
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your Google Gemini API key:
   # GOOGLE_API_KEY=your_gemini_api_key_here
   ```

5. **Get your Gemini API key**
   - Visit: https://makersuite.google.com/app/apikey
   - Create a new API key
   - Add it to your `.env` file

6. **Test the setup**
   ```bash
   python test_gemini.py
   ```

## 🎮 Usage

### REST API (Recommended for Integration)

**1. Start the API server:**
```bash
python api_server.py
```

The API will start on `http://localhost:8000` (or port specified in `API_PORT` env var).

**2. Access API documentation:**
- Interactive API docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

**3. Test with the API client CLI:**
```bash
python api_client_cli.py
```

**4. Use the API programmatically:**
```python
import requests

# Submit a query
response = requests.post(
    "http://localhost:8000/query",
    json={"query": "Show me all customers from APAC region"}
)
result = response.json()
print(result["answer"])
```

**Available API Endpoints:**
- `POST /query` - Submit natural language query
- `GET /tables` - Get list of available tables
- `GET /schema` - Get database schema
- `GET /health` - Health check

### Interactive CLI (Direct Access)

**Start the main launcher:**
```bash
python chat.py
```

Choose between:
1. **Basic Chat** - General conversation with Gemini
2. **SQL Chat** - Database queries with natural language (direct agent access)

### Direct Script Execution

**Basic SQL Agent:**
```bash
python scripts/01_simple_agent.py
```

**Secure SQL Agent:**
```bash
python scripts/03_guardrailed_agent.py
```

**Advanced Analytics:**
```bash
python scripts/04_complex_queries.py
```

### Example Queries

**Natural Language Questions:**
- "Show me all customers from APAC region"
- "What's the total revenue by product category?"
- "Which customer has the highest order value?"
- "How many orders were placed last month?"

## 🗄️ Database Schema

The included SQLite database contains realistic e-commerce data:

### Tables
- **`customers`** - Customer information (id, name, email, created_at, region)
- **`orders`** - Order records (id, customer_id, order_date, status)
- **`order_items`** - Line items (id, order_id, product_id, quantity, unit_price_cents)
- **`products`** - Product catalog (id, name, category, description)
- **`payments`** - Payment records (id, order_id, amount_cents, method)
- **`refunds`** - Refund tracking (id, order_id, amount_cents, reason)

### Sample Business Metrics
- **Revenue calculation**: `sum(quantity * unit_price_cents) - refunds.amount_cents`
- **Customer lifetime value**: Total revenue per customer minus refunds
- **Product performance**: Revenue and units sold by product/category

## 🔒 Security Implementation

### Multi-Layer Security Approach

1. **Input Validation**
   ```python
   # Only allow SELECT statements
   if not re.match(r"(?is)^\s*select\b", sql_query):
       return "ERROR: only SELECT statements are allowed."
   ```

2. **Dangerous Operation Prevention**
   ```python
   # Block destructive operations
   if re.search(r"\b(INSERT|UPDATE|DELETE|DROP|TRUNCATE)\b", sql_query, re.I):
       return "ERROR: write operations are not allowed."
   ```

3. **Result Set Limiting**
   ```python
   # Automatic LIMIT injection
   if not re.search(r"\blimit\s+\d+\b", sql_query, re.I):
       sql_query += " LIMIT 200"
   ```

## 🧪 Testing

### Run Integration Tests
```bash
python test_gemini.py
```

### Test Individual Components
```bash
# Test basic LLM
python scripts/00_simple_llm.py

# Test SQL agent
python scripts/01_simple_agent.py

# Test secure agent
python scripts/03_guardrailed_agent.py
```

## 📚 Educational Value

This project demonstrates:

1. **AI Integration**: How to integrate Google Gemini with LangChain
2. **SQL Security**: Best practices for secure SQL agent implementation
3. **Natural Language Processing**: Converting human language to SQL
4. **Error Handling**: Comprehensive error management and user feedback
5. **CLI Development**: Building interactive command-line interfaces

## 🔧 Troubleshooting

### Common Issues

**"ModuleNotFoundError"**
```bash
# Ensure virtual environment is activated
source .venv/bin/activate
pip install -r requirements.txt
```

**"GOOGLE_API_KEY not found"**
```bash
# Check .env file exists and contains your API key
cat .env
```

**"unable to open database file"**
```bash
# Ensure you're in the correct directory
pwd
ls -la sql_agent_class.db
```

**Connection errors**
- Verify internet connection
- Check API key validity
- Ensure Gemini API is enabled in your Google Cloud project

## 🛡️ Security Considerations

### Production Deployment
- ❌ **NEVER** use the dangerous patterns from script 02 in production
- ✅ Always use read-only database users for analytics agents
- ✅ Implement comprehensive logging and monitoring
- ✅ Regular security audits and testing
- ✅ Schema-based access controls and table restrictions

### Risk Mitigation
- **Database isolation**: Use dedicated analytics databases
- **User permissions**: Implement least-privilege access
- **Monitoring**: Log all agent queries and results
- **Rate limiting**: Prevent resource exhaustion attacks

## 📄 License

This project is for educational purposes. Please reference this repository when using the patterns in your own projects.

## 🤝 Contributing

Contributions that enhance the learning experience are welcome:
- Documentation improvements
- Security enhancements
- Additional analytics examples
- Better error handling

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the comprehensive inline documentation in each script
3. Test with simple queries first before attempting complex analytics

---

**🎯 Remember**: This project demonstrates the progression from dangerous to secure SQL agent implementations. Start with the basics, understand the risks, then build robust, production-ready solutions.