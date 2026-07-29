# AI Analysis Architecture

## Responsibilities

- Analyze only the fields allowed by the analysis input contract.
- Produce provisional analysis output that matches the output contract.
- Preserve uncertainty, limitations, and confidence indicators.
- Avoid regulated conclusions such as creditworthiness, eligibility, or product fit.

## Non-Responsibilities

- AI analysis does not access live bank account data.
- AI analysis does not perform credit score analysis.
- AI analysis does not recommend financial products.
- AI analysis does not make binding financial decisions.

## Output Constraint

Analysis output is not final or authoritative. It must include visible limitations and
must be treated as an explanatory MVP artifact until validated by later phases.

## Phase Tracking

AI implementation must be tracked under `docs/phases/ai/` when that phase starts.
Phase 0 only defines this boundary.
