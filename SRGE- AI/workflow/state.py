from typing import TypedDict, List, Dict, Any


class AgentFlowState(TypedDict, total=False):
    task: str
    plan: str
    research_items: List[Dict[str, Any]]
    research_summary: str
    analysis: str
    draft_report: str
    final_report: str
    review_feedback: str
    review_status: str
    review_count: int
    max_reviews: int
