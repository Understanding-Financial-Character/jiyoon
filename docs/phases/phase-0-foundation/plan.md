# Phase 0 Foundation Plan

## Phase Goal

Establish development tracking documents that connect the existing planning intent to
implementation phases, contracts, security classification, and verification criteria.

## Implementation Scope

- Preserve existing documentation locations and map them to phase tracking.
- Reconfirm MVP included and excluded scope.
- Define frontend, backend, and AI responsibility boundaries.
- Add API and analysis contract management documents.
- Add phase status and completion criteria structure.
- Add security data classification baseline.
- Record that analysis results are provisional and unconfirmed.
- Define branch, PR, and documentation update rules.

## Excluded Scope

- Real bank account connection.
- Money transfer or payment execution.
- Credit score analysis.
- Financial product recommendation.
- Runtime code implementation.
- Tests for behavior that does not exist yet.
- Changes to architecture or contracts beyond Phase 0 documentation setup.

## Modules Expected To Change

- `docs/architecture/`
- `docs/contracts/`
- `docs/development/`
- `docs/evidence/`
- `docs/phases/`
- `docs/security/`
- `docs/decisions/`
- `docs/troubleshooting/` only if a qualifying issue occurs.
- `README.md` only for minimal links to the new documentation.

## Preconditions

- Working tree is checked before starting.
- Default branch is updated before creating the phase branch.
- Phase work is performed on a dedicated branch.
- Existing user changes are preserved.

## Existing Document Mapping

| Existing document | Canonical location | Related phase | Action |
|---|---|---|---|
| MVP scope | `docs/development/mvp-scope.md` | All phases | Preserve as canonical scope source |
| Feature specification | `docs/development/feature-spec.md` | Backend, Frontend | Preserve and link from phase work |
| Scenarios | `docs/development/scenarios.md` | AI, Frontend | Preserve and link from phase work |
| Architecture overview | `docs/architecture/overview.md` | All phases | Extend without replacing |
| Development evidence | `docs/evidence/` | All phases | Preserve and link from verification files |

## Completion Criteria

- Phase 0 documents exist and follow the requested minimum structure.
- Existing development and evidence documentation locations are present and mapped.
- MVP included and excluded scope is documented.
- Frontend, backend, and AI boundaries are documented.
- Contract management rules are documented.
- Security data classification baseline is documented.
- Provisional analysis constraint is documented.
- Branch, PR, and documentation update rules are documented.
- Verification commands are executed and recorded.
- Changes are self-reviewed, committed, and pushed to the remote phase branch.
