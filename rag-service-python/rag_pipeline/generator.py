import logging
from langchain_openai import ChatOpenAI
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

logger = logging.getLogger(__name__)

def get_llm(llm_type="local", model_name="llama3"):
    """
    Returns an LLM instance. Supports 'openai' and 'local' via Ollama.
    """
    try:
        if llm_type == "openai":
            logger.info("Initializing OpenAI Chat Model (gpt-4o).")
            # OpenAI requires OPENAI_API_KEY in environment
            return ChatOpenAI(model="gpt-4o", temperature=0)
            
        elif llm_type == "local":
            logger.info(f"Initializing Local LLM via Ollama: {model_name}")
            # Ensure ollama is running locally on default port 11434
            return Ollama(model=model_name, temperature=0)
            
        else:
            raise ValueError(f"Unsupported LLM type: {llm_type}")
            
    except Exception as e:
        logger.error(f"Error initializing LLM: {str(e)}")
        raise

def get_rag_chain(llm):
    """
    Constructs the LCEL generation chain combining the prompt and LLM.
    """
    template = """You are an AI HR Assistant for SmartHire. 
Answer the question based ONLY on the following context. 
If the answer is not in the context, say "I do not have enough information to answer this based on the provided documents."

Context:
{context}

Question:
{question}

Answer:"""
    
    prompt = PromptTemplate.from_template(template)
    
    # Constructing a LangChain Expression Language (LCEL) Chain
    chain = prompt | llm | StrOutputParser()
    
    return chain
