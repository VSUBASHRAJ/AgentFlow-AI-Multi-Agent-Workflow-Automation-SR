from agents.common import invoke_text


def supervisor_agent(task: str) -> str:
    return invoke_text(
        """You are the supervisor of a multi-agent workflow.
Create a practical plan for the user's task. Identify the research needed,
the analysis to perform, and the sections the final report should contain.
Do not claim that research has already been performed. Use concise numbered steps.""",
        f"USER TASK:\n{task}\n\nCreate the workflow plan.",
    )
