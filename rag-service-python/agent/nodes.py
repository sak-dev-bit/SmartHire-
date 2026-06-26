import logging
from .state import AgentState

logger = logging.getLogger(__name__)

def router_node(state: AgentState) -> dict:
    """
    Analyzes the query to determine the intent and routes to the appropriate node.
    In a fully integrated pipeline, this uses an LLM with structured outputs.
    For interpretability and reliability out-of-the-box, we simulate this with heuristics.
    """
    logger.info("--- [NODE: ROUTER] Analyzing intent ---")
    query = state.get("query", "").lower()
    
    # Decision logic
    if any(keyword in query for keyword in ["harassment", "complain", "urgent"]):
        decision = "escalate"
    elif any(keyword in query for keyword in ["hello", "hi", "hey"]):
        decision = "direct_answer"
    elif len(query.split()) <= 3 and "mean" in query:
        # Too short/ambiguous
        decision = "clarify"
    else:
        # Default behavior for HR queries is to search the vector DB
        decision = "retrieve"
        
    logger.info(f"Decision evaluated: {decision.upper()}")
    return {"decision": decision}

def retrieve_node(state: AgentState) -> dict:
    """
    Retrieves HR documents relevant to the query.
    """
    logger.info("--- [NODE: RETRIEVE] Fetching documents ---")
    query = state["query"]
    # Mocking PGVector RAG retrieval for DAG testing
    mocked_docs = [f"Doc(Title='HR Policy', Content='Relevance to {query}')"]
    logger.debug(f"Retrieved {len(mocked_docs)} docs.")
    return {"documents": mocked_docs}

def generate_node(state: AgentState) -> dict:
    """
    Synthesizes the retrieved documents to answer the query.
    """
    logger.info("--- [NODE: GENERATE] Synthesizing answer ---")
    docs = state.get("documents", [])
    doc_summary = docs[0] if docs else "No docs found."
    
    answer = f"Based on our internal documents ({doc_summary}), here is the detailed answer regarding your query."
    return {"final_answer": answer}

def clarify_node(state: AgentState) -> dict:
    """
    Requests more information from the user for ambiguous queries.
    """
    logger.info("--- [NODE: CLARIFY] Requesting details ---")
    answer = "Your request is a bit too brief for me to provide a specific HR policy. Could you please provide more context?"
    return {"final_answer": answer}

def direct_answer_node(state: AgentState) -> dict:
    """
    Handles pleasantries or out-of-domain conversational queries directly.
    """
    logger.info("--- [NODE: DIRECT ANSWER] Handling pleasantry ---")
    answer = "Hello! I am your SmartHire Agentic HR Assistant. How can I help you with our internal policies today?"
    return {"final_answer": answer}

def escalate_node(state: AgentState) -> dict:
    """
    Escalates sensitive or urgent issues to a human representative.
    """
    logger.info("--- [NODE: ESCALATE] Routing to Human HR ---")
    answer = "This sounds like a sensitive issue. I am immediately escalating this to a human HR Business Partner. They will contact you shortly."
    return {"final_answer": answer}
