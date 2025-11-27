import os
from dotenv import load_dotenv

load_dotenv()

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./crm_leads.db")
DATABASE_ECHO = os.getenv("DATABASE_ECHO", "false").lower() == "true"

# API
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_RELOAD = os.getenv("API_RELOAD", "true").lower() == "true"

# App
DEBUG = os.getenv("DEBUG", "true").lower() == "true"