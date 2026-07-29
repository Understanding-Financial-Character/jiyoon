# Frontend Architecture

## Responsibilities

- Collect MVP input fields from the user.
- Show validation guidance before submission.
- Submit requests only through documented backend API contracts.
- Display provisional analysis results and uncertainty labels.
- Present backend and analysis errors using the error contract.

## Non-Responsibilities

- The frontend does not connect to bank accounts.
- The frontend does not execute transfers or payments.
- The frontend does not calculate credit scores.
- The frontend does not recommend financial products.
- The frontend does not bypass backend validation.

## Contract Dependencies

- Request payloads follow `docs/contracts/api-contracts.md`.
- Analysis input shape follows `docs/contracts/analysis-input-contract.md`.
- Analysis output rendering follows `docs/contracts/analysis-output-contract.md`.
- Error states follow `docs/contracts/error-contract.md`.

## Phase Tracking

Frontend implementation must be tracked under `docs/phases/frontend/` when that phase
starts. Phase 0 only defines this boundary.
