from llm_service.db.postgres import PostgresManager

class SQLExecutor:
    def __init__(self):
        self.db = PostgresManager()

    def execute(self, query: str):
        # Basic safety check (very primitive)
        if "DROP" in query.upper() or "DELETE" in query.upper() or "UPDATE" in query.upper() or "INSERT" in query.upper():
            return {"error": "Unsafe query detected. Read-only access allowed."}
        
        try:
            return self.db.execute_query(query)
        except Exception as e:
            return {"error": str(e)}
