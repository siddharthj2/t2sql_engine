from langchain_core.prompts import PromptTemplate
from langchain_openai import AzureChatOpenAI
from llm_service.config.settings import settings

class SQLGenerationAgent:
    def __init__(self):
        self.llm = AzureChatOpenAI(
            azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT_NAME,
            openai_api_version=settings.AZURE_OPENAI_API_VERSION,
            azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
            api_key=settings.AZURE_OPENAI_API_KEY,
            temperature=0
        )
        
        with open("llm_service/prompts/sql_generation.txt", "r") as f:
            template = f.read()

        self.prompt = PromptTemplate(
            input_variables=["query", "context", "history", "error", "sql_query", "sql_result"],
            template=template
        )

    def generate(self, query: str, context: str, history: list = None, error: str = None, sql_result: str = None, sql_query: str = None) -> str:
        # Format history into a string
        history_str = ""
        if history:
            for msg in history:
                role = msg.type
                content = msg.content
                history_str += f"{role}: {content}\n"
        
        chain = self.prompt | self.llm
        response = chain.invoke({
            "query": query, 
            "context": context,
            "history": history_str,
            "error": error or "",
            "sql_query": sql_query or "",
            "sql_result": sql_result or ""
        })
        sql = response.content.strip()
        # Cleanup
        if sql.startswith("```sql"):
            sql = sql[6:]
        if sql.endswith("```"):
            sql = sql[:-3]
        return sql.strip()
