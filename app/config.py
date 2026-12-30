"""Application settings, read from environment variables."""

import os

from dotenv import load_dotenv

load_dotenv()

# MySQL in production, e.g. mysql+pymysql://user:pass@localhost:3306/app_db
# Falls back to SQLite so the sample runs with zero setup.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./app.db")
SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
