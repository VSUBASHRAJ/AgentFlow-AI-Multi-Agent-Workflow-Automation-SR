from agents.common import invoke_text


def analyst_agent(task: str, plan: str, research_summary: str) -> str:
    return invoke_text(
        """You are an analytical agent. Analyze only the supplied task, plan,
and research notes. Separate supported observations from assumptions.
Identify opportunities, risks, constraints, and practical recommendations.
Because the research notes may be a small local demo dataset, state limitations
instead of inventing statistics, citations, or recent facts.""",
        f"TASK:\n{task}\n\nPLAN:\n{plan}\n\nRESEARCH NOTES:\n{research_summary}\n\nWrite a structured analysis.",
    )
