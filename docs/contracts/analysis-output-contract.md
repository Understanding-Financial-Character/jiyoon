# Analysis Output Contract

## Contract Metadata

- Status: Draft
- Version: 0.1.0
- Owner: AI
- Reviewers: Backend, Frontend, Security
- Effective From: Not applicable
- Replaces: None
- Breaking Change: No

## Source Of Truth

The machine-readable output schema is
`docs/contracts/schemas/analysis-result.schema.json`.

## Required Output Characteristics

- Results are provisional and non-final.
- Results include a visible limitation or uncertainty statement.
- Results avoid regulated decisions and product recommendations.
- Results can be rendered by the frontend without exposing hidden analysis artifacts.
- `limitations` must be non-empty.
- `disclaimer_code` must be `PROVISIONAL_MVP_ANALYSIS`.
- Confidence is omitted or marked uncalibrated unless an evaluation method exists.

## Allowed Output Categories

- Summary of the submitted scenario.
- Financial character or behavior pattern interpretation.
- General educational observations.
- Confidence or uncertainty labels.
- Follow-up questions for user clarification.

## Disallowed Output Categories

- Credit score analysis.
- Loan, card, insurance, or investment product recommendation.
- Eligibility, approval, or risk decisioning.
- Instructions to execute transfers or payments.

## Open Questions

- Evaluation criteria for result quality will be defined in the AI phase.
