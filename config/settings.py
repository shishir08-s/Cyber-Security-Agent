"""
Application Settings
"""

import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
DEFAULT_PROVIDER = os.getenv("DEFAULT_PROVIDER", "Gemini")

MODEL_NAME = "gemini-2.5-flash"
TEMPERATURE = 0.7