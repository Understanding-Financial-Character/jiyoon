from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies import get_db_session
from app.core.config import get_settings
from app.core.responses import HealthResponse, MetaResponse

api_router = APIRouter()
db_session_dependency = Depends(get_db_session)


@api_router.get("/health", response_model=HealthResponse, tags=["system"])
async def health() -> HealthResponse:
    return HealthResponse(status="ok")


@api_router.get("/ready", response_model=HealthResponse, tags=["system"])
async def ready(db: AsyncSession = db_session_dependency) -> HealthResponse:
    try:
        await db.execute(text("SELECT 1"))
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Readiness check failed.") from exc
    return HealthResponse(status="ready")


@api_router.get("/api/v1/meta", response_model=MetaResponse, tags=["system"])
async def meta() -> MetaResponse:
    settings = get_settings()
    return MetaResponse(
        name=settings.project_name,
        version=settings.api_version,
        environment=settings.environment,
    )
