import sys
import os

# Add project root to path
sys.path.append(os.getcwd())

from llm_service.orchestration.pipeline import ChatPipeline
from dotenv import load_dotenv

# Load env from llm_service/.env
load_dotenv("llm_service/.env")

def test_flow():
    print("Initializing Pipeline...")
    try:
        pipeline = ChatPipeline()
        print("Pipeline Initialized.")
    except Exception as e:
        print(f"Failed to initialize pipeline: {e}")
        return

    # Test 1: General Chat
    print("\n--- Test 1: General Chat ---")
    query = "Hello, who are you?"
    try:
        result = pipeline.process(query)
        print(f"Query: {query}")
        print(f"Intent: {result.get('intent')}")
        print(f"Response: {result.get('response')}")
    except Exception as e:
        print(f"Test 1 Failed: {e}")

    # Test 2: SQL Query (Mocking context if needed, but let's try real)
    print("\n--- Test 2: SQL Query ---")
    query = "Show me the top 5 customers" # Adjust based on actual schema if known, generic for now
    try:
        result = pipeline.process(query)
        print(f"Query: {query}")
        print(f"Intent: {result.get('intent')}")
        if result.get('intent') == 'SQL':
            print(f"Generated SQL: {result.get('sql')}")
            print(f"Data: {result.get('data')}")
            print(f"Response: {result.get('response')}")
        else:
            print("Intent was not SQL (might be expected if no schema/context loaded yet)")
    except Exception as e:
        print(f"Test 2 Failed: {e}")

if __name__ == "__main__":
    test_flow()
