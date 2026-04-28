from llm_service.db.postgres import PostgresManager
from dotenv import load_dotenv
import os

# Load env from llm_service/.env
load_dotenv("llm_service/.env")

print(f"Host: {os.getenv('POSTGRES_HOST')}")
print(f"User: {os.getenv('POSTGRES_USER')}")
print(f"DB: {os.getenv('POSTGRES_DB')}")

try:
    db = PostgresManager()
    conn = db.get_connection()
    print("Successfully connected to PostgreSQL!")
    
    # Test query
    print("Running test query...")
    result = db.execute_query("SELECT 1 as test")
    print(f"Query Result: {result}")
    
    conn.close()
except Exception as e:
    print("Connection failed:")
    print(e)
