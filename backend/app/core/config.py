from functools import lru_cache
from typing import Literal

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="forbid",
    )

    project_name: str = "Financial Character Analysis API"
    environment: Literal["local", "test", "docker", "staging", "production"] = "local"
    api_version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"
    database_url: str | None = Field(
        default=None,
        description="Async SQLAlchemy database URL.",
    )
    request_trace_header: str = "X-Trace-Id"

    @model_validator(mode="after")
    def validate_database_url(self) -> "Settings":
        if self.database_url:
            return self
        if self.environment in {"local", "test"}:
            self.database_url = "postgresql+asyncpg://app:app@localhost:5432/jiyoon"
            return self
        raise ValueError("DATABASE_URL is required outside local/test environments.")


@lru_cache
def get_settings() -> Settings:
    return Settings()
