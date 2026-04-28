from llm_service.agents.sql_execution.executor import SQLExecutor
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)

def test_store_query():
    executor = SQLExecutor()
    
    # The query from the screenshot
    sql = "SELECT s.s_store_id, s.s_store_name, s.s_number_employees FROM store s WHERE s.s_number_employees > 250;"
    
    print(f"\nExecuting SQL: {sql}")
    try:
        result = executor.execute(sql)
        print(f"Result Type: {type(result)}")
        print(f"Result Content: {result}")
        
        if isinstance(result, list) and len(result) == 0:
            print("\nCONCLUSION: The query returned no rows. The system is behaving correctly by saying 'no stores found'.")
        elif isinstance(result, str) and result.startswith("Error"):
            print(f"\nCONCLUSION: The query failed with error: {result}")
        else:
            print(f"\nCONCLUSION: The query returned {len(result)} rows.")
            
    except Exception as e:
        print(f"\nERROR: Execution crashed: {e}")

if __name__ == "__main__":
    test_store_query()
