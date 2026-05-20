from llm import generate_sql

query = "Show all female customers from Mumbai"

sql = generate_sql(query)

print(sql)