import logging

from httpx import AsyncClient

from app.main import app


async def test_health_returns_trace_id(client: AsyncClient) -> None:
    response = await client.get("/health", headers={"X-Trace-Id": "test-trace"})

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Trace-Id"] == "test-trace"


async def test_invalid_trace_id_is_replaced(client: AsyncClient) -> None:
    response = await client.get("/health", headers={"X-Trace-Id": "<bad trace id>"})

    assert response.status_code == 200
    assert response.headers["X-Trace-Id"] != "<bad trace id>"
    assert len(response.headers["X-Trace-Id"]) == 32


async def test_meta_returns_openapi_metadata(client: AsyncClient) -> None:
    response = await client.get("/api/v1/meta")

    assert response.status_code == 200
    assert response.json()["version"] == "0.1.0"


async def test_not_found_error_shape_includes_trace_id(client: AsyncClient) -> None:
    response = await client.get("/missing", headers={"X-Trace-Id": "missing-trace"})

    assert response.status_code == 404
    assert response.json() == {
        "code": "NOT_FOUND",
        "message": "Not Found",
        "traceId": "missing-trace",
    }


async def test_request_log_includes_trace_id(client: AsyncClient, caplog) -> None:
    with caplog.at_level(logging.INFO, logger="app.request"):
        response = await client.get("/health", headers={"X-Trace-Id": "log-trace"})

    assert response.status_code == 200
    assert any(
        record.message.startswith("request_completed method=GET path=/health statusCode=200")
        and record.trace_id == "log-trace"
        for record in caplog.records
    )


async def test_unexpected_error_is_logged_with_trace_id(client: AsyncClient, caplog) -> None:
    @app.get("/__test/unexpected-error")
    async def unexpected_error():
        raise RuntimeError("test failure")

    with caplog.at_level(logging.ERROR, logger="app.core.exceptions"):
        response = await client.get(
            "/__test/unexpected-error",
            headers={"X-Trace-Id": "error-trace"},
        )

    assert response.status_code == 500
    assert response.json() == {
        "code": "UNEXPECTED_ERROR",
        "message": "Unexpected server error.",
        "traceId": "error-trace",
    }
    assert any(
        record.message == "Unhandled request exception" and record.trace_id == "error-trace"
        for record in caplog.records
    )
