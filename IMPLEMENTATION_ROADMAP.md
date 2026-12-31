# Implementation Roadmap and Proposal Register

This is a proposal register, not a promise that every idea will be implemented. Keep proposed, accepted, in-progress, blocked, and completed work clearly distinguished.

## Prioritization principles

Evaluate proposals against:
1. Practical benefit to the household's school-menu workflow.
2. Reliability and quality of source data available from LINQ.
3. Fit with Home Assistant's native entities and user experience.
4. Compatibility with existing entity IDs, dashboards, and the custom Lovelace card.
5. Privacy, safety, maintenance cost, and resilience to LINQ API changes.
6. Testability and ability to validate on a real Home Assistant installation.

Prefer small, independently testable increments. Do not add complexity without a clear user benefit.

## Proposal template

### [Proposal title] — Proposed

- **User problem / benefit:**
- **Expected behavior:**
- **Target surface:** Integration / entities / calendar / Lovelace card / documentation / other
- **Required source data:**
- **Evidence that the source supports it:**
- **Compatibility impact:**
- **Privacy and safety considerations:**
- **Failure/degraded behavior:**
- **Acceptance criteria:**
- **Automated tests:**
- **Home Assistant validation:**
- **Decision:** Proposed / Accepted / Deferred / Rejected / In progress / Complete

## Initial candidate areas for discussion

These are prompts for discussion only, not approved features or claims of feasibility:

- **Menu freshness and diagnostics:** expose last successful update and clear stale-data/error context using supported Home Assistant coordinator patterns.
- **Menu availability and completeness:** make it easier to distinguish a confirmed no-menu day from missing, incomplete, or unavailable source data.
- **Calendar usefulness:** evaluate whether meal-specific calendar metadata or clearer event summaries would improve planning without duplicating existing entities.
- **Lovelace card improvements:** review the existing card for clearer today/tomorrow presentation, school selection, menu-group visibility, and graceful handling of unavailable entities.
- **Menu change awareness:** assess whether meaningful menu changes can be detected reliably and surfaced without noisy notifications.
- **Configuration and setup:** assess whether polling/options can be adjusted after setup and whether setup guidance/error messages can be improved.
- **Operational resilience:** evaluate backoff, retry behavior, stale-data handling, and API schema-change diagnostics against Home Assistant conventions.

Do not implement these candidates until the user has clarified which outcomes matter and the source-data/architecture review supports them.

## Decision log

No new feature proposal has been approved at the initial 2026-12-30 baseline. Awaiting the user's ideas and priorities.
