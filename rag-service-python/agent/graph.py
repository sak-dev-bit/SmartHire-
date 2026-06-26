import logging
from langgraph.graph import StateGraph, END

from state import AgentState
from nodes import (
    router_node,
    retrieve_node,
    generate_node,
    clarify_node,
    direct_answer_node,
    escalate_node
)

# Setup basic logging for visibility
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

def determine_routing_path(state: AgentState) -> str:
    """
    Conditional edge function reading the state to decide the DAG path.
    Matches the 'decision' string to the physical node name.
    """
    decision = state.get("decision")
    
    paths = {
        "retrieve": "retrieve_node",
        "clarify": "clarify_node",
        "direct_answer": "direct_answer_node",
        "escalate": "escalate_node",
    }
    
    return paths.get(decision, "clarify_node") # Default fallback

def build_agent_graph():
    """
    Constructs the Directed Acyclic Graph (DAG) for the HR agent.
    """
    logger.info("Building LangGraph Workflow DAG...")
    
    workflow = StateGraph(AgentState)
    
    # 1. Register Nodes
    workflow.add_node("router", router_node)
    workflow.add_node("retrieve_node", retrieve_node)
    workflow.add_node("generate_node", generate_node)
    workflow.add_node("clarify_node", clarify_node)
    workflow.add_node("direct_answer_node", direct_answer_node)
    workflow.add_node("escalate_node", escalate_node)
    
    # 2. Define Entry Point
    workflow.set_entry_point("router")
    
    # 3. Define Conditional Logic Branching
    workflow.add_conditional_edges(
        "router",
        determine_routing_path,
        {
            "retrieve_node": "retrieve_node",
            "clarify_node": "clarify_node",
            "direct_answer_node": "direct_answer_node",
            "escalate_node": "escalate_node",
        }
    )
    
    # 4. Define Sub-flows
    # Retrieval flow ends with generating an answer
    workflow.add_edge("retrieve_node", "generate_node")
    workflow.add_edge("generate_node", END)
    
    # Terminal nodes immediately exit the graph
    workflow.add_edge("clarify_node", END)
    workflow.add_edge("direct_answer_node", END)
    workflow.add_edge("escalate_node", END)
    
    # 5. Compile into an executable LangChain Runnable
    app = workflow.compile()
    logger.info("Graph compiled successfully.")
    
    return app

if __name__ == "__main__":
    # Compile graph
    hr_agent_app = build_agent_graph()
    
    # Test Scenarios ensuring all DAG paths are covered
    test_queries = [
        "What is our remote work and PTO policy?",     # Expected: Retrieve -> Generate
        "hi",                                          # Expected: Direct Answer
        "what does it mean?",                          # Expected: Clarify
        "I need to file an urgent complain."           # Expected: Escalate
    ]
    
    print("\n" + "="*60)
    print("Agentic LangGraph Execution Flow")
    print("="*60)
    
    for q in test_queries:
        print(f"\n[USER INPUT]: '{q}'")
        
        # Initialize isolated state object for each run
        initial_state = {"query": q, "messages": []}
        
        # Invoke workflow (Synchronous execution)
        result = hr_agent_app.invoke(initial_state)
        
        print(f"[AGENT RESPONSE]: {result.get('final_answer')}")
        print("-" * 60)
