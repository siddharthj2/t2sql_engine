from langchain_huggingface import HuggingFaceEmbeddings

try:
    print("Initializing HuggingFace Embeddings (all-MiniLM-L6-v2)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    print("Attempting to embed query...")
    res = embeddings.embed_query("This is a test")
    print("Success! Embedding generated.")
    print(f"Vector length: {len(res)}")
except Exception as e:
    print("Error occurred:")
    print(e)
