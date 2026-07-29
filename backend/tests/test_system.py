from httpx import AsyncClient


async def test_health_returns_trace_id(client: AsyncClient) -> None:
    response = await client.get("/health", headers={"X-Trace-Id": "test-trace"})

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Trace-Id"] == "test-trace"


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
