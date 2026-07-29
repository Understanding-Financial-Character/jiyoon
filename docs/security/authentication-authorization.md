# Authentication And Authorization

## Phase 0 Status

Authentication and authorization are not implemented in Phase 0.

## Required Decisions Before Implementation

- User identity model.
- Session or token mechanism.
- Role and permission model.
- Access rules for analysis requests and results.
- Audit metadata requirements.

## Mandatory Security Decisions

- ADR-001: User identity and session mechanism.
- ADR-002: Group and analysis-result authorization model.
- ADR-003: Sensitive-data retention and deletion.
- ADR-004: AI provider data-transfer boundary.
- ADR-005: Logging and trace identifier policy.

## Permission Areas To Separate

- Group owner.
- Group member.
- Invited user.
- Withdrawn user.
- Inactive user.
- Analysis execution permission.
- Analysis result read permission.
- Permission to view another member's transaction details.

## MVP Constraints

- Authorization must prevent users from accessing another user's analysis data.
- Authentication errors must follow `docs/contracts/error-contract.md`.
- Secrets and tokens must follow `docs/security/secrets-key-management.md`.
