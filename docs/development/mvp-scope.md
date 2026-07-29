# MVP Scope

## Canonical Scope

This document is the canonical MVP inclusion and exclusion list. Other documents
should link here and describe only layer-specific implications.

## Included In MVP

- User-provided profile, relationship, and financial scenario input.
- Analysis submission and result retrieval flow.
- Backend orchestration for validation, authorization, analysis coordination, and
  structured errors.
- AI-assisted provisional analysis based only on accepted input fields.
- Frontend states for input, loading, results, empty data, and errors.
- Documentation for contracts, security classification, phase tracking, and
  verification.

## Excluded From MVP

- Real bank account connection.
- Money transfer or payment execution.
- Credit score lookup, calculation, or analysis.
- Financial product recommendation, ranking, application, or eligibility decision.
- Binding financial advice or regulated decisioning.

## Change Rule

Scope changes require a documentation update in this file first, then updates to
affected architecture, contract, phase, security, and verification documents.
