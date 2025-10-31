from pydantic import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    SECRET_KEY: str
    ADMIN_WHITELIST: str = ""
    GOOGLE_CLIENT_ID: str = ""
    GOOGLE_CLIENT_SECRET: str = ""
    GOOGLE_CALLBACK_URL: str = ""
    DATABASE_URL: str = "sqlite:///./db.sqlite"
    OPENAI_API_KEY: str = ""
    ENV: str = "development"

    class Config:
        env_file = "../.env"

settings = Settings()
# helper
def get_admin_emails():
    return [e.strip() for e in settings.ADMIN_WHITELIST.split(",") if e.strip()]