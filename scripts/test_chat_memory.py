from llm_service.orchestration.pipeline import ChatPipeline
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)

def test_chat_memory():
    pipeline = ChatPipeline()
    session_id = "test_chat_session"
    
    print("\n=== Turn 1: Introduce Name ===")
    query1 = "Hi, my name is Lion"
    result1 = pipeline.process(query1, session_id=session_id)
    print(f"Response: {result1['response']}")
    
    print("\n=== Turn 2: Ask Name ===")
    query2 = "What is my name?"
    result2 = pipeline.process(query2, session_id=session_id)
    print(f"Response: {result2['response']}")
    
    if "Lion" in result2['response']:
        print("\nSUCCESS: Memory works!")
    else:
        print("\nFAILURE: Memory failed.")

if __name__ == "__main__":
    test_chat_memory()
