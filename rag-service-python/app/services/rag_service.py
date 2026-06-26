import os
import json
import logging
import sys

# Append parent dir to sys path to resolve relative imports for rag_pipeline
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag_pipeline.pipeline import RAGPipeline

logger = logging.getLogger(__name__)

class RAGService:
    """
    Stateless service wrapper for the LangChain RAG Pipeline.
    """
    def __init__(self):
        db_url = os.getenv("DATABASE_URL", "postgresql+psycopg2://user:password@localhost:5432/smarthire")
        logger.info("Initializing LangChain RAG Pipeline instance...")
        try:
            self.pipeline = RAGPipeline(
                connection_string=db_url,
                collection_name="hr_documents",
                embed_type="local",
                llm_type="local"
            )
        except Exception as e:
            logger.error(f"Failed to initialize RAG Pipeline. Error: {str(e)}")
            self.pipeline = None

    def query(self, question: str) -> dict:
        """
        Executes the question against the RAG pipeline and returns parsed dict.
        """
        if not self.pipeline:
            raise RuntimeError("RAG Pipeline is not properly initialized. Check your vector DB connection.")
            
        json_str = self.pipeline.execute_query(question)
        return json.loads(json_str)

# Global singleton instance for Dependency Injection (DI)
_rag_service_instance = None

def get_rag_service() -> RAGService:
    """
    FastAPI Dependency to inject the RAGService. 
    Ensures pipeline is loaded exactly once to save memory.
    """
    global _rag_service_instance
    if _rag_service_instance is None:
        _rag_service_instance = RAGService()
    return _rag_service_instance
