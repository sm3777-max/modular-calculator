"""Handles loading and validating application configuration from .env files."""
import os
from dotenv import load_dotenv
from app.exceptions import ConfigurationError

def load_config() -> dict:
    """Loads configuration from environment variables."""
    load_dotenv()
    history_path = os.getenv("HISTORY_FILE_PATH")
    if not history_path:
        raise ConfigurationError("HISTORY_FILE_PATH is not set in the environment.")
    return {"HISTORY_FILE_PATH": history_path}