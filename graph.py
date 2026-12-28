from rag.vector_store import retrieve
from langgraph.graph import END, START, StateGraph

from agents.academic_researcher import research_papers
from agents.analysis_agent import add_ids, analyze
from agents.fact_checker import check_facts
from agents.report_generator import generate_report
from agents.research_manager import create_plan
from agents.web_researcher import research_web
from workflow.state import ResearchState


# Each node reads the state and returns only what it changed
def planner(state):
    try:
        return {"tasks": create_plan(state["topic"])}
    except Exception as error:
        return {"tasks": [], "errors": [f"Planning failed: {error}"]}


def web_research(state):
    sources, errors = research_web(state["tasks"])
    return {"web_sources": sources, "errors": errors}


def academic_research(state):
    papers, errors = research_papers(state["tasks"])
    return {"academic_sources": papers, "errors": errors}


def analyst(state):
    sources = add_ids(state["web_sources"] + state["academic_sources"])
    try:
        questions = [t["question"] for t in state["tasks"]]
        evidence = []
        # Retrieve separately so papers aren't crowded out
        for kind in ("academic", "web"):
            group = [s for s in sources if s["type"] == kind]
            evidence += retrieve(group, questions, per_question=3)
        return {"sources": sources, "analysis": analyze(state["topic"], evidence)}
    except Exception as error:
        return {"sources": sources, "analysis": {}, "errors": [str(error)]}

def fact_checker(state):
    checked = check_facts(state["analysis"], state["sources"])
    errors = [checked["error"]] if checked["error"] else []
    return {"checked": checked, "errors": errors}


def broaden(state):
    """Change the searches before trying again."""
    tasks = [{**t, "web_query": t["question"],
              "academic_query": " ".join(t["academic_query"].split()[:2])}
             for t in state["tasks"]]
    return {"tasks": tasks, "retries": state.get("retries", 0) + 1}


def writer(state):
    try:
        return {"report": generate_report(state["topic"], state["tasks"],
                                          state["sources"], state["checked"])}
    except Exception as error:
        return {"report": "", "errors": [f"Report failed: {error}"]}


# Decisions
def after_planner(state):
    return "web_research" if state["tasks"] else END


def after_research(state):
    found = state["web_sources"] or state["academic_sources"]
    return "analyst" if found else END


def after_analyst(state):
    return "fact_checker" if state["analysis"] else END


def after_check(state):
    checked = state["checked"]
    verified = any(f["status"] in ("supported", "partial")
                   for f in checked["findings"])
    if not verified and not checked["error"] and state.get("retries", 0) < 1:
        return "broaden"
    return "writer"


def build_graph():
    graph = StateGraph(ResearchState)
    for node in (planner, web_research, academic_research, analyst,
                 fact_checker, broaden, writer):
        graph.add_node(node.__name__, node)

    graph.add_edge(START, "planner")
    graph.add_conditional_edges("planner", after_planner, ["web_research", END])
    graph.add_edge("web_research", "academic_research")
    graph.add_conditional_edges("academic_research", after_research, ["analyst", END])
    graph.add_conditional_edges("analyst", after_analyst, ["fact_checker", END])
    graph.add_conditional_edges("fact_checker", after_check, ["broaden", "writer"])
    graph.add_edge("broaden", "web_research")
    graph.add_edge("writer", END)
    return graph.compile()