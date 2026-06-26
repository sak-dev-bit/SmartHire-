import os
import sys
import json
import logging
import asyncio

# The official Python SDK for Model Context Protocol
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# Add parent directory to path to import existing RAG pipeline
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag_pipeline.pipeline import RAGPipeline

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("mcp_server")

# Initialize RAG Pipeline globally (singleton for the MCP session)
db_url = os.getenv("DATABASE_URL", "postgresql+psycopg2://user:password@localhost:5432/smarthire")
rag_pipeline = None

try:
    rag_pipeline = RAGPipeline(
        connection_string=db_url,
        collection_name="hr_documents",
        embed_type="local",
        llm_type="local"
    )
except Exception as e:
    logger.error(f"Failed to initialize RAG Pipeline: {e}")

# Instantiate the MCP Server
app = Server("smarthire-mcp-server")

@app.list_tools()
async def list_tools() -> list[Tool]:
    """
    Expose the HR Knowledge Search as a discrete tool to any connecting AI Agent.
    """
    return [
        Tool(
            name="hr_knowledge_search",
            description="Searches the internal SmartHire HR knowledge base for policies, benefits, and guidelines.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The specific HR-related question or search query to evaluate."
                    }
                },
                "required": ["query"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    Handles incoming tool invocations from the client AI Agent.
    """
    if name != "hr_knowledge_search":
        raise ValueError(f"Unknown tool: {name}")

    query = arguments.get("query")
    if not query:
        raise ValueError("Missing 'query' argument")

    if rag_pipeline is None:
        return [TextContent(type="text", text="System Error: Backend RAG pipeline is not fully initialized.")]

    try:
        # Execute the underlying agentic RAG search
        json_result_str = rag_pipeline.execute_query(query)
        result_dict = json.loads(json_result_str)
        
        # Structure the textual output to feed securely back into the Agent's context window
        answer = result_dict.get("answer", "No direct answer generated.")
        sources = ", ".join(result_dict.get("sources", []))
        
        response_text = f"**RAG Answer**: {answer}\n\n**Verified Sources**: {sources if sources else 'None provided'}"
        
        return [TextContent(type="text", text=response_text)]
        
    except Exception as e:
        logger.error(f"Error executing RAG query: {e}")
        return [TextContent(type="text", text=f"RAG Execution Error: {str(e)}")]

async def main():
    """
    Run the MCP server utilizing standard IO (stdio) for local communication.
    """
    # Note: When communicating via stdio, logging should ideally go to stderr to avoid
    # corrupting the JSON-RPC messages flowing over stdout.
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())
