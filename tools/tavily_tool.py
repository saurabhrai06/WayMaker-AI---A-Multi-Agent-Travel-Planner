import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def tavily_search(query: str) -> str:
    response = client.search(query=query, max_results=3)

    results = []
    for i, result in enumerate(response.get("results", []), start=1):
        title = result.get("title", "Unknown")
        url = result.get("url", "")
        snippet = result.get("content", "").strip()

        if len(snippet) > 300:
            snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

        results.append(f"{i}. **{title}**\n   {url}\n   {snippet}")

    return "\n\n".join(results)  # Combine results into one string