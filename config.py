from pathlib import Path
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

class Config:
    BASE_DIR = BASE_DIR
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production")
    DATABASE_PATH = Path(os.getenv("DATABASE_PATH", str(BASE_DIR / "predictive_maintenance.db")))
    MODEL_PATH = Path(os.getenv("MODEL_PATH", str(BASE_DIR / "models" / "predictive_maintenance_model.pkl")))
    CHROMA_PATH = Path(os.getenv("CHROMA_PATH", str(BASE_DIR / "chroma_db")))
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    DEBUG = os.getenv("DEBUG", "false").lower() in {"1", "true", "yes", "on"}
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
    LOG_DIR = Path(os.getenv("LOG_DIR", str(BASE_DIR / "logs")))
    LOG_FILE = LOG_DIR / os.getenv("LOG_FILE_NAME", "app.log")
