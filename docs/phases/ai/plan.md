# AI Phase Plan

## Phase Goal

Implement AI analysis behavior after input and output contracts are accepted.

## Implementation Scope

- Analysis input transformation.
- Model and prompt orchestration.
- Output schema validation.
- Prohibited conclusion checks.
- Analysis limitations and confidence handling.

## Excluded Scope

- Credit score analysis.
- Financial product recommendation.
- Binding financial advice or regulated decisioning.

## Modules Expected To Change

- AI analysis orchestration.
- Prompt and rule version tracking.
- Analysis output validation.
- AI fixtures and evaluation checks.

## Preconditions

- Analysis input and output contracts are reviewed.
- AI implementation branch is created from the latest default branch.

## Completion Criteria

- Accepted input fields are transformed into the analysis input schema.
- Model output is validated against the output schema.
- Model, prompt, and analysis-rule versions are recorded.
- Prohibited financial conclusions are tested.
- Uncertainty and limitation fields are always returned.
- Evaluation criteria and minimum acceptance thresholds are documented.
- Failure and timeout behavior follows the error contract.
