import os
import logging
from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings

logger = logging.getLogger(__name__)

def get_embeddings(model_type="local", model_name="all-MiniLM-L6-v2"):
    """
    Returns an embedding model instance.
    Supports 'openai' and 'local' (HuggingFace).
    """
    try:
        if model_type == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY environment variable is not set.")
                
            logger.info("Initializing OpenAI Embeddings.")
            return OpenAIEmbeddings(openai_api_key=api_key)
            
        elif model_type == "local":
            logger.info(f"Initializing Local HuggingFace Embeddings: {model_name}")
            return HuggingFaceEmbeddings(model_name=model_name)
            
        else:
            raise ValueError(f"Unsupported embedding model_type: {model_type}")
            
    except Exception as e:
        logger.error(f"Error initializing embeddings: {str(e)}")
        raise
