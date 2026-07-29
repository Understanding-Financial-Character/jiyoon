# API Contracts

## Contract Metadata

- Status: Draft
- Version: 0.1.0
- Owner: Backend
- Reviewers: Frontend, AI, Security
- Effective From: Not applicable
- Replaces: None
- Breaking Change: No

## Contract Management

Machine-readable contracts are the source of truth for frontend and backend
integration:

- `docs/contracts/openapi.yaml`
- `docs/contracts/schemas/analysis-request.schema.json`
- `docs/contracts/schemas/analysis-result.schema.json`
- `docs/contracts/schemas/error.schema.json`

Markdown files explain ownership, lifecycle, and implementation rules. Any contract
change must be recorded in the active phase `progress.md` before code relies on it.

## MVP Endpoints

Phase 0 does not implement endpoints. The expected MVP API surface is limited to:

- `POST /analysis` submits analysis input.
- `GET /analysis/{analysis_id}` retrieves analysis status or result.
- Structured errors use `docs/contracts/schemas/error.schema.json`.

## Versioning And Lifecycle

- API version: `0.1.0`
- Schema version: `0.1.0`
- Initial status: Draft
- Accepted status requires owner approval, reviewer sign-off, compatibility impact
  classification, and passing contract validation.
- Breaking changes require a version change and dependent fixture updates.

## Excluded API Surface

The MVP API must not include endpoints for:

- Bank account connection.
- Money transfer or payment execution.
- Credit score lookup or calculation.
- Financial product recommendation or application.

## Change Rule

A dependent implementation must not be merged until:

1. The machine-readable contract is updated.
2. Contract owners approve the change.
3. Compatibility impact is classified.
4. Contract validation passes.
5. Frontend, backend, and AI fixtures are updated.
6. The active phase `progress.md` links the contract PR.
