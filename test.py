from sqlalchemy.orm import query
import asyncio
from mcp_client import get_all_tools, tavily_mcp_search


if __name__ == "__main__":
    query="Latest news about AI?"
    asyncio.run(tavily_mcp_search(query))