# Secrets And Key Management

## Phase 0 Status

Secrets and key management are not implemented in Phase 0.

## Rules

- Do not commit secrets, tokens, credentials, or private keys.
- Store runtime secrets through an approved environment or secret manager.
- Document required secret names without including secret values.
- Rotate any secret suspected of exposure.
- Keep AI provider credentials separate from client-side code.

## Verification Expectations

Later phases must include checks that secrets are not committed and that required
runtime secret names are documented.
