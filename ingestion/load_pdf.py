import pdfplumber
import logging
import os

logger = logging.getLogger(__name__)

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts text from a single PDF file using pdfplumber.
    """
    if not os.path.exists(pdf_path):
        logger.error(f"File not found: {pdf_path}")
        return ""

    text_content = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_content.append(page_text)
        logger.info(f"Extracted {len(text_content)} pages from {os.path.basename(pdf_path)}")
    except Exception as e:
        logger.error(f"Failed to read {pdf_path}: {str(e)}")
    
    return "\n".join(text_content)
