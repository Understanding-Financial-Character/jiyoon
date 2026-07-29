# Data Protection

## Phase 0 Status

Data protection controls are documented but not implemented in Phase 0.

## Required Controls Before Runtime Use

- Define retention rules for analysis requests and results through ADR-003.
- Avoid storing unnecessary raw financial details.
- Protect sensitive data in transit and at rest.
- Redact sensitive values in logs and errors.
- Separate test fixtures from real user data.

## AI Data Protection

AI analysis must receive only fields allowed by
`docs/contracts/analysis-input-contract.md`. Hidden prompts, intermediate reasoning,
and provider-specific traces must not be exposed to frontend users.
