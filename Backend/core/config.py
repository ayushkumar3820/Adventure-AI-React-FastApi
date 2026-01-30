from typing import List
from pydantic_settings import BaseSettings
from pydantic import field_validator
import os


class Settings(BaseSettings):
    # App
    API_PREFIX: str = "/api"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str | None = None

    # CORS
    ALLOWED_ORIGINS: List[str] = []

    # OpenAI
    OPENAI_API_KEY: str = ""

    @field_validator("ALLOWED_ORIGINS", mode="before")
    def parse_allowed_origins(cls, v):
        # Accept list or comma-separated string
        if isinstance(v, list):
            return v
        if isinstance(v, str):
            return [i.strip() for i in v.split(",") if i.strip()]
        return []

    def __init__(self, **values):
        super().__init__(**values)

        # If NOT debug, build PostgreSQL URL
        if not self.DEBUG:
            db_user = os.getenv("DB_USER")
            db_password = os.getenv("DB_PASSWORD")
            db_host = os.getenv("DB_HOST")
            db_port = os.getenv("DB_PORT")
            db_name = os.getenv("DB_NAME")

            self.DATABASE_URL = (
                f"postgresql://{db_user}:{db_password}"
                f"@{db_host}:{db_port}/{db_name}"
            )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True
        extra = "allow"   # ⭐ prevent crash if extra env vars exist


settings = Settings()
