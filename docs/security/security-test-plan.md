# Security Test Plan

## Phase 0 Status

No runtime security tests exist yet. This plan defines expectations for later phases.

## Required Test Areas

- Authentication required for protected resources.
- Authorization prevents cross-user data access.
- Sensitive values are not exposed in logs or errors.
- Invalid API payloads return structured errors.
- Analysis output does not include disallowed regulated claims.
- Secrets are not committed to source control.

## MVP Exclusions

Security tests for bank account connection, transfers, credit scoring, and financial
product recommendation are excluded because those features are outside the MVP.
