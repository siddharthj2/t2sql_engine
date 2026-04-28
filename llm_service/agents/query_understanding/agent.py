from langchain_core.prompts import PromptTemplate
from langchain_openai import AzureChatOpenAI
from llm_service.config.settings import settings
import json

class QueryUnderstandingAgent:
    def __init__(self):
        self.llm = AzureChatOpenAI(
            azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT_NAME,
            openai_api_version=settings.AZURE_OPENAI_API_VERSION,
            azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
            api_key=settings.AZURE_OPENAI_API_KEY,
            temperature=0
        )
        with open("llm_service/prompts/query_understanding.txt", "r") as f:
            template = f.read()
            
        self.prompt = PromptTemplate(
            input_variables=["query"],
            template=template
        )

    def analyze(self, query: str):
        chain = self.prompt | self.llm
        response = chain.invoke({"query": query})
        try:
            # Simple parsing, in production use OutputParsers
            content = response.content.strip()
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
            return json.loads(content)
        except Exception:
            return {"intent": "CHAT"} # Fallback
