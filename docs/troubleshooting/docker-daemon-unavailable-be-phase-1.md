# Docker Daemon Unavailable During BE Phase 1 Verification

## Problem Situation

`docker compose up -d db test-db` failed during BE Phase 1 verification on Windows.

## Impact

PostgreSQL and test PostgreSQL containers could not be started. As a result,
Alembic upgrade, `/ready`, Docker Compose API startup, and the database-backed
integration test could not complete successfully in this environment.

## Reproduction Steps

Run:

```powershell
docker compose up -d --wait db test-db
```

Observed result:

```text
open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

## Cause

Docker CLI is installed, but Docker Desktop's Linux engine pipe is unavailable. This
usually means Docker Desktop is not running, the Linux engine is disabled, or the
current Windows session cannot access the daemon.

## Alternatives Considered

- Run PostgreSQL directly outside Docker.
- Switch tests to SQLite.
- Keep PostgreSQL as the required verification target and record the environment
  blocker.

## Resolution

Kept PostgreSQL as the required backend verification target because BE Phase 1
explicitly requires PostgreSQL and Docker Compose. Added structured readiness
failure handling so `/ready` returns a 503 error response when the database is
unavailable. Added a GitHub Actions workflow that runs the required Docker Compose,
Alembic, pytest, OpenAPI, and container HTTP checks in an environment with Docker
available.

## Verification Result

- `docker compose config` passed and parsed the Compose file.
- `docker compose up -d --wait db test-db` failed because Docker daemon access was
  unavailable.
- `pytest tests/test_system.py tests/test_config.py` passed.
- Full `pytest` failed only on the database-backed `/ready` integration test because
  `test-db` could not be started.
- GitHub Actions is expected to provide the authoritative merge-gating verification
  for the Docker-backed completion criteria.

## Remaining Limitations

Full BE Phase 1 completion still requires Docker Desktop or another PostgreSQL
instance to be available, then rerunning Alembic, full pytest, and endpoint checks.
