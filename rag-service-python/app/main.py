import logging
from fastapi import FastAPI
from routes import router

# Standardize Logging Output
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Initialize FastAPI App
app = FastAPI(
    title="SmartHire RAG Service",
    description="Local-first Agentic RAG API for HR assistance.",
    version="1.0.0"
)

# Register API Router
app.include_router(router)

@app.on_event("startup")
async def startup_event():
    """
    Execute initialization hooks precisely at boot time.
    Preloads the heavy embedding and LLM models locally to avoid cold-starts.
    """
    logger.info("Booting SmartHire RAG API Service...")
    from services.rag_service import get_rag_service
    # Eager initialization via DI loader
    get_rag_service()

@app.get("/health")
async def health_check():
    """
    Simple probe for container orchestration mapping (e.g. Docker Compose).
    """
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    # Local direct execution block
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
