import logging
from typing import List

logger = logging.getLogger(__name__)

def chunk_text(text: str, chunk_size: int = 800, overlap: int = 100) -> List[str]:
    """
    Splits text into chunks of roughly `chunk_size` tokens with `overlap`.
    Uses basic word splitting as a proxy for tokens.
    """
    if not text:
        return []
        
    try:
        words = text.split()
        chunks = []
        
        if len(words) <= chunk_size:
            return [text]
            
        step = chunk_size - overlap
        if step <= 0:
            raise ValueError("Overlap must be smaller than chunk_size")
            
        for i in range(0, len(words), step):
            chunk = words[i:i + chunk_size]
            chunks.append(" ".join(chunk))
            
            # Break if we've consumed all words
            if i + chunk_size >= len(words):
                break
                
        logger.info(f"Split document into {len(chunks)} chunks.")
        return chunks
        
    except Exception as e:
        logger.error(f"Error chunking text: {str(e)}")
        return []
