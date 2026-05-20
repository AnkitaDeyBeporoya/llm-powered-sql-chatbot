# LLM-Powered SQL Chatbot

A full-stack AI-powered chatbot application that converts natural language queries into SQL queries using Groq-hosted LLMs and retrieves customer data from a PostgreSQL database.

---

# Features

- Natural language to SQL conversion using LLM
- FastAPI backend
- ReactJS frontend
- PostgreSQL database
- Groq API integration (Llama 3.1)
- Dynamic SQL execution
- Logging and error handling
- CORS-enabled frontend/backend communication

---

# Tech Stack

## Backend
- FastAPI
- Python
- SQLAlchemy
- PostgreSQL
- Groq API

## Frontend
- ReactJS
- Axios

## AI Model
- Llama 3.1 (via Groq)

---

# Project Architecture

User Query
↓
React Frontend
↓
FastAPI Backend
↓
Groq LLM API
↓
SQL Query Generation
↓
PostgreSQL Database
↓
Results Returned to Frontend

---

# Database Schema

Table: customers

| Column | Type |
|---|---|
| customer_id | Integer |
| name | Text |
| gender | Text |
| location | Text |

---

# Sample Queries

- Show all female customers
- Show customers from Mumbai
- List male customers 

---

# Backend Setup

## 1. Navigate to backend

```bash
cd backend
```

## 2. Create virtual environment

```bash
python3 -m venv myenv
```

## 3. Activate environment

### Mac/Linux

```bash
source myenv/bin/activate
```

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 5. Add Groq API Key

Create `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

## 6. Run FastAPI server

```bash
uvicorn main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

# Frontend Setup

## 1. Navigate to frontend

```bash
cd frontend
```

## 2. Install dependencies

```bash
npm install
```

## 3. Start React app

```bash
npm start
```

Frontend runs on:

```text
http://localhost:3000
```

---

# API Endpoint

## POST `/chat`

### Request

```json
{
  "query": "Show all female customers"
}
```

### Response

```json
{
  "generated_sql": "SELECT * FROM customers WHERE gender='Female';",
  "results": [...]
}
```

---

# Future Improvements

- Chat history
- Authentication
- Streaming responses
- Multi-table SQL support
- Docker deployment

---

# Author
Ankita Dey