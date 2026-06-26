import logging
from fastapi import APIRouter, Depends, HTTPException
from schemas import QueryRequest, QueryResponse
from services.rag_service import RAGService, get_rag_service

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/query", response_model=QueryResponse)
async def handle_query(request: QueryRequest, rag_service: RAGService = Depends(get_rag_service)):
    """
    Primary endpoint for executing Agentic RAG HR queries.
    """
    logger.info(f"Received API query request: '{request.question}'")
    
    try:
        # Call the injected stateless service
        result_dict = rag_service.query(request.question)
        
        # Catch and surface internal pipeline errors cleanly
        if "error" in result_dict:
            logger.error(f"Pipeline error surfaced: {result_dict['error']}")
            raise HTTPException(status_code=500, detail=result_dict["error"])
            
        # Bind output to validated Pydantic schema
        return QueryResponse(
            question=result_dict.get("question", request.question),
            answer=result_dict.get("answer", "No answer generated."),
            sources=result_dict.get("sources", [])
        )
        
    except HTTPException as he:
        raise he
    except Exception as e:
        logger.error(f"Unhandled exception processing query: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
