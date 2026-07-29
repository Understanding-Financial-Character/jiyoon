# Error Contract

## Status

Draft for MVP planning. No runtime implementation is included in Phase 0.

## Error Shape

Errors should be structured so frontend, backend, and AI layers can distinguish:

- Validation errors.
- Authentication or authorization errors.
- Analysis unavailable errors.
- Contract mismatch errors.
- Unexpected system errors.

## Required Error Fields

- Stable error code.
- Human-readable message safe for display.
- Optional field-level details.
- Request or trace identifier when available.

## Security Rule

Error messages must not expose secrets, raw sensitive financial data, stack traces, or
hidden AI analysis content.

## Phase Rule

Concrete error codes must be added before implementation in the relevant phase and
tracked in that phase `progress.md`.
