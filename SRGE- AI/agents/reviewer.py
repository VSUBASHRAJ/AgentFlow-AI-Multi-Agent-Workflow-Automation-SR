from agents.common import invoke_text


def reviewer_agent(task: str, report: str) -> str:
    return invoke_text(
        """You are a strict report quality reviewer.
Check whether the report addresses the task, has clear structure, distinguishes
evidence from assumptions, avoids unsupported facts, and includes limitations.
Return:
VERDICT: PASS or REVISE
STRENGTHS: ...
ISSUES: ...
RECOMMENDATIONS: ...
Use REVISE only for material problems. Do not demand live citations when the
workflow is explicitly using local demo research data.""",
        f"TASK:\n{task}\n\nREPORT:\n{report}\n\nReview this report.",
    )


def review_passed(feedback: str) -> bool:
    first_lines = "\n".join(feedback.strip().splitlines()[:3]).upper()
    return "VERDICT: PASS" in first_lines or "VERDICT: PASS" in feedback.upper()
