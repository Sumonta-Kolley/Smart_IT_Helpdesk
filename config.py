import os

APP_NAME = "Ollama Helpdesk AI Assistant"

OLLAMA_MODEL = "gemma4:latest"
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "helpdesk.db")

MAX_HISTORY_MESSAGES = 20
