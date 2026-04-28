from langchain_core.prompts import PromptTemplate
from langchain_openai import AzureChatOpenAI
from llm_service.config.settings import settings

class ResponseGenerator:
    def __init__(self):
        self.llm = AzureChatOpenAI(
            azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT_NAME,
            openai_api_version=settings.AZURE_OPENAI_API_VERSION,
            azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
            api_key=settings.AZURE_OPENAI_API_KEY,
            temperature=0.7
        )
        with open("llm_service/prompts/response_generation.txt", "r") as f:
            template = f.read()
            
        self.prompt = PromptTemplate(
            input_variables=["query", "context_section", "history", "sql_query", "sql_result", "error"],
            template=template
        )

    def generate_from_data(self, query: str, sql_query: str, sql_result: str, error: str = None, history: list = None, context: str = "") -> str:
        # Format history
        history_str = ""
        if history:
            for msg in history:
                role = msg.type
                content = msg.content
                history_str += f"{role}: {content}\n"

        chain = self.prompt | self.llm
        response = chain.invoke({
            "query": query, 
            "context_section": context or "", 
            "history": history_str,
            "sql_query": sql_query or "",
            "sql_result": sql_result or "",
            "error": error or ""
        })
        return response.content

    def generate_chat_response(self, query: str, history: list = None, context: str = "") -> str:
        # Format history
        history_str = ""
        if history:
            for msg in history:
                role = msg.type
                content = msg.content
                history_str += f"{role}: {content}\n"

        chain = self.prompt | self.llm
        response = chain.invoke({
            "query": query, 
            "context_section": context or "", 
            "history": history_str,
            "sql_query": "",
            "sql_result": "",
            "error": ""
        })
        return response.content
