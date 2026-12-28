import time

from tools.arxiv_search import search_papers


def research_papers(tasks, results_per_task=3):
    """Collect arXiv papers for every task in the plan."""
    papers = []
    errors = []
    seen_urls = set()

    for number, task in enumerate(tasks):
        if number > 0:
            time.sleep(3)  # don't send requests too quickly

        query = task["academic_query"]
        try:
            results = search_papers(query, max_results=results_per_task)

            # Nothing found? Try a broader search
            shorter = " ".join(query.split()[:2])
            if not results and shorter != query:
                time.sleep(3)
                results = search_papers(shorter, max_results=results_per_task)
        except Exception as error:
            errors.append(f"Paper search '{query}' failed: {error}")
            continue

        for paper in results:
            if paper["url"] in seen_urls:
                continue
            seen_urls.add(paper["url"])
            paper["question"] = task["question"]
            papers.append(paper)

    return papers, errors


# Test with a fixed plan
if __name__ == "__main__":
    test_tasks = [
        {"question": "How is AI used in diagnosis?",
         "academic_query": "deep learning medical diagnosis"},
        {"question": "What are the risks of AI in healthcare?",
         "academic_query": "bias clinical machine learning"},
    ]
    found, problems = research_papers(test_tasks)

    for paper in found:
        print(f"- {paper['title']}\n  {paper['url']}\n  For: {paper['question']}")
    print("\nPapers:", len(found))
    print("Errors:", problems)