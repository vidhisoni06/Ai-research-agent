import os

from dotenv import load_dotenv
from tavily import TavilyClient

from tools.scraper import extract_page

load_dotenv()  # read the key from .env


def search_web(query, max_results=5):
    """Search with Tavily, then read each page found."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY is missing. Check your .env file.")

    client = TavilyClient(api_key=api_key)
    response = client.search(
        query=query, max_results=max_results, search_depth="basic"
    )

    sources = []
    for item in response.get("results", []):
        page = extract_page(item["url"])
        sources.append({
            "type": "web",
            "title": item.get("title") or item["url"],
            "url": item["url"],
            # If the page can't be read, keep Tavily's short extract
            "content": page["text"] or item.get("content", ""),
            "full_text": bool(page["text"]),
            "published": page["published"],
            "note": page["error"],
        })
    return sources


# Runs only when you test this file by itself
if __name__ == "__main__":
    for source in search_web("AI in healthcare", max_results=3):
        print(source["title"])
        print(source["url"])
        print("Full text read:", source["full_text"], "\n")