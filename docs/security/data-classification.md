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
- Sensitive and Restricted values must never be written to application logs.
- Test fixtures must be fully synthetic and classified as Internal.
- Approval does not permit real or production-derived sensitive data in logs.
- Logs may contain identifiers only when they are opaque, access-controlled, and
  required for traceability.
- AI analysis input must use the minimum data required by the analysis contract.
- Analysis results remain provisional and must not be treated as regulated decisions.

## Field-Level Classification

| Field | Class | Store | Log | Display | Send to AI | Retention | Notes |
|---|---|---:|---:|---:|---:|---|---|
| email | Sensitive | Yes | No | Owner only | No | Account lifetime | Mask in admin UI |
| nickname | Sensitive | Yes | ID only | Group scope | Only if required | Account lifetime | Respect visibility |
| relationship_type | Sensitive | Yes | No | Group members | Conditional | Until group deletion | Relationship information |
| mbti_type | Sensitive | Yes | No | By visibility rule | Yes | Until deletion | Behavioral profile |
| mbti_visibility | Sensitive | Yes | No | Owner only | Conditional | Until deletion | Controls MBTI display |
| amount | Sensitive | Yes | No | Authorized members | Aggregated preferred | Defined period | Financial behavior |
| merchant_name | Sensitive | Yes | No | Authorized members | Minimize or categorize | Defined period | Location inference possible |
| transaction_at | Sensitive | Yes | No | Authorized members | Conditional | Defined period | Can reveal behavior timing |
| group_id | Sensitive | Yes | Opaque ID only | Authorized members | No | Group lifetime | Access controlled |
| member_id | Sensitive | Yes | Opaque ID only | Authorized members | No | Membership lifetime | Access controlled |
| user_id | Sensitive | Yes | Opaque ID only | Owner or authorized admin | No | Account lifetime | Access controlled |
| category_confidence | Sensitive | Yes | No | Authorized members | Conditional | Defined period | Analysis metadata |
| analysis input | Sensitive | Yes | No | Owner or authorized members | Yes | Defined period | Minimum required fields only |
| analysis result | Sensitive | Yes | No | Owner or authorized members | No | Defined period | Provisional MVP result |
| API key | Restricted | Secret manager | No | No | Provider only | Until rotation | Never persist in DB |
