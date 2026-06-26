import operator
from typing import Annotated, TypedDict, List
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    """
    Structured state object representing the data flow through the LangGraph workflow.
    """
    # The original query from the user
    query: str
    
    # Message history for conversational memory
    messages: Annotated[List[BaseMessage], operator.add]
    
    # The decision chosen by the router node
    decision: str
    
    # Documents retrieved from the RAG store
    documents: List[str]
    
    # The final answer or action result presented to the user
    final_answer: str
