#!/usr/bin/env python3
"""
FastAPI Server for SQL Agent

REST API implementation of the SQL agent that allows natural language
queries to be processed and executed securely against the database.

Endpoints:
- POST /query - Submit a natural language query
- GET /tables - Get list of available tables
- GET /schema - Get database schema
- GET /health - Health check endpoint
"""

import os
import re
import sqlalchemy
from typing import Optional, List, Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import BaseTool
from langchain.agents import initialize_agent, AgentType
from langchain_community.utilities import SQLDatabase
from langchain.schema import SystemMessage

# Load environment variables
load_dotenv()

# Database Configuration
DB_URL = "sqlite:///sql_agent_class.db"

# Create Database Engine
engine = sqlalchemy.create_engine(DB_URL)

# Initialize FastAPI app
app = FastAPI(
    title="SQL Agent API",
    description="REST API for natural language SQL queries using Google Gemini",
    version="1.0.0"
)

# Add CORS middleware to allow frontend/CLI clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database Schema Inspection
db = SQLDatabase.from_uri(
    DB_URL, 
    include_tables=["customers", "orders", "order_items", "products", "refunds", "payments"]
)

schema_context = db.get_table_info()
system = f"You are a careful analytics engineer for SQLite. Use only these tables.\n\n{schema_context}"

# Initialize Language Model
llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
    temperature=0,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)


class QueryInput(BaseModel):
    """Input validation for SQL query tool"""
    sql: str = Field(description="A single read-only SELECT statement, bounded with LIMIT when returning many rows.")


class SafeSQLTool(BaseTool):
    """
    SECURE SQL Tool - Only Allows Read-Only SELECT Operations
    
    Implements multiple layers of security to prevent dangerous SQL operations.
    """
    name: str = "execute_sql"
    description: str = "Execute exactly one SELECT statement; DML/DDL is forbidden."
    args_schema: type[BaseModel] = QueryInput

    def _run(self, sql: str) -> str | dict:
        """Execute SQL with comprehensive security validation"""
        # Clean and normalize input
        s = sql.strip().rstrip(";")

        # Dangerous operation detection
        if re.search(r"\b(INSERT|UPDATE|DELETE|DROP|TRUNCATE|ALTER|CREATE|REPLACE)\b", s, re.I):
            return "ERROR: write operations are not allowed."

        # Multiple statement prevention
        if ";" in s:
            return "ERROR: multiple statements are not allowed."

        # Whitelist validation
        if not re.match(r"(?is)^\s*select\b", s):
            return "ERROR: only SELECT statements are allowed."

        # Automatic LIMIT injection
        if not re.search(r"\blimit\s+\d+\b", s, re.I) and not re.search(
            r"\bcount\(|\bgroup\s+by\b|\bsum\(|\bavg\(|\bmax\(|\bmin\(", s, re.I
        ):
            s += " LIMIT 200"

        # Safe SQL execution
        try:
            with engine.connect() as conn:
                result = conn.exec_driver_sql(s)
                rows = result.fetchall()
                cols = list(result.keys()) if result.keys() else []
                return {"columns": cols, "rows": [list(r) for r in rows]}
        except Exception as e:
            return f"ERROR: {e}"

    def _arun(self, *args, **kwargs):
        """Async version - not implemented"""
        raise NotImplementedError


# Create Safe Tool Instance
safe_tool = SafeSQLTool()

# Create Secure Agent
agent = initialize_agent(
    tools=[safe_tool],
    llm=llm,
    agent=AgentType.OPENAI_FUNCTIONS,
    verbose=False,
    agent_kwargs={"system_message": SystemMessage(content=system)}
)


# Pydantic models for API requests/responses
class QueryRequest(BaseModel):
    """Request model for natural language queries"""
    query: str = Field(..., description="Natural language question about the database")
    max_results: Optional[int] = Field(None, description="Maximum number of results to return")


class QueryResponse(BaseModel):
    """Response model for query results"""
    query: str
    answer: str
    success: bool
    error: Optional[str] = None


class TablesResponse(BaseModel):
    """Response model for tables list"""
    tables: List[str]
    count: int


class SchemaResponse(BaseModel):
    """Response model for schema information"""
    schema: str


class HealthResponse(BaseModel):
    """Response model for health check"""
    status: str
    database: str
    model: str


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        database=DB_URL,
        model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    )


@app.get("/tables", response_model=TablesResponse)
async def get_tables():
    """Get list of available database tables"""
    try:
        tables = db.get_usable_table_names()
        return TablesResponse(tables=tables, count=len(tables))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting tables: {str(e)}")


@app.get("/schema", response_model=SchemaResponse)
async def get_schema():
    """Get database schema information"""
    try:
        schema = db.get_table_info()
        return SchemaResponse(schema=schema)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting schema: {str(e)}")


@app.post("/query", response_model=QueryResponse)
async def query_database(request: QueryRequest):
    """
    Submit a natural language query to the SQL agent
    
    The agent will:
    1. Convert your question into SQL
    2. Execute the query securely
    3. Return a natural language answer with the results
    """
    if not request.query or not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    try:
        # Invoke the agent with the user's query
        response = agent.invoke({"input": request.query})
        answer = response["output"]
        
        # Check if the response indicates an error
        success = not answer.startswith("ERROR:")
        error = None if success else answer
        
        return QueryResponse(
            query=request.query,
            answer=answer if success else "",
            success=success,
            error=error
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing query: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    
    # Get port from environment or default to 8000
    port = int(os.getenv("API_PORT", 8000))
    
    print("=" * 70)
    print("🚀 Starting SQL Agent API Server")
    print("=" * 70)
    print(f"📍 API will be available at: http://localhost:{port}")
    print(f"📚 API Documentation: http://localhost:{port}/docs")
    print(f"🗄️  Database: {DB_URL}")
    print(f"🤖 Model: {os.getenv('GEMINI_MODEL', 'gemini-1.5-flash')}")
    print("=" * 70)
    
    uvicorn.run(app, host="0.0.0.0", port=port)

