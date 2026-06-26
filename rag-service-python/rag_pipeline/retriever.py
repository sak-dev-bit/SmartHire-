import logging
from langchain_community.vectorstores import PGVector

logger = logging.getLogger(__name__)

def get_pgvector_retriever(connection_string: str, collection_name: str, embedding_model, top_k: int = 4):
    """
    Initializes a PGVector store and returns a retriever.
    Requires pgvector extension enabled in PostgreSQL.
    """
    try:
        # Hide password in logs by safely parsing the connection string if needed,
        # but for now we just log a generic message.
        logger.info(f"Connecting to PGVector database for collection: {collection_name}")
        
        vectorstore = PGVector(
            collection_name=collection_name,
            connection_string=connection_string,
            embedding_function=embedding_model,
        )
        
        retriever = vectorstore.as_retriever(search_kwargs={"k": top_k})
        logger.info(f"Initialized PGVector retriever with top_k={top_k}")
        
        return retriever
        
    except Exception as e:
        logger.error(f"Failed to initialize PGVector retriever: {str(e)}")
        raise
