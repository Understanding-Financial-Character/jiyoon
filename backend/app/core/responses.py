from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str


class MetaResponse(BaseModel):
    name: str
    version: str
    environment: str
