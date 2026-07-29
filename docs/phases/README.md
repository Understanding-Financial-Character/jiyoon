# Phase Tracking

## Purpose

Phase documents connect planning, contracts, implementation, and verification. Each
phase folder keeps only:

- `plan.md`
- `progress.md`
- `verification.md`

Detailed troubleshooting belongs in `docs/troubleshooting/` and is linked from phase
documents when relevant.

## Phase Dependencies

- `phase-0-foundation` establishes the accepted contract baseline.
- Backend, AI, and Frontend phases may proceed as short-lived issue branches once
  their dependent contracts are ready.
- Integration verification starts with the first contract implementation and
  continues through MVP acceptance.

## Branch and PR Rules

- A phase is a tracking category, not a long-lived integration branch.
- Start from the latest default branch before creating a work branch.
- Use short-lived branches per issue or vertical slice.
- Recommended names include `feat/backend-analysis-submit`,
  `feat/ai-output-schema`, `feat/frontend-analysis-form`,
  `test/analysis-contract`, and `docs/phase-0-contract-governance`.
- Every PR links one or more related phases.
- Keep each branch limited to the linked phase or issue scope.
- Link relevant branch, PR, and commit identifiers in `progress.md`.
- Update contracts before dependent implementation is merged.
- Update verification results before marking phase completion.

## Completion Rule

A phase is complete only when its `plan.md` completion criteria are met and its
`verification.md` records the commands and results used to verify the work.
