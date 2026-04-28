try:
    from chromadb.utils import embedding_functions
    print("Successfully imported embedding_functions")
    
    ef = embedding_functions.DefaultEmbeddingFunction()
    print("Successfully initialized DefaultEmbeddingFunction")
    
    embeddings = ef(["This is a test document"])
    print(f"Generated embeddings: {len(embeddings)} vectors, dimension {len(embeddings[0])}")
    
except Exception as e:
    print(f"Error: {e}")
