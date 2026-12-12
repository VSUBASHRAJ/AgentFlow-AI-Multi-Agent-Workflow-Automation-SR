# AgentFlow AI — Multi-Agent Workflow Automation

AgentFlow AI is a local multi-agent workflow demo built with Python, Streamlit,
LangGraph, LangChain, Ollama and Qwen 2.5 1.5B.

A supervisor plans the task. A researcher searches a small offline demonstration
knowledge base. An analyst produces structured insights. A writer creates a
report. A reviewer checks quality and can route the report back to the writer
for a limited revision cycle. The final report can be downloaded as a PDF.

## Features

- Supervisor, researcher, analyst, writer and reviewer agents
- LangGraph shared state and conditional review loop
- Local Ollama LLM; no paid model API key
- Offline demo research tool (not live web search)
- Streamlit workflow interface
- SQLite task history
- PDF report generation using ReportLab
- Configurable review-attempt limit

## Requirements

- Python 3.10 or newer (Python 3.11 recommended)
- Ollama installed and running
- Qwen 2.5 1.5B model downloaded

## Windows PowerShell setup

```powershell
git clone https://github.com/YOUR-USERNAME/agentflow-ai.git
cd agentflow-ai

py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt

Copy-Item .env.example .env
ollama pull qwen2.5:1.5b

streamlit run app.py
```

If PowerShell blocks virtual environment activation, use Command Prompt:

```cmd
venv\\Scripts\\activate.bat
```

Then install requirements and run Streamlit.

## Ollama

Check the model is available:

```bash
ollama list
```

The default model is `qwen2.5:1.5b`. Ollama must be running at
`http://localhost:11434` unless configured otherwise in `.env`.

## Workflow

START -> Supervisor -> Researcher -> Analyst -> Writer -> Reviewer

The reviewer either routes the report back to the writer for revision or ends
the graph when it passes or the maximum review attempts are reached.

## Important research limitation

The researcher uses `tools/demo_research.py`, a small local sample knowledge base.
It does not browse the internet and does not provide current news or verified
external citations. The application labels this limitation in its interface
and generated PDF. Replace this tool with an approved search integration if
live research is required.

## Project structure

```text
agentflow-ai/
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── agents/
├── workflow/
├── tools/
├── database/
└── outputs/
```

## Future improvements

- Live search tool integration
- Structured Pydantic agent outputs
- Unit and integration tests
- LangSmith tracing (optional)
- Human approval checkpoints
- Agent-level token/cost/latency metrics
- Docker deployment and authentication

## Security

Do not commit `.env`, database files, confidential prompts, or private data.
This is a local portfolio demonstration, not a security-reviewed production system.
