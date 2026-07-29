import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_database_url_is_required_outside_local_and_test(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(ValidationError):
        Settings(environment="production")


def test_local_environment_gets_development_database_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DATABASE_URL", raising=False)

    settings = Settings(environment="local")

    assert settings.database_url == "postgresql+asyncpg://app:app@localhost:5432/jiyoon"
