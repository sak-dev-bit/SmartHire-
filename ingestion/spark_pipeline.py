import os
import logging
from urllib.parse import urlparse
import urllib.request
from pyspark.sql import SparkSession
from pyspark.sql.types import ArrayType, StringType
from pyspark.sql.functions import udf, col, explode

# Import ingestion modules
from load_pdf import extract_text_from_pdf
from clean_text import clean_text
from chunking import chunk_text

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def process_pdf(pdf_uri: str) -> list:
    """
    Spark UDF to orchestrate loading, cleaning, and chunking for a single PDF.
    """
    try:
        # Handle Spark's file URI format safely across OS
        parsed = urlparse(pdf_uri)
        local_path = urllib.request.url2pathname(parsed.path)
        
        # 1. Load
        raw_text = extract_text_from_pdf(local_path)
        
        # 2. Clean
        cleaned_text = clean_text(raw_text)
        
        # 3. Chunk (Target 500-1000 tokens. Let's use 800 words/tokens, overlap 100)
        chunks = chunk_text(cleaned_text, chunk_size=800, overlap=100)
        
        return chunks
    except Exception as e:
        logger.error(f"Pipeline failed for {pdf_uri}: {str(e)}")
        return []

def run_pipeline(data_dir: str, output_dir: str):
    """
    Initializes a PySpark pipeline in local mode to process PDFs in parallel.
    """
    logger.info("Initializing PySpark Session in local mode...")
    spark = SparkSession.builder \
        .appName("HR_PDF_Ingestion_Pipeline") \
        .master("local[*]") \
        .getOrCreate()
    
    # Using wildcard to read all PDFs in data_dir
    input_pattern = os.path.join(data_dir, "*.pdf")
    logger.info(f"Reading PDFs from {input_pattern}")
    
    # sparkContext.binaryFiles reads the files and returns (path, content)
    # We only need the paths to let pdfplumber read them directly
    try:
        pdf_rdd = spark.sparkContext.binaryFiles(input_pattern)
        if pdf_rdd.isEmpty():
            logger.warning(f"No PDF files found in {data_dir}. Please add some PDFs and run again.")
            spark.stop()
            return
            
        # Convert to DataFrame with 'file_uri' column
        df = pdf_rdd.map(lambda x: (x[0],)).toDF(["file_uri"])
        
        # Register UDF
        process_udf = udf(process_pdf, ArrayType(StringType()))
        
        logger.info("Applying extraction, cleaning, and chunking UDFs...")
        # Process PDFs
        processed_df = df.withColumn("chunks", process_udf(col("file_uri")))
        
        # Explode array into individual rows for structured output
        exploded_df = processed_df.select(
            col("file_uri").alias("source_document"),
            explode(col("chunks")).alias("chunk_text")
        )
        
        logger.info(f"Saving chunked data as JSON to {output_dir}")
        # Write out to structured JSON
        exploded_df.write \
            .mode("overwrite") \
            .json(output_dir)
            
        logger.info("Pipeline executed successfully!")
        
    except Exception as e:
        logger.error(f"Spark job failed: {str(e)}")
    finally:
        spark.stop()

if __name__ == "__main__":
    # Resolve paths based on project structure
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(BASE_DIR, "data")
    OUTPUT_DIR = os.path.join(DATA_DIR, "processed_chunks")
    
    # Ensure data directory exists
    os.makedirs(DATA_DIR, exist_ok=True)
    
    # Run the ingestion job
    run_pipeline(DATA_DIR, OUTPUT_DIR)
