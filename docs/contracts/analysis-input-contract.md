# Analysis Input Contract

## Status

Draft for MVP planning. No runtime implementation is included in Phase 0.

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
- Do not log sensitive values unless they are test fixtures approved for documentation.
- Keep analysis input minimal and purpose-bound.

## Open Questions

- Exact MVP field names are not finalized in Phase 0.
- Validation limits and enum values will be finalized in the backend and frontend
  phases.
