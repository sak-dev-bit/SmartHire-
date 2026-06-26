import re
import logging

logger = logging.getLogger(__name__)

def clean_text(text: str) -> str:
    """
    Cleans raw PDF text by removing noise, extra spaces, and basic formatting artifacts.
    """
    if not text:
        return ""
        
    try:
        # Replace multiple newlines with a single space
        text = re.sub(r'\n+', ' ', text)
        
        # Remove non-ascii characters or weird symbols if needed 
        # (keeping basic punctuation, letters, numbers)
        text = re.sub(r'[^\w\s.,!?;:\'"()-]', '', text)
        
        # Replace multiple spaces with a single space
        text = re.sub(r'\s{2,}', ' ', text)
        
        return text.strip()
    except Exception as e:
        logger.error(f"Error during text cleaning: {str(e)}")
        return text
