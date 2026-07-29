# Phase Tracking

## Purpose

Phase documents connect planning, contracts, implementation, and verification. Each
phase folder keeps only:

- `plan.md`
- `progress.md`
- `verification.md`

Detailed troubleshooting belongs in `docs/troubleshooting/` and is linked from phase
documents when relevant.

## Phase Order

1. `phase-0-foundation`
2. `backend`
3. `ai`
4. `frontend`
5. `integration`

## Branch and PR Rules

- Start from the latest default branch before creating a phase branch.
- Use a dedicated branch for each phase.
- Keep each branch limited to the active phase scope.
- Link relevant branch, PR, and commit identifiers in `progress.md`.
- Update contracts before dependent implementation is merged.
- Update verification results before marking phase completion.

## Completion Rule

A phase is complete only when its `plan.md` completion criteria are met and its
`verification.md` records the commands and results used to verify the work.
