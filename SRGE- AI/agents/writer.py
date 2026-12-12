from agents.common import invoke_text


def writer_agent(task: str, plan: str, research_summary: str, analysis: str, feedback: str = "") -> str:
    return invoke_text(
        """You are a professional report writer. Produce a polished report in
Markdown with: Title, Executive Summary, Scope and Approach, Findings,
Analysis, Recommendations, Risks and Limitations, and Conclusion.
Use only information supported by the supplied notes and analysis. Do not
invent sources, quotations, dates, or numerical evidence. Clearly label
assumptions and the local-demo research limitation where relevant.
Apply reviewer feedback if provided.""",
        f"TASK:\n{task}\n\nPLAN:\n{plan}\n\nRESEARCH:\n{research_summary}\n\nANALYSIS:\n{analysis}\n\nREVIEWER FEEDBACK:\n{feedback or 'No previous feedback.'}\n\nWrite the final report.",
    )
