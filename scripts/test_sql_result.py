from llm_service.orchestration.pipeline import ChatPipeline
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)

def test_sql_result():
    pipeline = ChatPipeline()
    session_id = "test_sql_session"
    
    print("\n=== Test: Store Query ===")
    query = "tell me stores where employee are greater than 250"
    result = pipeline.process(query, session_id=session_id)
    
    print(f"Response: {result['response']}")
    print(f"SQL: {result['sql']}")
    print(f"Data: {result['data']}")
    
    if result['sql'] == "DONE":
        print("\nFAILURE: SQL query is 'DONE' (overwritten).")
    elif result['sql'] and "SELECT" in result['sql']:
        print("\nSUCCESS: SQL query preserved.")
    else:
        print("\nFAILURE: SQL query missing or invalid.")

if __name__ == "__main__":
    test_sql_result()
