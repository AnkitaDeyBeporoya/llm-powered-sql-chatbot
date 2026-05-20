from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import text
import logging

from database import SessionLocal
from llm import generate_sql

app = FastAPI()

# Logging
logging.basicConfig(level=logging.INFO)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str

@app.get("/")
def home():
    return {"message": "LLM SQL Chatbot API Running"}

@app.post("/chat")
def chat(request: QueryRequest):

    user_query = request.query

    try:
        sql_query = generate_sql(user_query)

        logging.info(f"User Query: {user_query}")
        logging.info(f"Generated SQL: {sql_query}")

        if not sql_query.lower().startswith("select"):
            return {
                "error": "Please check the query"
            }


        db = SessionLocal()

        result = db.execute(text(sql_query))

        rows = result.fetchall()

        data = [dict(row._mapping) for row in rows]

        return {
            "user_query": user_query,
            "generated_sql": sql_query,
            "results": data
        }

    except Exception as e:
        logging.error(str(e))

        return {
            "error": str(e)
        }