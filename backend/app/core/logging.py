import logging
import re
import time
import uuid
from collections.abc import Awaitable, Callable
from contextvars import ContextVar

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.config import get_settings

TRACE_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
trace_id_context: ContextVar[str] = ContextVar("trace_id", default="unknown")


def get_trace_id() -> str:
    return trace_id_context.get()


def resolve_trace_id(incoming_trace_id: str | None) -> str:
    if incoming_trace_id and TRACE_ID_PATTERN.fullmatch(incoming_trace_id):
        return incoming_trace_id
    return uuid.uuid4().hex


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s trace_id=%(trace_id)s %(message)s",
    )
    trace_filter = TraceIdLogFilter()
    root_logger = logging.getLogger()
    root_logger.addFilter(trace_filter)
    for handler in root_logger.handlers:
        handler.addFilter(trace_filter)


class TraceIdLogFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        if not hasattr(record, "trace_id"):
            record.trace_id = get_trace_id()
        return True


class TraceIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        settings = get_settings()
        trace_id = resolve_trace_id(request.headers.get(settings.request_trace_header))
        token = trace_id_context.set(trace_id)
        request.state.trace_id = trace_id
        started_at = time.perf_counter()
        try:
            response = await call_next(request)
            return response
        finally:
            duration_ms = round((time.perf_counter() - started_at) * 1000, 2)
            status_code = locals().get("response").status_code if "response" in locals() else 500
            logging.getLogger("app.request").info(
                "request_completed method=%s path=%s statusCode=%s durationMs=%s",
                request.method,
                request.url.path,
                status_code,
                duration_ms,
                extra={
                    "trace_id": trace_id,
                    "method": request.method,
                    "path": request.url.path,
                    "status_code": status_code,
                    "duration_ms": duration_ms,
                },
            )
            if "response" in locals():
                response.headers[settings.request_trace_header] = trace_id
            trace_id_context.reset(token)
