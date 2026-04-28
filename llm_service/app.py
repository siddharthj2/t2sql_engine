from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from llm_service.orchestration.pipeline import ChatPipeline
from dotenv import load_dotenv
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)

load_dotenv()

app = FastAPI()
pipeline = ChatPipeline()

class ChatRequest(BaseModel):
    query: str

@app.get("/")
def read_root():
    return {"status": "LLM Service is running"}

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        result = pipeline.process(request.query)
        return result
    except Exception as e:
        logging.error(f"Error processing request: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
