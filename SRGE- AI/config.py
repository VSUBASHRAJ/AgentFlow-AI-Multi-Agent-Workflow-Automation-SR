import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "AgentFlow AI"
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
LLM_MODEL = os.getenv("LLM_MODEL", "qwen2.5:1.5b")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.2"))
NUM_PREDICT = int(os.getenv("NUM_PREDICT", "700"))
DATABASE_PATH = os.getenv("DATABASE_PATH", "database/agentflow.db")
MAX_REVIEW_ATTEMPTS = int(os.getenv("MAX_REVIEW_ATTEMPTS", "2"))
