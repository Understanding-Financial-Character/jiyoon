from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    project_name: str = "Financial Character Analysis API"
    environment: str = "local"
    api_version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"
    database_url: str = Field(
        default="postgresql+asyncpg://app:app@localhost:5432/jiyoon",
        description="Async SQLAlchemy database URL.",
    )
    request_trace_header: str = "X-Trace-Id"


@lru_cache
def get_settings() -> Settings:
    return Settings()
