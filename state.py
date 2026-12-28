import operator
from typing import Annotated, TypedDict


class ResearchState(TypedDict, total=False):
    topic: str
    tasks: list
    web_sources: list
    academic_sources: list
    sources: list
    analysis: dict
    checked: dict
    report: str
    retries: int
    errors: Annotated[list, operator.add]  # new errors are added, not replaced