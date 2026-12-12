from langgraph.graph import StateGraph, START, END

from workflow.state import AgentFlowState
from agents.supervisor import supervisor_agent
from agents.researcher import researcher_agent
from agents.analyst import analyst_agent
from agents.writer import writer_agent
from agents.reviewer import reviewer_agent, review_passed


def build_workflow():
    def supervisor_node(state: AgentFlowState):
        return {"plan": supervisor_agent(state["task"])}

    def researcher_node(state: AgentFlowState):
        result = researcher_agent(state["task"], state.get("plan", ""))
        return {
            "research_items": result["items"],
            "research_summary": result["summary"],
        }

    def analyst_node(state: AgentFlowState):
        analysis = analyst_agent(
            state["task"],
            state.get("plan", ""),
            state.get("research_summary", ""),
        )
        return {"analysis": analysis}

    def writer_node(state: AgentFlowState):
        report = writer_agent(
            task=state["task"],
            plan=state.get("plan", ""),
            research_summary=state.get("research_summary", ""),
            analysis=state.get("analysis", ""),
            feedback=state.get("review_feedback", ""),
        )
        return {"draft_report": report, "final_report": report}

    def reviewer_node(state: AgentFlowState):
        feedback = reviewer_agent(
            state["task"],
            state.get("draft_report", ""),
        )
        count = state.get("review_count", 0) + 1
        passed = review_passed(feedback)
        return {
            "review_feedback": feedback,
            "review_count": count,
            "review_status": "PASS" if passed else "REVISION REQUESTED",
        }

    def route_after_review(state: AgentFlowState):
        if state.get("review_status") == "PASS":
            return "finish"
        if state.get("review_count", 0) >= state.get("max_reviews", 2):
            return "finish"
        return "revise"

    graph = StateGraph(AgentFlowState)
    graph.add_node("supervisor", supervisor_node)
    graph.add_node("researcher", researcher_node)
    graph.add_node("analyst", analyst_node)
    graph.add_node("writer", writer_node)
    graph.add_node("reviewer", reviewer_node)

    graph.add_edge(START, "supervisor")
    graph.add_edge("supervisor", "researcher")
    graph.add_edge("researcher", "analyst")
    graph.add_edge("analyst", "writer")
    graph.add_edge("writer", "reviewer")
    graph.add_conditional_edges(
        "reviewer",
        route_after_review,
        {"revise": "writer", "finish": END},
    )
    return graph.compile()


def run_workflow(task: str, max_reviews: int = 2):
    if not task.strip():
        raise ValueError("Task cannot be empty.")
    graph = build_workflow()
    result = graph.invoke({
        "task": task.strip(),
        "review_count": 0,
        "max_reviews": max(1, min(int(max_reviews), 3)),
        "review_feedback": "",
    })
    return result
