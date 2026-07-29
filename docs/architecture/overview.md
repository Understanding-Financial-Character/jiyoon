# Architecture Overview

## Purpose

This project tracks the MVP architecture for a financial character analysis service.
Phase 0 does not implement runtime behavior. It connects planning, scenarios, feature
scope, contracts, and verification into a development tracking structure.

## MVP Scope

Included in the current MVP:

- User-provided financial profile and scenario input.
- Backend orchestration for validating requests and coordinating analysis.
- AI-assisted analysis that returns provisional, non-final results.
- Frontend screens for input, analysis status, result review, and error handling.
- Documentation for contracts, security boundaries, and phase completion criteria.

Excluded from the current MVP:

- Real bank account connection.
- Money transfer or payment execution.
- Credit score analysis.
- Personalized financial product recommendation.
- Production-grade financial advice or regulated decisioning.

## Responsibility Boundaries

- Frontend owns user interaction, client-side validation hints, result presentation,
  and visible error states.
- Backend owns API validation, request orchestration, persistence boundaries, audit
  metadata, and integration with AI analysis.
- AI analysis owns interpretation of approved input fields and generation of
  provisional analysis output within the documented output contract.

## Contract Sources

API, analysis input, analysis output, and error contracts are documented under
`docs/contracts/`. Contract changes must be recorded in the relevant phase
`progress.md` file before implementation depends on them.

## Data Ownership

- User-entered profile and scenario data is owned by the application backend.
- Client display state is owned by the frontend.
- Analysis prompts, intermediate reasoning artifacts, and model output handling are
  owned by the AI analysis layer and backend orchestration.
- Security classification rules are owned by `docs/security/data-classification.md`.

## Analysis Constraint

All analysis results are provisional in the MVP. They must not be represented as
confirmed financial advice, credit decisions, product recommendations, or guaranteed
predictions.
