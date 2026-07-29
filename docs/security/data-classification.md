# Data Classification

## Purpose

Classify MVP data before storage, logging, display, or AI analysis.

## Classification Levels

### Public

Information that can be safely published without user or business harm.

Examples:

- Public documentation.
- Generic product descriptions.

### Internal

Project information that should stay within the team but does not contain user
financial data.

Examples:

- Architecture decisions.
- Non-secret configuration names.
- Test plans without sensitive values.

### Sensitive

User-provided financial profile, scenario, and preference data.

Examples:

- Income ranges.
- Spending behavior descriptions.
- Debt or savings scenario details.
- Analysis request and response content.

### Restricted

Secrets, credentials, tokens, payment credentials, and regulated financial data.

Examples:

- API keys and signing secrets.
- Bank login credentials or account tokens.
- Payment credentials.
- Credit bureau data.

## MVP Handling Rules

- Sensitive data may be processed only for the documented MVP purpose.
- Restricted data must not be collected in the MVP.
- Logs must avoid raw sensitive values.
- AI analysis input must use the minimum data required by the analysis contract.
- Analysis results remain provisional and must not be treated as regulated decisions.
