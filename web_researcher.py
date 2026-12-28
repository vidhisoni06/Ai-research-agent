from tools.web_search import search_web


def research_web(tasks, results_per_task=3):
    """Collect web sources for every task in the plan."""
    sources = []
    errors = []
    seen_urls = set()  # links we already have

    for task in tasks:
        try:
            results = search_web(task["web_query"], max_results=results_per_task)
        except Exception as error:
            # Record the problem and continue with the next task
            errors.append(f"Web search '{task['web_query']}' failed: {error}")
            continue

        for source in results:
            if source["url"] in seen_urls:
                continue  # skip duplicates
            seen_urls.add(source["url"])
            # Remember which question this source helps answer
            source["question"] = task["question"]
            sources.append(source)

    return sources, errors


# Test with a fixed plan, so no Gemini request is used
if __name__ == "__main__":
    test_tasks = [
        {"question": "How is AI used in diagnosis?",
         "web_query": "AI in medical diagnosis"},
        {"question": "What are the risks of AI in healthcare?",
         "web_query": "risks of AI in healthcare"},
    ]
    found, problems = research_web(test_tasks)

    for source in found:
        print(f"- {source['title']}\n  {source['url']}\n  For: {source['question']}")
    print("\nSources:", len(found))
    print("Errors:", problems)