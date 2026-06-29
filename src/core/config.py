"""
CyberMentor AI
Configuration Manager

Purpose:
Stores application configuration.
Later this file will load API keys, database settings,
and application preferences.

Author: Shishir Pokharel
"""

from pathlib import Path

# Root project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Important directories
DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"
RESOURCES_DIR = PROJECT_ROOT / "resources"

# Application settings
DEBUG = True