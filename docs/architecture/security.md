# Security Architecture

## Security Baseline

The MVP must treat financial profile and scenario data as sensitive application data
even when it is manually entered by the user.

## Required Controls

- Classify data before storing, logging, or sending it to analysis.
- Avoid logging raw sensitive financial values unless explicitly approved for a test
  fixture.
- Keep secrets out of source control.
- Require authentication and authorization decisions to be documented before
  implementation.
- Record security test expectations under `docs/security/security-test-plan.md`.

## Related Documents

- `docs/security/data-classification.md`
- `docs/security/authentication-authorization.md`
- `docs/security/data-protection.md`
- `docs/security/secrets-key-management.md`
- `docs/security/security-test-plan.md`
