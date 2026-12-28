import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (student research project)"}
MAX_CHARS = 15000  # keep only the first part of long pages


def extract_page(url):
    """Open a web page and return its text and publication date."""
    result = {"text": "", "published": None, "error": None}
    try:
        # Give up after 10 seconds of no response
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()  # error for 403, 404 and so on

        if "text/html" not in response.headers.get("Content-Type", ""):
            result["error"] = "Not a web page (for example, a PDF)"
            return result

        soup = BeautifulSoup(response.content, "html.parser")

        # Many articles store their date in this hidden tag
        date_tag = soup.find("meta", property="article:published_time")
        if date_tag:
            result["published"] = date_tag.get("content")

        # Remove menus, scripts and other clutter
        for tag in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
            tag.decompose()

        paragraphs = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
        text = "\n".join(p for p in paragraphs if p)

        if text:
            result["text"] = text[:MAX_CHARS]
        else:
            result["error"] = "No readable text found"
    except requests.RequestException as error:
        result["error"] = f"Could not open page: {error}"
    return result