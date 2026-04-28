from llm_service.orchestration.pipeline import ChatPipeline
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)

def test_pipeline():
    pipeline = ChatPipeline()
    
    print("\n=== Test 1: Simple Query ===")
    query1 = "Show me top 5 customers by sales"
    result1 = pipeline.process(query1, session_id="test_session")
    print(f"Response: {result1['response']}")
    print(f"Intent: {result1['intent']}")
    
    print("\n=== Test 2: Memory (Follow-up) ===")
    query2 = "Show me details of the first one"
    result2 = pipeline.process(query2, session_id="test_session")
    print(f"Response: {result2['response']}")
    print(f"Intent: {result2['intent']}")

if __name__ == "__main__":
    test_pipeline()
