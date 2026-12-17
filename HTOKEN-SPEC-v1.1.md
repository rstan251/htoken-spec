# HTOKEN Standard Specification v1.1

**Human-Token Labor Accounting for AI-Augmented Organizations**

---

**Specification Version:** 1.1.0
**Status:** Draft
**Date:** 2026-12-17
**Supersedes:** 1.0.0 (2026-03-14)
**Author:** Roberto Stanley, Iron Noodle Technologies LLC
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Attribution required

---

> **"If AI has token counts, cost-per-task, and deterministic logs — humans should too."**

---

## Table of Contents

1. [Abstract](#1-abstract)
2. [Problem Statement](#2-problem-statement)
3. [Core Principle: Economic Symmetry](#3-core-principle-economic-symmetry)
4. [Definitions](#4-definitions)
5. [HTOKEN Measurement Dimensions](#5-htoken-measurement-dimensions)
6. [The Unified Ledger](#6-the-unified-ledger)
7. [Routing Protocol](#7-routing-protocol)
8. [Verification Protocol](#8-verification-protocol)
9. [Comparative Cost Analysis](#9-comparative-cost-analysis)
10. [Compliance & Ethical Constraints](#10-compliance--ethical-constraints)
11. [Ledger Schema](#11-ledger-schema)
12. [API Contract](#12-api-contract)
13. [Implementation Requirements](#13-implementation-requirements)
14. [Conformance Levels](#14-conformance-levels)
15. [Security Considerations](#15-security-considerations)
16. [Use Cases](#16-use-cases)
17. [Glossary](#17-glossary)
18. [License](#18-license)
19. [Acknowledgments](#19-acknowledgments)
20. [Role-Based Pay Lookup](#20-role-based-pay-lookup)
21. [Document History](#21-document-history)

---

## 1. Abstract

HTOKEN (Human-Token) is an open communication standard that provides a shared vocabulary for measuring, logging, verifying, and comparing human labor alongside AI compute within hybrid human-AI workflows.

HTOKEN was originally developed for the legal industry, where the cost asymmetry between AI and human labor is extreme and the compliance requirements are absolute — distinguishing AI-generated work from attorney-verified work is not optional, it is a legal requirement. The standard was designed to be industry-agnostic from inception, providing the same structured vocabulary for any domain where AI augments expensive human labor.

In modern AI-augmented organizations, AI systems already produce granular cost data: compute time, token counts, per-task spend, and deterministic execution logs. Human labor, historically, produces none of these. HTOKEN closes this gap by treating human labor as a measurable, auditable execution unit — priced, timed, task-linked, and verified — placed on the same ledger as AI output.

HTOKEN serves as a **communication standard** between three audiences:
- **AI systems** — structured output format for reporting work performed (model, tokens, cost, compute time)
- **Human leadership** — unified dashboard language for cost visibility, savings analysis, and verification status
- **Regulatory and compliance bodies** — audit trail proving who performed what work and whether licensed professionals completed required steps

This creates **economic symmetry**: a single source of truth where every unit of work — whether performed by a human or an AI — is tracked with equal rigor.

---

## 2. Problem Statement

Organizations deploying AI alongside human workers face a measurement crisis:

| Dimension | AI Systems | Human Workers |
|-----------|-----------|---------------|
| Cost per task | Precise (tokens x rate) | Unknown or estimated |
| Execution time | Millisecond-accurate | Self-reported or absent |
| Audit trail | Deterministic logs | Fragmented or nonexistent |
| Verification | Output is proof | Assumed until challenged |
| Comparison | Easy (model A vs. model B) | Impossible (no baseline) |

This asymmetry creates three critical failures:

1. **Invisible labor costs** — Organizations cannot determine the true cost of human involvement in AI-assisted workflows
2. **Unverifiable execution** — Human work is assumed complete without proof, creating accountability gaps
3. **Irrational automation decisions** — Without comparable metrics, organizations either over-automate (removing humans where they add value) or under-automate (keeping humans where AI is sufficient)

HTOKEN solves all three by establishing a unified accounting standard.

---

## 3. Core Principle: Economic Symmetry

HTOKEN is built on one principle:

> **Every unit of work — human or AI — MUST be measured with equal precision, logged on the same ledger, and subject to the same verification standards.**

This means:
- Human labor gets timestamps, cost rates, and task linkage — just like AI compute
- AI output and human output appear side-by-side in the same ledger
- Neither is privileged; both are auditable
- Comparison between the two is always possible

Economic symmetry does NOT mean humans and AI are interchangeable. It means their contributions are **equally visible**.

---

## 4. Definitions

### 4.1 HTOKEN (Human-Token)

A discrete unit of human labor contribution to an operational workflow. An HTOKEN is defined by four dimensions: time, cost, task linkage, and verification status.

### 4.2 AI Token

A discrete unit of AI compute contribution, measured in model-specific tokens (input + output), with associated compute time and cost.

### 4.3 Unified Ledger

A single data store where both HTOKEN entries and AI token entries are recorded, enabling side-by-side comparison.

### 4.4 Blended Cost

The total cost of a task that involved both human and AI labor:
```
blended_cost = ai_cost_usd + htoken_cost_usd
```

### 4.5 Human-Only Cost

The estimated cost if the same task were performed entirely by a human, without AI assistance. This is the baseline for calculating savings.

### 4.6 Verification

The process of confirming that human work was actually performed. Unlike AI execution (which is deterministic and self-proving), human execution requires external proof.

### 4.7 Routing Decision

The determination of whether a task should be executed by AI alone, by a human alone, or by a blend of both. HTOKEN defines a standard routing protocol (Section 7).

---

## 5. HTOKEN Measurement Dimensions

Every human labor contribution MUST be measured across four dimensions:

### 5.1 Time
- **Start timestamp** — When the human began work (ISO 8601)
- **End timestamp** — When the human completed work (ISO 8601)
- **Duration** — Total hours (decimal), e.g., `1.5` for 90 minutes
- **Precision:** Minimum 15-minute increments; RECOMMENDED 6-minute increments (0.1 hr) for professional services

### 5.2 Cost
- **Hourly rate** — The human's rate in the organization's base currency (USD recommended)
- **Total cost** — `duration_hours x hourly_rate`
- **Rate source** — Where the rate comes from: `contract`, `market`, `internal`, `custom`, `published_reference`
- Rates MUST be stored in a canonical rate table, not hard-coded per entry
- When the rate is resolved from a job-role average rather than a named worker's contract, implementations MUST follow the role-based pay lookup in Section 20

### 5.3 Task Linkage
- Every HTOKEN entry MUST be linked to a specific task, case, ticket, or workflow
- Cross-reference IDs SHOULD map to the organization's task management system
- Orphan entries (no task linkage) are permitted but SHOULD be flagged

### 5.4 Verification
- Human work is **not confirmed until verified**
- Default status: `PENDING`
- Verification requires: proof type, verifier identity, verification timestamp
- See Section 8 for the full verification protocol

---

## 6. The Unified Ledger

The core data structure of HTOKEN is the **Unified Ledger** — a single table (or equivalent data store) where every unit of work is recorded.

### 6.1 Ledger Entry Types

| Type | Description | Verification |
|------|-------------|-------------|
| `AI_ONLY` | Task performed entirely by AI | Auto-confirmed on completion |
| `HUMAN_ONLY` | Task performed entirely by a human | Requires verification |
| `BLENDED` | Task performed by AI + human collaboration | Human portion requires verification |
| `COMPARISON` | Entry that records all three cost scenarios for analysis | N/A (analysis record) |

### 6.2 Ledger Invariants

1. **No hidden labor** — If a human touched a task, their time and cost MUST appear in the ledger
2. **No collapsed costs** — AI cost and human cost MUST be separate fields, never summed into a single opaque number
3. **No assumed execution** — Human entries default to `PENDING` until verified
4. **No inflated baselines** — `human_only_cost` estimates MUST be honest and defensible
5. **No minimum threshold** — A $0.01 entry is valid. All work counts.

---

## 7. Routing Protocol

HTOKEN defines a standard decision tree for determining whether a task requires human involvement.

### 7.1 AI-First Routing

```
1. CAN AI PERFORM THIS TASK FULLY?
   |
   +-- YES --> AI executes
   |           Log: ai_cost, human_only_cost (as baseline)
   |           Status: CONFIRMED (AI is self-verifying)
   |
   +-- NO or PARTIALLY --> WHY does it require a human?
       |
       +-- Licensed judgment
       |   (legal advice, medical decision, financial advice, regulatory sign-off)
       |   --> HTOKEN-REQUIRED --> Assign minimum qualified human
       |   --> Status: PENDING until verified
       |
       +-- Physical action
       |   (mail, court appearance, notarization, in-person delivery)
       |   --> HTOKEN-REQUIRED --> Assign operations/admin
       |   --> Status: PENDING until proof of completion
       |
       +-- Relationship action
       |   (client call, negotiation, sales close, conflict resolution)
       |   --> HTOKEN-REQUIRED --> Assign relationship owner
       |   --> Status: PENDING until CRM/call log confirmation
       |
       +-- Creative judgment
       |   (brand approval, design review, editorial decision)
       |   --> HTOKEN-REQUIRED --> Assign creative lead
       |   --> Status: PENDING until written approval
       |
       +-- Compliance/regulatory
       |   (audit sign-off, regulatory filing, ethics review)
       |   --> HTOKEN-REQUIRED --> Assign compliance officer
       |   --> Status: PENDING until filing confirmation
       |
       +-- AI does prep, human does final step
           --> BLENDED --> Log BOTH ai_cost AND htoken_cost
           --> Status: PENDING until human step verified
```

### 7.2 Minimum Qualified Human

When routing to a human, assign the **minimum qualified** person for the task. This means:
- Don't assign a $300/hr attorney to file a document a $50/hr clerk can file
- Don't assign a senior developer to a task a junior can handle
- The rate table determines cost; the qualification determines assignment

### 7.3 Routing Justification

Every routing decision SHOULD include a `routing_reason` field:
- `licensed_judgment` — Requires professional license
- `physical_action` — Requires physical presence
- `relationship` — Requires human relationship skills
- `creative` — Requires subjective judgment
- `compliance` — Requires regulatory authority
- `blended` — AI assists, human completes

---

## 8. Verification Protocol

### 8.1 Verification States

```
PENDING --> CONFIRMED
    |
    +--> STALE (after configurable threshold, default 7 days)
    |
    +--> DISPUTED (verification challenged)
    |
    +--> WITHDRAWN (task was not actually completed)
```

### 8.2 Verification Requirements by Work Type

| Work Type | Required Proof | Acceptable Evidence |
|-----------|---------------|-------------------|
| Court filing | Filing receipt | Case number, timestamp, docket entry |
| Document execution | Signed copy | Notary stamp, witness signature, e-signature log |
| Client communication | Activity log | Call recording, CRM note with duration, email thread |
| Payment collection | Transaction receipt | Payment confirmation, processor receipt |
| Physical delivery | Tracking proof | Tracking number, delivery confirmation, photo |
| Campaign launch | Platform confirmation | Screenshot, campaign ID, platform dashboard |
| Design approval | Written approval | Email, chat message, signed-off mockup |
| Code deployment | System confirmation | Deployment log, URL verification, CI/CD output |
| Data entry | System confirmation | Screenshot, API response, database diff |

### 8.3 Verification Escalation

Implementations SHOULD support configurable escalation timelines:

| Threshold | Action |
|-----------|--------|
| 24 hours without verification | Send reminder to assigned human |
| 72 hours without verification | Escalate to supervisor |
| 7 days without verification | Mark as `STALE`, flag on dashboard |
| 30 days without verification | Require manual resolution |

### 8.4 AI Work Verification

AI-only tasks are **self-verifying**: if the AI completed the task and produced output, the entry is `CONFIRMED` automatically. This is because AI execution is deterministic and logged.

Exception: If an AI task produces output that requires human review before being acted upon (e.g., a drafted legal document), the task is `BLENDED`, and the human review step requires verification.

---

## 9. Comparative Cost Analysis

### 9.1 The Three Costs

Every ledger entry SHOULD include three cost dimensions:

| Cost | Definition | Source |
|------|-----------|--------|
| `ai_cost` | Actual AI compute cost (tokens x rate + any API fees) | AI provider billing |
| `human_only_cost` | Estimated cost if a human performed the entire task without AI | Rate table x estimated hours |
| `blended_cost` | Actual total cost (AI cost + any human involvement) | `ai_cost + htoken_cost` |

### 9.2 Savings Calculation

```
savings = human_only_cost - blended_cost
savings_pct = (savings / human_only_cost) x 100
```

### 9.3 Estimation Guidelines for human_only_cost

The `human_only_cost` field is an estimate. It MUST be:
- **Honest** — Do not inflate to make AI look better. Real numbers are sufficient.
- **Defensible** — Based on published rates, industry benchmarks, or documented internal rates
- **Conservative** — When uncertain, use the lower estimate
- **Documented** — Include the basis for the estimate (role, hours, rate source)
- **Role-priced when using averages** — If `human_only_cost` uses a job-role average rather than a named worker's contract rate, resolve the rate through Section 20 and record `htoken_role_id`, `htoken_rate_source`, `htoken_rate_as_of`, and `htoken_rate_source_ref`

### 9.4 Aggregate Reporting

Implementations SHOULD support aggregate analysis:
- Total savings by time period (daily, weekly, monthly, quarterly)
- Savings by workflow category
- Savings by department
- Verification rate (confirmed vs. pending)
- Average task cost (AI vs. human vs. blended)

---

## 10. Compliance & Ethical Constraints

### 10.1 Prohibitions (NON-NEGOTIABLE)

1. **Never hide human labor cost** — If a human contributed, their time and rate MUST be logged
2. **Never assume human execution without proof** — `PENDING` until `CONFIRMED`
3. **Never substitute AI judgment for licensed human judgment** — Legal advice, medical decisions, financial advice, and regulatory sign-offs REQUIRE human execution
4. **Never collapse AI and human costs** — Always maintain separate tracks on the ledger
5. **Never represent AI as providing professional advice** — Unauthorized Practice of Law (UPL), unlicensed medical advice, and similar violations are non-negotiable
6. **Never inflate human_only_cost** — Honest baselines only
7. **Never skip logging due to small magnitude** — All work counts. A $0.01 entry proves the system works.

### 10.2 Regulatory Considerations

HTOKEN implementations in regulated industries MUST:
- Maintain audit trails for the minimum period required by applicable regulations
- Support data export in standard formats (CSV, JSON) for regulatory review
- Clearly distinguish between AI-generated and human-generated work products
- Comply with labor law requirements regarding employee time tracking
- Not be used to set unreasonable productivity expectations based on AI baselines

### 10.3 Privacy

- HTOKEN rate tables MAY be anonymized in external reports (e.g., "Senior Attorney — $300/hr" instead of naming the individual)
- Individual performance comparisons against AI baselines SHOULD NOT be used for punitive purposes
- Implementations MUST comply with applicable data protection regulations (GDPR, CCPA, etc.)

---

## 11. Ledger Schema

### 11.1 Required Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | STRING | YES | Unique entry identifier (UUID recommended) |
| `created_at` | TIMESTAMP | YES | Entry creation time (ISO 8601) |
| `date` | DATE | YES | Work date (YYYY-MM-DD) |
| `entry_type` | ENUM | YES | `AI_ONLY`, `HUMAN_ONLY`, `BLENDED`, `COMPARISON` |
| `task_description` | STRING | YES | What was done (specific, auditable) |
| `task_reference` | STRING | NO | External task/ticket/case ID |
| `workflow` | STRING | NO | Category (see 11.3) |

### 11.2 AI Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `ai_model` | STRING | NO | Model identifier (e.g., `claude-opus-4-6`, `gpt-4o`) |
| `ai_provider` | STRING | NO | Provider name (e.g., `anthropic`, `openai`) |
| `ai_compute_ms` | INTEGER | NO | Execution time in milliseconds |
| `ai_token_count` | INTEGER | NO | Total tokens (input + output) |
| `ai_input_tokens` | INTEGER | NO | Input tokens |
| `ai_output_tokens` | INTEGER | NO | Output tokens |
| `ai_cost_usd` | DECIMAL | NO | Actual AI cost in USD |

### 11.3 Human Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `htoken_worker_id` | STRING | NO | Internal identifier for the human worker |
| `htoken_name` | STRING | NO | Human worker name (can be anonymized) |
| `htoken_role` | STRING | NO | Role/title of the human worker (display name) |
| `htoken_role_id` | STRING | NO | Role registry identifier (Section 20). SHOULD be set when cost is resolved from a role average |
| `htoken_hours` | DECIMAL | NO | Hours worked (minimum precision: 0.1). This is the HTOKEN time dimension (Section 5.1) |
| `htoken_hourly_rate` | DECIMAL | NO | Hourly rate in the entry currency (USD recommended) |
| `htoken_cost_usd` | DECIMAL | NO | `htoken_hours x htoken_hourly_rate` |
| `htoken_rate_source` | ENUM | NO | `contract`, `market`, `internal`, `custom`, `published_reference` |
| `htoken_rate_as_of` | STRING | NO | Effective date of the rate used (YYYY-MM or YYYY-MM-DD) |
| `htoken_rate_source_ref` | STRING | NO | Citation or URI for the rate (contract ID, BLS table URL, internal rate-table version) |
| `routing_reason` | STRING | NO | Why human involvement was required (see 7.3) |

### 11.4 Verification Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `verification_status` | ENUM | YES | `PENDING`, `CONFIRMED`, `STALE`, `DISPUTED`, `WITHDRAWN` |
| `verified_at` | TIMESTAMP | NO | When verification occurred |
| `verified_by` | STRING | NO | Who verified |
| `verification_proof` | STRING | NO | Description of evidence |

### 11.5 Comparison Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `ai_only_cost_usd` | DECIMAL | NO | Cost if AI performed the entire task |
| `human_only_cost_usd` | DECIMAL | NO | Cost if a human performed the entire task |
| `blended_cost_usd` | DECIMAL | COMPUTED | `ai_cost_usd + htoken_cost_usd` |
| `savings_usd` | DECIMAL | COMPUTED | `human_only_cost_usd - blended_cost_usd` |
| `savings_pct` | DECIMAL | COMPUTED | `(savings_usd / human_only_cost_usd) x 100` |

### 11.6 Workflow Categories

Implementations SHOULD support at least the following categories:

`engineering`, `legal`, `sales`, `marketing`, `finance`, `operations`, `research`, `communications`, `infrastructure`, `compliance`, `hr`, `support`, `general`

Custom categories are permitted.

---

## 12. API Contract

Conforming implementations MUST expose the following API endpoints (REST, GraphQL, or equivalent):

### 12.1 Ledger Operations

| Operation | Method | Path | Description |
|-----------|--------|------|-------------|
| Create entry | POST | `/htoken/ledger` | Create a new ledger entry |
| List entries | GET | `/htoken/ledger` | Query entries with filters |
| Get entry | GET | `/htoken/ledger/{id}` | Retrieve a single entry |
| Update entry | PUT | `/htoken/ledger/{id}` | Update entry fields |
| Delete entry | DELETE | `/htoken/ledger/{id}` | Remove an entry |
| Verify entry | PUT | `/htoken/ledger/{id}/verify` | Move entry to CONFIRMED |

### 12.2 Query Parameters (List)

| Parameter | Type | Description |
|-----------|------|-------------|
| `days` | INTEGER | Return entries from the last N days |
| `workflow` | STRING | Filter by workflow category |
| `status` | STRING | Filter by verification status |
| `entry_type` | STRING | Filter by entry type |
| `worker_id` | STRING | Filter by human worker |
| `limit` | INTEGER | Maximum results (default: 50) |
| `offset` | INTEGER | Pagination offset |

### 12.3 Analytics Endpoints

| Operation | Method | Path | Description |
|-----------|--------|------|-------------|
| Summary | GET | `/htoken/summary` | Aggregate totals, savings, counts |
| Comparison | GET | `/htoken/comparison` | Side-by-side cost analysis by workflow |
| Trends | GET | `/htoken/trends` | Time-series data for dashboards |
| Role pay registry | GET | `/htoken/roles` | List role-based pay lookup entries (Section 20) |
| Role pay entry | GET | `/htoken/roles/{role_id}` | Retrieve one role, including overrides in effect |

### 12.4 Worker Endpoints (Optional)

| Operation | Method | Path | Description |
|-----------|--------|------|-------------|
| Worker profile | GET | `/htoken/worker/profile` | Worker's own profile and rates |
| Worker tasks | GET | `/htoken/worker/tasks` | Tasks assigned to the authenticated worker |
| Update task | PUT | `/htoken/worker/tasks/{id}` | Worker self-reports on task progress |

### 12.5 Authentication

All write operations MUST require authentication. Implementations SHOULD support:
- API key authentication (minimum)
- OAuth 2.0 (recommended for multi-tenant)
- Worker tokens for limited self-service (see 12.4)

---

## 13. Implementation Requirements

### 13.1 Data Storage

- Ledger entries MUST be stored in a durable data store (relational database recommended)
- Computed fields (`blended_cost_usd`, `savings_usd`, `savings_pct`) MUST be recalculated whenever their source fields change
- All timestamps MUST be stored in UTC with timezone offset

### 13.2 Rate Table

- Implementations MUST maintain a canonical rate table for human workers
- Rates MUST be queried at runtime, not hard-coded per entry
- Rate changes MUST NOT retroactively modify existing ledger entries
- Rate history SHOULD be preserved for audit purposes
- The rate table SHOULD be keyed by `role_id` (and optionally by worker) as defined in Section 20
- Published reference averages (for example BLS OEWS) MAY seed the table; org-specific and regional overrides MUST take precedence when present (Section 20.4)

### 13.3 Real-Time Updates

- Implementations SHOULD support real-time event broadcasting (SSE, WebSocket, or equivalent)
- Events: `ledger_created`, `ledger_updated`, `ledger_deleted`, `ledger_verified`

### 13.4 Export

- Implementations MUST support CSV and JSON export of ledger data
- Export MUST include all fields, including computed fields
- Export SHOULD support date range filtering

---

## 14. Conformance Levels

### Level 1: HTOKEN Basic

Minimum viable implementation:
- Unified ledger with all required fields (Section 11.1, 11.4)
- Create, read, update, delete operations
- Verification status tracking
- CSV/JSON export

### Level 2: HTOKEN Standard

Full standard compliance:
- All Level 1 requirements
- AI fields (Section 11.2) and human fields (Section 11.3)
- Comparison fields (Section 11.5)
- Routing protocol implementation (Section 7)
- Analytics endpoints (Section 12.3)
- Role-based pay lookup or equivalent canonical rate table keyed by role (Section 20)
- Real-time event broadcasting

### Level 3: HTOKEN Complete

Enterprise-grade implementation:
- All Level 2 requirements
- Worker self-service portal (Section 12.4)
- Verification escalation automation (Section 8.3)
- Multi-tenant support with organization isolation
- Audit trail with immutable append-only log
- Rate history preservation
- Role-pay overrides with `source_ref` and `as_of` provenance (Section 20.4)
- Regulatory export templates

---

## 15. Security Considerations

### 15.1 Data Classification

| Data Type | Sensitivity | Handling |
|-----------|------------|---------|
| Worker rates | CONFIDENTIAL | Encrypt at rest, restrict to admin/finance |
| Worker identities | PII | Comply with GDPR/CCPA, support anonymization |
| Task descriptions | INTERNAL | May contain case/client details — access control required |
| Cost aggregates | INTERNAL | Safe for management reporting |
| Savings metrics | PUBLIC-SAFE | Safe for proposals/marketing (anonymized) |

### 15.2 Access Control

- Admin: Full CRUD on all entries, rate management, export
- Manager: Read all entries in their department, verify their team's work
- Worker: Read/update own tasks only (via worker token)
- API consumer: Configurable per integration

### 15.3 Audit Trail

- All ledger modifications MUST be logged (who, when, what changed)
- Deletion SHOULD be soft-delete (mark inactive) rather than hard-delete
- Verification events MUST be immutable once confirmed

---

## 16. Use Cases

### 16.1 Legal Services

A law firm uses HTOKEN to track AI-assisted document drafting alongside attorney review time. The ledger proves:
- AI drafted the document (ai_cost: $2.50)
- An attorney reviewed and approved (htoken_cost: $150 at $300/hr x 0.5 hr)
- Without AI, the attorney would have drafted from scratch (human_only_cost: $600 at $300/hr x 2 hr)
- Savings: $447.50 (74.6%)
- Compliance: The attorney (licensed professional) reviewed all work — UPL protection

### 16.2 Financial Services

An advisory firm uses HTOKEN to track AI research alongside analyst verification:
- AI researched and summarized 50 SEC filings (ai_cost: $8.00)
- Analyst verified key findings and wrote conclusions (htoken_cost: $200)
- Without AI, two analysts would spend 3 days (human_only_cost: $4,800)
- Savings: $4,592 (95.7%)

### 16.3 Software Development

An engineering team uses HTOKEN to measure AI-assisted coding:
- AI wrote initial implementation (ai_cost: $5.00)
- Developer reviewed, tested, and deployed (htoken_cost: $75 at $150/hr x 0.5 hr)
- Without AI, developer would have built from scratch (human_only_cost: $600 at $150/hr x 4 hr)
- Savings: $520 (86.7%)

### 16.4 Healthcare Administration

A hospital uses HTOKEN to track AI-assisted medical coding:
- AI suggested ICD-10 codes from clinical notes (ai_cost: $0.50)
- Certified coder verified codes (htoken_cost: $25 at $50/hr x 0.5 hr)
- Without AI, coder would manually review notes and assign codes (human_only_cost: $100 at $50/hr x 2 hr)
- Savings: $74.50 (74.5%)
- Compliance: Certified coder (required by regulation) verified all codes

---

## 17. Glossary

| Term | Definition |
|------|-----------|
| **AI Token** | A unit of AI model input/output, as defined by the model provider |
| **Blended Cost** | Total cost combining AI compute and human labor for a task |
| **Economic Symmetry** | The principle that human and AI contributions are measured with equal precision |
| **HTOKEN** | Human-Token — a discrete, measurable unit of human labor contribution. Its time dimension is hours (`htoken_hours`, Section 5.1); it is not a separate token-count unit like an AI token |
| **Human-Only Cost** | The estimated cost if a task were performed entirely by humans |
| **Role-Based Pay Lookup** | Resolution of an hourly rate from a role registry (`role_id` → average pay), with optional regional or organization overrides (Section 20) |
| **Minimum Qualified Human** | The least-senior (lowest-cost) person qualified to perform a task |
| **Routing Decision** | The determination of whether AI, human, or both should execute a task |
| **Savings** | The difference between human-only cost and blended cost |
| **Unified Ledger** | A single data store recording both AI and human work entries |
| **Verification** | The process of confirming human work was actually completed |
| **UPL** | Unauthorized Practice of Law — performing legal work without a license |

---

## 18. License

This specification is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

You are free to:
- **Share** — copy and redistribute the material in any medium or format
- **Adapt** — remix, transform, and build upon the material for any purpose, including commercially

Under the following terms:
- **Attribution** — You must give appropriate credit to **Iron Noodle Technologies LLC** as the original author, provide a link to this specification, and indicate if changes were made.

Reference implementations of this specification are licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).

---

## 19. Acknowledgments

HTOKEN was created by **Roberto Stanley** at **Iron Noodle Technologies LLC** in 2026.

### Origin

HTOKEN was born from the operational need to account for human labor with the same precision that AI systems account for compute. It was first deployed in production at a bankruptcy law firm, where the distinction between AI-generated work and attorney-verified work is not a nice-to-have — it's a legal requirement (Unauthorized Practice of Law, 18 U.S.C. § 1346 and state equivalents).

In that environment, the cost asymmetry is stark: Big Law partners bill at $2,000+/hour while AI can produce comparable research and drafting for $2-10 per task. Small firms that deploy AI effectively can compete — but only if they can **prove** that licensed professionals performed the regulated work, and **measure** the actual savings with auditable precision.

HTOKEN provided that proof and that measurement. The firm's ledger showed 74-95% cost reduction on specific workflows, with every attorney review verified and every AI contribution logged.

### Why a Standard

The vocabulary HTOKEN introduced — `PENDING`, `CONFIRMED`, `BLENDED`, `AI_ONLY`, `routing_reason`, `verification_proof`, `human_only_cost`, `savings_pct` — turned out to be universal. Healthcare organizations face the same compliance verification requirements (certified coders, licensed practitioners). Financial services needs the same audit trails. Software engineering teams need the same blended cost analysis.

HTOKEN is a **communication standard** — a shared language so that AI systems, human workers, leadership dashboards, and compliance auditors are all reading from the same ledger. Like HTTP standardized how computers communicate, HTOKEN standardizes how organizations account for human-AI collaboration.

### Design Philosophy

Every element of this specification — the routing protocol, the verification escalation, the comparative cost analysis, the conformance levels — exists because a production system needed it. This standard was developed through real-world deployment, not theoretical design.

For questions, contributions, or conformance certification, contact:

- **Standard Author:** Iron Noodle Technologies LLC
- **Website:** ironnoodle.com
- **Repository:** github.com/rstan251/htoken-spec

---

## 20. Role-Based Pay Lookup

This section defines how an HTOKEN labor contribution is priced in money from a **job role**, so the human-effort side of the ledger can use published averages when a worker-specific contract rate is not applied.

Machine-readable artifacts:

- JSON Schema: [`schema/htoken-role-pay-registry.schema.json`](./schema/htoken-role-pay-registry.schema.json)
- REFERENCE registry (U.S. national): [`examples/role-pay-registry.us-bls-oews-may-2025.json`](./examples/role-pay-registry.us-bls-oews-may-2025.json)
- Conversion example: [`examples/htoken-to-pay.example.json`](./examples/htoken-to-pay.example.json)

### 20.1 What one HTOKEN represents (time)

Section 4.1 defines an HTOKEN as a discrete unit of human labor contribution measured on four dimensions, one of which is **time**. Section 5.1 defines that time dimension as **duration in hours** (`htoken_hours`): decimal hours, minimum precision 0.1 hr (6 minutes recommended).

HTOKEN does **not** introduce a second token-count unit analogous to AI model tokens. Conversion to pay always goes through hours:

```
human_effort_hours = htoken_hours
htoken_cost        = human_effort_hours × resolved_hourly_rate
```

`resolved_hourly_rate` is the hourly rate in the registry currency after the override rule in Section 20.4.

A 0.5 HTOKEN-hour of `developer` labor is 0.5 hours, not "half of one abstract token." Ledger entries MAY record any positive duration at the allowed precision.

### 20.2 Role registry

Implementations that price labor by role MUST maintain a **role pay registry**. Each entry MUST include:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `role_id` | STRING | YES | Stable identifier (`developer`, `designer`, `analyst`, …). Lowercase, `[a-z0-9_]+` |
| `display_name` | STRING | YES | Human-readable role name |
| `pay_unit` | ENUM | YES | MUST be `hourly` in this version of the spec (matches Section 5.2) |
| `currency` | STRING | YES | ISO 4217 code. USD recommended |
| `average_pay` | DECIMAL | YES | Average pay per `pay_unit` in `currency` |
| `source_ref` | STRING | YES | Citation or URI for `average_pay` |
| `as_of` | STRING | YES | Survey or effective period (`YYYY-MM` or `YYYY-MM-DD`) |

Each entry SHOULD also include:

| Field | Type | Description |
|-------|------|-------------|
| `soc_code` | STRING | Occupational classifier used by the source (U.S. SOC 2018 when citing BLS OEWS) |
| `soc_title` | STRING | Official occupation title from that classifier |
| `wage_statistic` | STRING | Which statistic `average_pay` is (e.g. `mean_hourly`, `median_hourly`) |
| `geography` | STRING | Coverage of the figure (e.g. `US-national`, `US-AZ`, `org:acme`) |
| `value_kind` | ENUM | `REFERENCE` (sourced public statistic) or `EXAMPLE` (illustrative only) |
| `notes` | STRING | Caveats (billing vs. wage, exclusions) |

Registry-level metadata MUST include `spec_version`, `status` (`REFERENCE` or `EXAMPLE`), `pay_unit`, `currency`, `as_of`, and a registry-level `source_ref` when all rows share a source.

`role_id` values are an open set. Implementations MAY add roles. The following identifiers SHOULD be recognized when the corresponding work appears on the ledger (they match common HTOKEN workflows in Section 11.6 and the use cases in Section 16):

`developer`, `web_developer`, `programmer`, `qa_tester`, `designer`, `ui_designer`, `analyst`, `data_scientist`, `computer_systems_analyst`, `operations_research_analyst`, `financial_analyst`, `lawyer`, `paralegal`, `accountant`, `project_manager`, `hr_specialist`, `market_research_analyst`, `compliance_officer`, `information_security_analyst`, `network_administrator`, `technical_writer`, `customer_service`, `it_support`, `medical_records_specialist`, `registered_nurse`, `public_relations_specialist`, `executive_assistant`, `bookkeeping_clerk`, `sales_representative_services`, `general_operations_manager`

### 20.3 Conversion rule (HTOKEN → time → pay)

Given a ledger entry with `htoken_role_id` and `htoken_hours`:

```
1. Look up registry row R where R.role_id = htoken_role_id
2. resolved_hourly_rate = override_rate(R)   // Section 20.4
3. Confirm R.pay_unit == "hourly"
4. htoken_hourly_rate = resolved_hourly_rate
5. htoken_cost        = htoken_hours × htoken_hourly_rate
   (field name htoken_cost_usd when currency is USD)
```

Worked REFERENCE example (not a billing-rate example):

- Role: `developer` (SOC 15-1252 Software Developers)
- `average_pay`: 71.20 USD / hour
- Source: U.S. BLS OEWS May 2025, national **mean hourly wage**
- Effort: `htoken_hours` = 0.5
- Pay: `0.5 × 71.20 = 35.60` USD

This is **employer-paid wage**, not a client billable rate. Section 16's attorney example at $300/hr is a **billable** figure and MUST be stored as `htoken_rate_source = contract` or `internal`, not as the BLS REFERENCE average.

### 20.4 Override rule (regional and organization rates)

Published registry values are defaults. Implementers MUST apply this precedence (highest first):

| Priority | Source | `htoken_rate_source` | When to use |
|----------|--------|----------------------|-------------|
| 1 | Named worker contract or engagement rate | `contract` | A specific person's rate is known |
| 2 | Organization rate table (internal grades, cost centers) | `internal` | Org-specific averages or burdened cost |
| 3 | Regional / market table (same `role_id`, narrower geography) | `market` | State, metro, or country-specific published wages |
| 4 | Spec REFERENCE registry (e.g. U.S. national BLS OEWS) | `published_reference` | Fallback when no override exists |
| 5 | Implementer-supplied illustrative figure | `custom` | Only when labeled `value_kind = EXAMPLE` |

Rules:

1. An override MUST keep the same `role_id` and MUST set its own `source_ref` and `as_of`. It MUST NOT silently overwrite the published `source_ref`.
2. Overrides MUST NOT rewrite historical ledger rows (Section 13.2). New work uses the rate in effect at `date`.
3. If currency differs from the ledger base currency, convert using a documented FX rate and record that rate's `as_of`.
4. Burdened rates (wages plus benefits, overhead, or margin) are `internal` or `contract`. They MUST NOT be labeled as BLS OEWS figures.
5. When uncertain which published wage to use, Section 9.3 still applies: be conservative (lower estimate) and document the basis.

### 20.5 REFERENCE values (U.S. BLS OEWS, May 2025)

The table below and the JSON file in `examples/` are labeled **REFERENCE**. Figures are U.S. national **mean hourly wages** from the U.S. Bureau of Labor Statistics Occupational Employment and Wage Statistics (OEWS) survey, May 2025, Table 1, published 2026-05-15:

https://www.bls.gov/news.release/ocwage.t01.htm

OEWS wages are straight-time, gross, employer-paid pay. They exclude overtime, severance, shift differentials, nonproduction bonuses, and employer cost of benefits ([BLS OEWS technical notes](https://www.bls.gov/news.release/ocwage.tn.htm)). They are **not** professional billing rates.

| `role_id` | Display name | SOC | Mean hourly (USD) | `as_of` | `value_kind` |
|-----------|--------------|-----|-------------------|---------|--------------|
| `developer` | Software Developer | 15-1252 | 71.20 | 2025-05 | REFERENCE |
| `web_developer` | Web Developer | 15-1254 | 47.49 | 2025-05 | REFERENCE |
| `programmer` | Computer Programmer | 15-1251 | 50.56 | 2025-05 | REFERENCE |
| `qa_tester` | Software QA Analyst and Tester | 15-1253 | 53.60 | 2025-05 | REFERENCE |
| `designer` | Graphic Designer | 27-1024 | 33.92 | 2025-05 | REFERENCE |
| `ui_designer` | Web and Digital Interface Designer | 15-1255 | 56.49 | 2025-05 | REFERENCE |
| `analyst` | Management Analyst | 13-1111 | 54.71 | 2025-05 | REFERENCE |
| `data_scientist` | Data Scientist | 15-2051 | 60.96 | 2025-05 | REFERENCE |
| `computer_systems_analyst` | Computer Systems Analyst | 15-1211 | 55.10 | 2025-05 | REFERENCE |
| `operations_research_analyst` | Operations Research Analyst | 15-2031 | 47.95 | 2025-05 | REFERENCE |
| `financial_analyst` | Financial and Investment Analyst | 13-2051 | 56.15 | 2025-05 | REFERENCE |
| `lawyer` | Lawyer | 23-1011 | 89.35 | 2025-05 | REFERENCE |
| `paralegal` | Paralegal and Legal Assistant | 23-2011 | 33.51 | 2025-05 | REFERENCE |
| `accountant` | Accountant and Auditor | 13-2011 | 45.56 | 2025-05 | REFERENCE |
| `project_manager` | Project Management Specialist | 13-1082 | 53.24 | 2025-05 | REFERENCE |
| `hr_specialist` | Human Resources Specialist | 13-1071 | 39.42 | 2025-05 | REFERENCE |
| `market_research_analyst` | Market Research Analyst and Marketing Specialist | 13-1161 | 43.03 | 2025-05 | REFERENCE |
| `compliance_officer` | Compliance Officer | 13-1041 | 42.50 | 2025-05 | REFERENCE |
| `information_security_analyst` | Information Security Analyst | 15-1212 | 63.71 | 2025-05 | REFERENCE |
| `network_administrator` | Network and Computer Systems Administrator | 15-1244 | 49.85 | 2025-05 | REFERENCE |
| `technical_writer` | Technical Writer | 27-3042 | 46.62 | 2025-05 | REFERENCE |
| `customer_service` | Customer Service Representative | 43-4051 | 22.40 | 2025-05 | REFERENCE |
| `it_support` | Computer User Support Specialist | 15-1232 | 32.37 | 2025-05 | REFERENCE |
| `medical_records_specialist` | Medical Records Specialist | 29-2072 | 27.30 | 2025-05 | REFERENCE |
| `registered_nurse` | Registered Nurse | 29-1141 | 48.76 | 2025-05 | REFERENCE |
| `public_relations_specialist` | Public Relations Specialist | 27-3031 | 40.44 | 2025-05 | REFERENCE |
| `executive_assistant` | Executive Secretary and Executive Administrative Assistant | 43-6011 | 38.05 | 2025-05 | REFERENCE |
| `bookkeeping_clerk` | Bookkeeping, Accounting, and Auditing Clerk | 43-3031 | 25.75 | 2025-05 | REFERENCE |
| `sales_representative_services` | Sales Representative of Services | 41-3091 | 39.63 | 2025-05 | REFERENCE |
| `general_operations_manager` | General and Operations Manager | 11-1021 | 64.87 | 2025-05 | REFERENCE |

`source_ref` for every row in this table:

`U.S. BLS OEWS May 2025 Table 1 — https://www.bls.gov/news.release/ocwage.t01.htm`

Implementations outside the United States SHOULD substitute a comparable official earnings source for their geography and set `geography`, `source_ref`, and `as_of` accordingly, or mark figures `EXAMPLE` if no official source is used.

### 20.6 Ledger recording

When a rate is resolved via this lookup, the ledger entry SHOULD set:

- `htoken_role_id` — the registry key
- `htoken_role` — `display_name` (or a more specific job title)
- `htoken_hourly_rate` — `resolved_hourly_rate`
- `htoken_cost_usd` — hours × rate (or equivalent in base currency)
- `htoken_rate_source` — the precedence row actually used
- `htoken_rate_as_of` — the `as_of` of that row
- `htoken_rate_source_ref` — the `source_ref` of that row

### 20.7 Conformance

- **Level 1:** Role registry not required.
- **Level 2:** MUST resolve human hourly rates from a canonical table. If rates are role-averaged, the table MUST satisfy Section 20.2 and the conversion in 20.3.
- **Level 3:** MUST implement the override precedence in 20.4, persist `source_ref` and `as_of` on ledger entries that used the lookup, and preserve rate history.

---

## 21. Document History

| Version | Date | Notes |
|---------|------|-------|
| 1.0.0 | 2026-03-14 | Initial draft. 19 sections. |
| 1.1.0 | 2026-12-17 | Adds Section 20 role-based pay lookup, role registry schema and BLS OEWS REFERENCE table, ledger provenance fields, and `/htoken/roles` API. Backward compatible with 1.0.0. |

---

*HTOKEN Standard Specification v1.1 -- 2026 Iron Noodle Technologies LLC. Licensed under CC BY 4.0.*
