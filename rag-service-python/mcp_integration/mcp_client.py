import os
import asyncio
import logging

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Configure basic logging for visibility
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger("mcp_client_agent")

async def run_mcp_agent():
    """
    Simulates a generalized AI Agent dynamically discovering and invoking the MCP Server tools.
    """
    # Locate the target server script
    server_script = os.path.join(os.path.dirname(__file__), "mcp_server.py")
    
    # Configure stdio communication layer pointing securely to our local Python environment
    server_params = StdioServerParameters(
        command="python",
        args=[server_script],
        env=os.environ.copy()
    )
    
    logger.info(f"Establishing Standard IO connection to local MCP Server...")
    
    # 1. Connect to the server process via stdio
    async with stdio_client(server_params) as (read_stream, write_stream):
        # 2. Establish the MCP JSON-RPC session protocol
        async with ClientSession(read_stream, write_stream) as session:
            
            # Initialize connection capabilities
            await session.initialize()
            logger.info("Handshake Complete. MCP Session Initialized.\n")
            
            # 3. Dynamic Tool Discovery
            logger.info("--- [AGENT ACTION] Requesting available tools from server ---")
            tools_response = await session.list_tools()
            
            for tool in tools_response.tools:
                logger.info(f"Discovered Tool: '{tool.name}'")
                logger.info(f"Description: {tool.description}")
                logger.info(f"Schema required: {tool.inputSchema}\n")
            
            # 4. Dynamic Tool Execution
            # The agent formulates a query based on its instructions
            query_str = "What is the comprehensive policy for requesting remote work?"
            
            logger.info(f"--- [AGENT DECISION] Evaluating problem... deciding to invoke '{tools_response.tools[0].name}' ---")
            logger.info(f"Passing payload: {{\"query\": \"{query_str}\"}}\n")
            
            # Execute the tool and await results
            tool_result = await session.call_tool(
                "hr_knowledge_search",
                arguments={"query": query_str}
            )
            
            # 5. Process Output
            logger.info("--- [AGENT RECEIVED RESULTS] ---")
            for content in tool_result.content:
                if content.type == "text":
                    print("-" * 60)
                    print(content.text)
                    print("-" * 60)

if __name__ == "__main__":
    asyncio.run(run_mcp_agent())
