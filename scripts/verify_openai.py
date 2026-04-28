import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI

# Load env from llm_service/.env
load_dotenv("llm_service/.env")

print(f"Endpoint: {os.getenv('AZURE_OPENAI_ENDPOINT')}")
print(f"Deployment: {os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME')}")
print(f"Version: {os.getenv('AZURE_OPENAI_API_VERSION')}")

try:
    llm = AzureChatOpenAI(
        azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
        openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        temperature=0
    )
    
    print("Attempting to invoke LLM...")
    response = llm.invoke("Hello, are you working?")
    print("Success!")
    print(response.content)
except Exception as e:
    print("Error occurred:")
    print(e)
