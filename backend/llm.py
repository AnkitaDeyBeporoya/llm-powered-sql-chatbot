import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_sql(user_query):

    prompt = f"""
        You are an expert PostgreSQL assistant.

        Convert the user's natural language query into ONLY SQL.

        DATABASE:
        Table name: customers

        Columns:
        - customer_id
        - name
        - gender
        - location

        RULES:
        1. Return ONLY SQL
        2. Do NOT explain anything
        3. Use PostgreSQL syntax
        4. Only generate SELECT queries
        5. Never generate DELETE, DROP, UPDATE, INSERT

        EXAMPLES:

        User: Show all female customers
        SQL:
        SELECT * FROM customers WHERE gender = 'Female';

        User: Show customers from Mumbai
        SQL:
        SELECT * FROM customers WHERE location = 'Mumbai';

        User: List male customers from Kolkata
        SQL:
        SELECT * FROM customers
        WHERE gender = 'Male'
        AND location = 'Kolkata';

        Now convert this:

        User: {user_query}

        SQL:
        """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    sql_query = response.choices[0].message.content.strip()

    return sql_query