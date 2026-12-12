from io import BytesIO
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether
)


def _markdown_to_story(text, styles):
    story = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            story.append(Spacer(1, 3))
            continue
        if line.startswith("### "):
            story.append(Paragraph(escape(line[4:]), styles["Heading3"]))
        elif line.startswith("## "):
            story.append(Paragraph(escape(line[3:]), styles["Heading2"]))
        elif line.startswith("# "):
            story.append(Paragraph(escape(line[2:]), styles["Heading1"]))
        elif line.startswith("- ") or line.startswith("* "):
            story.append(Paragraph("• " + escape(line[2:]), styles["BodyText"]))
        else:
            story.append(Paragraph(escape(line), styles["BodyText"]))
    return story


def create_pdf_report(task: str, report: str, plan: str = "", review_feedback: str = "") -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title="AgentFlow AI Workflow Report",
        author="AgentFlow AI",
    )
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="CoverTitle", parent=styles["Title"],
        alignment=TA_CENTER, textColor=colors.HexColor("#17365D"),
        spaceAfter=12,
    ))
    story = [
        Paragraph("AgentFlow AI", styles["CoverTitle"]),
        Paragraph("Multi-Agent Workflow Report", styles["Heading2"]),
        Spacer(1, 8),
        Paragraph("<b>Task:</b> " + escape(task), styles["BodyText"]),
        Spacer(1, 10),
    ]
    if plan:
        story.append(Paragraph("Supervisor Plan", styles["Heading1"]))
        story.extend(_markdown_to_story(plan, styles))
        story.append(Spacer(1, 8))

    story.append(Paragraph("Final Report", styles["Heading1"]))
    story.extend(_markdown_to_story(report, styles))

    if review_feedback:
        story.append(Spacer(1, 10))
        story.append(Paragraph("Reviewer Notes", styles["Heading1"]))
        story.extend(_markdown_to_story(review_feedback, styles))

    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "<i>Generated locally by AgentFlow AI. Research uses an offline demonstration "
        "knowledge base; verify important information independently.</i>",
        styles["Italic"],
    ))
    doc.build(story)
    return buffer.getvalue()
