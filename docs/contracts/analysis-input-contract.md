# Analysis Input Contract

## Contract Metadata

- Status: Draft
- Version: 0.1.0
- Owner: Backend
- Reviewers: Frontend, AI, Security
- Effective From: Not applicable
- Replaces: None
- Breaking Change: No

## Source Of Truth

The machine-readable input schema is
`docs/contracts/schemas/analysis-request.schema.json`.

## Allowed Input Categories

- User-provided profile attributes needed for MVP analysis.
- User-provided financial scenario information.
- User goals, concerns, and preferences that do not imply product recommendation.
- Client and request metadata required for traceability.

## Disallowed Input Categories

- Live bank account credentials or tokens.
- Payment credentials.
- Credit bureau data.
- Credit score values unless explicitly added by a later approved contract change.
- Product application data.

## Data Handling Requirements

- Classify each field using `docs/security/data-classification.md`.
- Sensitive and Restricted values must never be written to application logs.
- Test fixtures must be fully synthetic and classified as Internal.
- Keep analysis input minimal and purpose-bound.

## Open Questions

- Validation limits and enum values may be revised before the contract moves from
  Draft to Accepted.
