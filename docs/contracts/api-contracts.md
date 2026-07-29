# API Contracts

## Contract Management

API contracts are the source of truth for frontend and backend integration. Any
contract change must be recorded in the active phase `progress.md` before code relies
on it.

## MVP Endpoints

Phase 0 does not implement endpoints. The expected MVP API surface is limited to:

- Submit analysis input.
- Retrieve analysis status or result.
- Return structured errors.

## Excluded API Surface

The MVP API must not include endpoints for:

- Bank account connection.
- Money transfer or payment execution.
- Credit score lookup or calculation.
- Financial product recommendation or application.

## Change Rule

When a contract changes:

- Update the relevant file in `docs/contracts/`.
- Record the change in the active phase `progress.md`.
- Add verification steps in the active phase `verification.md`.
- Link any troubleshooting entry if the change was caused by a recurring or
  production-relevant issue.
