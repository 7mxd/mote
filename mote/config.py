import os

BASE_URL = os.environ.get("MOTE_BASE_URL", "http://localhost:11434/v1")
API_KEY = os.environ.get("MOTE_API_KEY", "ollama")
MODEL = os.environ.get("MOTE_MODEL", "qwen3:8b")
