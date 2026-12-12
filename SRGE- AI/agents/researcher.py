from tools.demo_research import search_demo_knowledge


def researcher_agent(task: str, plan: str):
    """Search a local demonstration knowledge base; no live web access."""
    items = search_demo_knowledge(task, limit=6)
    if not items:
        items = [{
            "title": "General research limitation",
            "content": (
                "The local demonstration knowledge base did not contain a close match. "
                "The report should clearly identify this limitation and avoid presenting "
                "unverified details as current facts."
            ),
            "tags": ["limitation"],
        }]
    summary = "\n".join(
        f"- {item['title']}: {item['content']}" for item in items
    )
    return {"items": items, "summary": summary}
