# Backend Phase Verification

## Execution Commands

- `docker compose up -d --wait db test-db`
- `cd backend; $env:DATABASE_URL="postgresql+asyncpg://app:app@localhost:5432/jiyoon"; alembic upgrade head`
- `cd backend; $env:DATABASE_URL="postgresql+asyncpg://app:app@localhost:5433/jiyoon_test"; pytest`
- `docker compose up -d api`
- `Invoke-WebRequest http://localhost:8000/health`
- `Invoke-WebRequest http://localhost:8000/ready`
- `Invoke-WebRequest http://localhost:8000/api/v1/meta`
- `cd backend; .\.venv\Scripts\python -m compileall app migrations tests`
- `cd backend; .\.venv\Scripts\python -m pytest tests/test_system.py`
- `cd backend; .\.venv\Scripts\python -c "from app.main import app; schema = app.openapi(); assert schema['info']['version'] == '0.1.0'; assert '/health' in schema['paths']; assert '/ready' in schema['paths']; assert '/api/v1/meta' in schema['paths']; print('openapi ok')"`
- `docker compose config`
- `.github/workflows/backend.yml`

## Test Results

- Dependency installation passed after explicitly limiting setuptools package
  discovery to `app*`.
- Python compile check passed for `app`, `migrations`, and `tests`.
- `ruff check .`: passed.
- `pytest tests/test_system.py tests/test_config.py`: passed, 8 tests.
- Full `pytest` with
  `DATABASE_URL=postgresql+asyncpg://app:app@localhost:5433/jiyoon_test`: failed,
  1 failed and 8 passed.
- Failure cause: `test-db` could not be started because Docker daemon access was
  unavailable, so `/ready` returned 503 instead of 200.

## API Verification Results

- OpenAPI generation check passed for `/health`, `/ready`, and `/api/v1/meta`.
- `docker compose config` passed, with a local warning that
  `C:\Users\fins\.docker\config.json` could not be read.
- GitHub Actions workflow added to run `docker compose up -d --wait db test-db`,
  `docker compose build api`, Alembic upgrade/downgrade/upgrade, full pytest,
  OpenAPI generation, `docker compose up -d --wait api`, and HTTP checks for
  `/health`, `/ready`, and `/api/v1/meta`.
- `docker compose up -d db test-db` failed because Docker Desktop Linux engine was
  unavailable.
- `alembic upgrade head` failed with database connection refused because PostgreSQL
  was not running.
- Runtime HTTP checks against `localhost:8000` were not executed because the API
  container could not be started without Docker daemon access.

## Screen Or Terminal Evidence

Docker daemon failure:

```text
open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

Full pytest result:

```text
collected 4 items
tests/test_ready.py F
tests/test_system.py ...
1 failed, 3 passed
```

OpenAPI check:

```text
openapi ok
```

System and config test result:

```text
tests/test_system.py ...... [75%]
tests/test_config.py .. [100%]
8 passed
```

Ruff:

```text
All checks passed!
```

Full pytest without running `test-db`:

```text
tests/test_ready.py F
tests/test_config.py ..
tests/test_system.py ......
1 failed, 8 passed
```

Troubleshooting:

- `docs/troubleshooting/docker-daemon-unavailable-be-phase-1.md`

## Known Limitations

- BE Phase 1 does not implement analysis submission, analysis result retrieval,
  authentication, authorization, or AI analysis.
