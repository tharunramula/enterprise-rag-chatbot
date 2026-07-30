from fastapi import FastAPI

app = FastAPI(
    title="Enterprise RAG Chatbot",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Enterprise RAG Chatbot API"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }