"""Small offline knowledge base for demonstrating the research-agent role.

This is not live web search. The UI and reports explicitly identify it as demo data.
"""


KNOWLEDGE_BASE = [
    {
        "title": "AI automation in business operations",
        "tags": ["ai", "automation", "business", "operations", "productivity"],
        "content": (
            "AI automation can assist with repetitive text-heavy workflows such as "
            "document classification, customer-support drafting, report preparation, "
            "and information extraction. Benefits depend on process quality, data "
            "availability, integration effort, and human oversight."
        ),
    },
    {
        "title": "Human oversight and governance",
        "tags": ["risk", "governance", "human", "oversight", "privacy", "security"],
        "content": (
            "Organizations should define human approval points for consequential "
            "decisions, restrict access to sensitive data, maintain audit logs, test "
            "systems for errors and bias, and provide a way to correct or escalate "
            "automated outputs."
        ),
    },
    {
        "title": "Generative AI limitations",
        "tags": ["generative", "ai", "llm", "hallucination", "accuracy"],
        "content": (
            "Generative AI systems can produce fluent but incorrect statements. "
            "Grounding responses in approved sources, displaying references, using "
            "evaluation datasets, and requiring review for high-impact use cases "
            "can reduce—but not eliminate—this risk."
        ),
    },
    {
        "title": "Small business implementation approach",
        "tags": ["small", "business", "implementation", "cost", "workflow"],
        "content": (
            "A practical pilot begins with one narrow, measurable workflow. Map the "
            "current process, establish a baseline, test on non-sensitive sample data, "
            "measure quality and time saved, collect user feedback, and expand only "
            "when the pilot meets agreed acceptance criteria."
        ),
    },
    {
        "title": "Data quality and integration",
        "tags": ["data", "quality", "integration", "systems", "documents"],
        "content": (
            "Automation quality is limited by source-data quality. Inconsistent "
            "formats, duplicate records, missing fields, and disconnected systems "
            "can cause errors. Data validation, clear ownership, access controls, "
            "and integration testing are important."
        ),
    },
    {
        "title": "Measuring automation outcomes",
        "tags": ["metrics", "measurement", "roi", "quality", "productivity"],
        "content": (
            "Useful pilot measures include task completion time, error rate, human "
            "correction rate, user satisfaction, escalation rate, operating cost, "
            "and the proportion of tasks completed successfully. Define the metric "
            "and baseline before deployment."
        ),
    },
]


def search_demo_knowledge(query: str, limit: int = 6):
    words = {
        word.lower().strip(".,!?;:")
        for word in query.split()
        if len(word) > 2
    }
    scored = []
    for item in KNOWLEDGE_BASE:
        searchable = set(item["tags"])
        searchable.update(item["title"].lower().split())
        score = len(words & searchable)
        if score:
            scored.append((score, item))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in scored[:limit]]
