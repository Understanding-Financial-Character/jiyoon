# jiyoon

## Documentation

- [Architecture overview](docs/architecture/overview.md)
- [MVP scope](docs/development/mvp-scope.md)
- [Phase tracking](docs/phases/README.md)
- [Phase 0 foundation plan](docs/phases/phase-0-foundation/plan.md)

## Backend

```powershell
docker compose up -d db test-db
cd backend
alembic upgrade head
pytest
```
