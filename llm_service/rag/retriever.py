from langchain_community.vectorstores import Chroma
from llm_service.rag.embedding import embeddings
from llm_service.config.settings import settings

class Retriever:
    def __init__(self):
        self.vectorstore = Chroma(
            persist_directory=settings.CHROMA_PERSIST_DIRECTORY,
            embedding_function=embeddings
        )
    
    def get_relevant_documents(self, query: str, k: int = 3):
        return self.vectorstore.similarity_search(query, k=k)

    def get_context(self, query: str) -> str:
        docs = self.get_relevant_documents(query)
        return "\n\n".join([doc.page_content for doc in docs])
