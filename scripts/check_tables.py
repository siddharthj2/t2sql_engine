from llm_service.db.postgres import PostgresManager
from dotenv import load_dotenv

load_dotenv("llm_service/.env")

db = PostgresManager()
query = """
SELECT table_schema, table_name 
FROM information_schema.tables 
WHERE table_schema NOT IN ('information_schema', 'pg_catalog');
"""
result = db.execute_query(query)
print("Tables in DB:", result)
