import json
import logging
import os

from embeddings import get_embeddings
from retriever import get_pgvector_retriever
from generator import get_llm, get_rag_chain

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class RAGPipeline:
    """
    End-to-end Agentic RAG Pipeline bridging retrieval and generation.
    """
    def __init__(self, 
                 connection_string: str,
                 collection_name: str = "hr_documents",
                 embed_type: str = "local",
                 llm_type: str = "local",
                 llm_model_name: str = "llama3"):
                 
        logger.info("Initializing RAG Pipeline Components...")
        
        try:
            # 1. Embeddings
            self.embeddings = get_embeddings(model_type=embed_type)
            
            # 2. Retriever
            self.retriever = get_pgvector_retriever(
                connection_string=connection_string,
                collection_name=collection_name,
                embedding_model=self.embeddings,
                top_k=4
            )
            
            # 3. LLM Generator Chain
            self.llm = get_llm(llm_type=llm_type, model_name=llm_model_name)
            self.generator_chain = get_rag_chain(self.llm)
            
            logger.info("RAG Pipeline initialized successfully.")
            
        except Exception as e:
            logger.error(f"Failed to initialize RAG Pipeline: {str(e)}")
            raise
            
    def _format_docs(self, docs) -> str:
        """Helper to format retrieved LangChain Documents into a single string."""
        return "\n\n".join(doc.page_content for doc in docs)

    def execute_query(self, question: str) -> str:
        """
        Executes a RAG query and returns a structured JSON string containing
        the question, generated answer, and source documents.
        """
        try:
            logger.info(f"Executing query: '{question}'")
            
            # Step 1: Retrieve relevant documents
            docs = self.retriever.invoke(question)
            
            # Step 2: Extract unique sources from metadata
            sources = []
            for doc in docs:
                # Fallback if metadata is missing
                source_meta = doc.metadata.get("source_document", doc.metadata.get("source", "Unknown source"))
                if source_meta not in sources:
                    sources.append(source_meta)
                    
            # Combine text for context
            context_text = self._format_docs(docs)
            
            # Step 3: Generate Answer
            answer = self.generator_chain.invoke({
                "context": context_text,
                "question": question
            })
            
            # Step 4: Build Structured Result
            result = {
                "question": question,
                "answer": answer.strip(),
                "sources": sources
            }
            
            return json.dumps(result, indent=2)
            
        except Exception as e:
            logger.error(f"Error during query execution: {str(e)}")
            error_result = {
                "question": question,
                "answer": "An error occurred while generating the answer.",
                "sources": [],
                "error": str(e)
            }
            return json.dumps(error_result, indent=2)

if __name__ == "__main__":
    # --- Example Execution ---
    
    # Provide local dummy database URL (from docker-compose previously setup)
    DB_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://user:password@localhost:5432/smarthire")
    
    try:
        # Initialize pipeline (configured for fully local execution by default)
        pipeline = RAGPipeline(
            connection_string=DB_URL,
            collection_name="hr_documents",
            embed_type="local", 
            llm_type="local",
            llm_model_name="llama3"
        )
        
        print("\n" + "="*50)
        print("Example Query Execution")
        print("="*50)
        
        test_question = "What is the procedure for requesting maternity leave?"
        
        # Execute query
        json_response = pipeline.execute_query(test_question)
        print("\nOutput JSON:")
        print(json_response)
        print("="*50 + "\n")
        
    except Exception as e:
        print(f"Example execution failed. Make sure PostgreSQL/PGVector is running at {DB_URL}")
        print(f"Error details: {e}")
