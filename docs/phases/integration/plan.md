# Integration Phase Plan

## Phase Goal

Verify frontend, backend, and AI integration after each implementation phase has
completed its own verification.

## Implementation Scope

- End-to-end MVP analysis flow.
- Cross-layer contract verification.
- Failure, timeout, authorization, and mismatch cases.
- Evidence capture and limitation review.

## Excluded Scope

- Bank account connection.
- Money transfer or payment execution.
- Credit score analysis.
- Financial product recommendation.

## Modules Expected To Change

- End-to-end tests.
- Contract test fixtures.
- Integration verification documentation.
- Evidence under `docs/evidence/`.

## Preconditions

- Backend, AI, and frontend phase completion criteria are met.
- Integration branch is created from the latest default branch.

## Completion Criteria

- End-to-end happy-path flow passes.
- Validation, authorization, AI failure, timeout, and contract mismatch cases pass.
- Cross-user result access is rejected.
- Sensitive values are absent from browser, server, and analysis logs.
- Evidence is stored under `docs/evidence` and linked here.
- All known limitations are documented.
