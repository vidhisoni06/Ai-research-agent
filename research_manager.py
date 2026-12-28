import json

from tools.llm import ask_llm

NEEDED_KEYS = ["question", "web_query", "academic_query"]


def parse_plan(reply):
    """Turn Gemini's reply into a checked list of tasks."""
    # Ignore any extra text before or after the JSON
    start = reply.find("{")
    end = reply.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("The reply contains no JSON.")

    tasks = json.loads(reply[start:end + 1]).get("tasks")
    if not isinstance(tasks, list) or not tasks:
        raise ValueError("The reply contains no tasks.")

    for task in tasks:
        if not isinstance(task, dict):
            raise ValueError("A task has the wrong format.")
        for key in NEEDED_KEYS:
            if not isinstance(task.get(key), str) or not task[key].strip():
                raise ValueError(f"A task is missing '{key}'.")

    return tasks[:3]  # limit the number of searches


def create_plan(topic):
    """Ask Gemini to break a topic into research tasks."""
    prompt = f"""You are a research manager.
Break the topic below into exactly 3 different research questions.

Topic: {topic}

Reply with JSON only, in this format:
{{"tasks": [{{"question": "...", "web_query": "...", "academic_query": "..."}}]}}

Rules:
- web_query: a short web search of under 12 words.
- academic_query: 2 to 4 keywords, without AND or OR.
- academic_query: start with the main subject of the topic, such as "crop disease".
"""
    # Try twice, in case the first reply is badly formatted
    for attempt in range(2):
        try:
            return parse_plan(ask_llm(prompt))
        except ValueError as error:
            last_error = error
    raise RuntimeError(f"Could not create a research plan: {last_error}")


if __name__ == "__main__":
    topic = input("Enter a topic: ")
    for number, task in enumerate(create_plan(topic), start=1):
        print(f"\n{number}. {task['question']}")
        print("   Web:", task["web_query"])
        print("   Papers:", task["academic_query"])