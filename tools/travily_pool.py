from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def tavily_search(query):
    response = client.search(
        query=query,
        max_results= 5
    )

    results = []

    for i, result in enumerate(response.get("results", []), start=1):
        title = result.get("title", "No title")
        url = result.get("url", "")
        snippet = result.get("content", "")

        # Shorten long snippets to 300 characters
        if len(snippet) > 300:
            snippet = snippet[:300] + "..."

        results.append(f"{i}. {title}\n{url}\n{snippet}")

    return "\n\n".join(results)
