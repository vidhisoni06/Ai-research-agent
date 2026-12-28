import re

import arxiv

# Common words that don't help a search
STOP_WORDS = {"a", "an", "and", "the", "of", "in", "on", "for", "to",
              "with", "applications", "application"}


def build_query(topic):
    """Turn a topic into an arXiv query that requires every key word."""
    words = re.findall(r"[A-Za-z0-9]+", topic)
    keywords = [w for w in words if w.lower() not in STOP_WORDS]
    if not keywords:
        return topic
    return " AND ".join(f"all:{w}" for w in keywords)


def search_papers(topic, max_results=5):
    """Return papers from arXiv in the same shape as web sources."""
    # Wait between requests and retry, to be polite to the free service
    client = arxiv.Client(page_size=max_results, delay_seconds=3, num_retries=3)
    search = arxiv.Search(
        query=build_query(topic),
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance,
    )

    papers = []
    for result in client.results(search):
        papers.append({
            "type": "academic",
            "title": result.title,
            "url": result.entry_id,
            "content": result.summary,  # the abstract
            "authors": [author.name for author in result.authors],
            "published": result.published.date().isoformat(),
            "full_text": False,  # we only have the abstract
            "note": "Abstract only",
        })
    return papers


if __name__ == "__main__":
    for paper in search_papers("AI in healthcare", max_results=3):
        print(paper["title"])
        print(paper["url"], paper["published"], "\n")