import logging
from http import HTTPStatus
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger(__name__)


class ErrorResponse(BaseModel):
    code: str = Field(..., examples=["VALIDATION_ERROR"])
    message: str
    traceId: str


def _trace_id(request: Request) -> str:
    return getattr(request.state, "trace_id", "unknown")


def error_payload(code: str, message: str, request: Request) -> dict[str, Any]:
    return ErrorResponse(code=code, message=message, traceId=_trace_id(request)).model_dump()


def install_exception_handlers(app: FastAPI) -> None:
    async def http_exception_handler(
        request: Request,
        exc: HTTPException | StarletteHTTPException,
    ) -> JSONResponse:
        try:
            phrase = HTTPStatus(exc.status_code).phrase
        except ValueError:
            phrase = "Error"
        message = exc.detail if isinstance(exc.detail, str) else phrase
        code = "HTTP_ERROR"
        if exc.status_code == 404:
            code = "NOT_FOUND"
        elif exc.status_code == 401:
            code = "AUTHENTICATION_REQUIRED"
        elif exc.status_code == 403:
            code = "AUTHORIZATION_REJECTED"
        elif exc.status_code == 503:
            code = "READY_CHECK_FAILED"
        return JSONResponse(
            status_code=exc.status_code,
            content=error_payload(code=code, message=message, request=request),
        )

    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=422,
            content=error_payload(
                code="VALIDATION_ERROR",
                message="Request validation failed.",
                request=request,
            ),
        )

    @app.exception_handler(Exception)
    async def unexpected_exception_handler(
        request: Request,
        exc: Exception,
    ) -> JSONResponse:
        logger.exception(
            "Unhandled request exception",
            extra={"trace_id": _trace_id(request)},
        )
        return JSONResponse(
            status_code=500,
            content=error_payload(
                code="UNEXPECTED_ERROR",
                message="Unexpected server error.",
                request=request,
            ),
        )
