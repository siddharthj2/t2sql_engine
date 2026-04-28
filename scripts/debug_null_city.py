from llm_service.agents.response_generation.agent import ResponseGenerator
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)

def test_null_city_response():
    agent = ResponseGenerator()
    
    query = "which city has the most customers?"
    sql = "SELECT ca.ca_city, COUNT(DISTINCT c.c_customer_id) AS customer_count FROM customer c JOIN customer_address ca ON c.c_current_addr_sk = ca.ca_address_sk GROUP BY ca.ca_city ORDER BY customer_count DESC LIMIT 1;"
    
    # Simulating the result from pgAdmin (list of RealDictRow, which acts like dict)
    # The city is None (null in DB)
    result = [{'ca_city': None, 'customer_count': 3060}]
    
    print(f"\nQuery: {query}")
    print(f"Result: {result}")
    
    response = agent.generate_from_data(query, sql, str(result))
    
    print(f"\nResponse:\n{response}")

if __name__ == "__main__":
    test_null_city_response()
