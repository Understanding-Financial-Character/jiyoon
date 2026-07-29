# Backend Orchestration Architecture

## Responsibilities

- Receive and validate MVP API requests.
- Apply data classification and logging restrictions.
- Coordinate approved analysis input with the AI analysis layer.
- Return responses that match the documented API and error contracts.
- Record operational metadata needed for debugging without storing unnecessary
  sensitive data.

## Non-Responsibilities

- The backend does not connect to live bank accounts in the MVP.
- The backend does not initiate money movement.
- The backend does not calculate or fetch credit scores.
- The backend does not select or recommend financial products.

## Contract Dependencies

- Public endpoint behavior is documented in `docs/contracts/api-contracts.md`.
- Accepted analysis input is documented in
  `docs/contracts/analysis-input-contract.md`.
- Returned analysis output is documented in
  `docs/contracts/analysis-output-contract.md`.
- Error shape is documented in `docs/contracts/error-contract.md`.

## Phase Tracking

Backend implementation must be tracked under `docs/phases/backend/` when that phase
starts. Phase 0 only defines this boundary.
