from chromadb.utils import embedding_functions

# Use ChromaDB's default embedding function (ONNX MiniLM)
# This avoids tensorflow dependency
ef = embedding_functions.DefaultEmbeddingFunction()

class ChromaEmbeddingsAdapter:
    def __init__(self, ef):
        self.ef = ef

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self.ef(texts)

    def embed_query(self, text: str) -> list[float]:
        return self.ef([text])[0]

embeddings = ChromaEmbeddingsAdapter(ef)

def embed_documents(texts: list[str]):
    return embeddings.embed_documents(texts)

def embed_query(text: str):
    return embeddings.embed_query(text)
