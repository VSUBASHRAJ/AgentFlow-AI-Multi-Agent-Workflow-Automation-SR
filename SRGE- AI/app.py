import streamlit as st
from datetime import datetime

from config import APP_NAME
from workflow.graph import run_workflow
from database.history import init_db, save_task, list_tasks
from tools.report_tool import create_pdf_report

st.set_page_config(page_title=APP_NAME, page_icon="🤖", layout="wide")
init_db()

if "last_result" not in st.session_state:
    st.session_state.last_result = None

st.title("🤖 AgentFlow AI")
st.caption("Multi-Agent AI Workflow Automation powered by LangGraph and local Ollama models")

with st.sidebar:
    st.header("Workflow settings")
    st.info("Local demo mode: agents use built-in sample research data. No web API key is required.")
    max_reviews = st.slider("Maximum review attempts", 1, 3, 2)
    st.divider()
    st.subheader("Recent tasks")
    history = list_tasks(limit=8)
    if not history:
        st.caption("No completed tasks yet.")
    for item in history:
        with st.expander(f"{item['created_at']} · {item['status']}"):
            st.write(item["task"])

task_tab, history_tab = st.tabs(["🚀 Run workflow", "🗂️ Task history"])

with task_tab:
    st.subheader("Describe the task")
    task = st.text_area(
        "Task description",
        placeholder="Example: Research the benefits and risks of AI automation for small businesses, analyze the opportunities, and prepare an implementation report.",
        height=130,
    )
    run = st.button("Run multi-agent workflow", type="primary", use_container_width=True)

    if run:
        if not task.strip():
            st.warning("Enter a task before starting the workflow.")
        else:
            try:
                with st.status("Agents are collaborating...", expanded=True) as status:
                    st.write("1. Supervisor is planning the task.")
                    result = run_workflow(task.strip(), max_reviews=max_reviews)
                    st.write("2. Research agent completed.")
                    st.write("3. Analyst agent completed.")
                    st.write("4. Writer and reviewer completed.")
                    status.update(label="Workflow completed", state="complete", expanded=False)

                st.session_state.last_result = result
                task_id = save_task(
                    task=task.strip(),
                    final_report=result.get("final_report", ""),
                    status="completed",
                    review_count=result.get("review_count", 0),
                )
                st.session_state.last_task_id = task_id
                st.success("Workflow completed successfully.")
            except Exception as exc:
                st.error(f"Workflow failed: {exc}")
                st.info("Check that Ollama is running and the configured model is installed.")

    result = st.session_state.last_result
    if result:
        st.divider()
        st.subheader("Workflow results")

        c1, c2, c3 = st.columns(3)
        c1.metric("Review attempts", result.get("review_count", 0))
        c2.metric("Research items", len(result.get("research_items", [])))
        c3.metric("Reviewer status", result.get("review_status", "Not available"))

        with st.expander("Supervisor plan", expanded=True):
            st.markdown(result.get("plan", "No plan returned."))

        with st.expander("Research findings"):
            st.markdown(result.get("research_summary", "No research findings."))
            for item in result.get("research_items", []):
                st.markdown(f"- **{item.get('title', 'Research item')}**: {item.get('content', '')}")

        with st.expander("Analysis"):
            st.markdown(result.get("analysis", "No analysis returned."))

        with st.expander("Reviewer feedback"):
            st.markdown(result.get("review_feedback", "No review feedback."))

        st.subheader("Final report")
        st.markdown(result.get("final_report", ""))

        pdf_bytes = create_pdf_report(
            task=result.get("task", task),
            report=result.get("final_report", ""),
            plan=result.get("plan", ""),
            review_feedback=result.get("review_feedback", ""),
        )
        st.download_button(
            "⬇️ Download PDF report",
            data=pdf_bytes,
            file_name="agentflow_report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

with history_tab:
    st.subheader("Saved workflow history")
    history = list_tasks(limit=50)
    if not history:
        st.info("No task history yet.")
    else:
        for item in history:
            with st.expander(f"{item['created_at']} · {item['status']}"):
                st.markdown(f"**Task:** {item['task']}")
                st.markdown(item["final_report"] or "No report saved.")
                st.caption(f"Review attempts: {item['review_count']}")
