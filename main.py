from app.routes import upload, query, policy
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Insurance AI API",
    description="AI-powered insurance assistant with secure RAG",
    version="1.0.0"
)

app.include_router(upload.router, prefix="/api")
app.include_router(query.router, prefix="/api")
app.include_router(policy.router, prefix="/api")


@app.get("/")
def root():
    return {
        "message": "Insurance AI is running 🚀"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
