"""Configuration management for the clinical agent."""
import os
from dotenv import load_dotenv

load_dotenv()

# Hugging Face API Configuration
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY", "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")
HUGGINGFACE_MODEL = os.getenv("HUGGINGFACE_MODEL", "meta-llama/Meta-Llama-3-8B-Instruct")

# Agent Configuration
DRY_RUN_MODE = os.getenv("DRY_RUN_MODE", "false").lower() == "true"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "clinical_agent_audit.log")

# API Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
API_TIMEOUT = int(os.getenv("API_TIMEOUT", "30"))

