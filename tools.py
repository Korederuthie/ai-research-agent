import os
from guardrails import detect_prompt_injection
from dotenv import load_dotenv
from langchain.tools import tool
from tavily import TavilyClient


load_dotenv()


tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

MAX_SEARCH_QUERY_LENGTH = 500
MAX_RESULTS = 6

@tool
def search_web(query: str) -> dict:
    """
    Search the web for current information.

    Use this tool when the user's question requires
    recent, factual, or externally verified information.

    Prefer authoritative and primary sources when
    evaluating the returned results.
    """

    query = query.strip()

    if not query:
        return {
            "error": "Search query cannot be empty.",
            "results": []
        }

    if len(query) > MAX_SEARCH_QUERY_LENGTH:
        query = query[:MAX_SEARCH_QUERY_LENGTH]

    try:

        response = tavily_client.search(
            query=query,
            search_depth="advanced",
            max_results=MAX_RESULTS,
        )

    except Exception as error:

        return {
            "error": f"Web search failed: {str(error)}",
            "results": []
        }

    results = []

    for item in response.get("results", []):

           results = []

    blocked_results = 0

    for item in response.get("results", []):

        content = item.get("content", "")

        if detect_prompt_injection(content):

            blocked_results += 1
            continue

        results.append(
            {
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "content": content,
                "score": item.get("score", 0),
            }
        )

    return {
        "query": query,
        "results": results,
        "blocked_results": blocked_results,
    }