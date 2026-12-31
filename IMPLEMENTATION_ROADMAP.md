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


## Accepted direction — Per-school shareable meal calendars

### Shareable school meal calendars — Accepted for design

- **User problem / benefit:** Allow parents, caregivers, and other family members who do not use Home Assistant to follow each school's upcoming breakfast and lunch menus.
- **Expected behavior:** Provide an independently shareable calendar for each of the six schools, automatically maintained from the integration's LINQ menu data. Target a rolling 14-day horizon, subject to actual menu data availability.
- **Target surface:** Integration calendar export and optionally Google Calendar synchronization; user-facing setup and sharing documentation.
- **Required source data:** Parsed school/date/meal/menu items and any verified menu-group details already obtained by the coordinator.
- **Evidence that the source supports it:** Existing integration sensors and calendar entities already represent school menu data. Live availability and completeness across all six schools still require verification.
- **Compatibility impact:** Preserve existing Home Assistant calendar entities and entity IDs. Treat external feeds/calendars as an additive feature.
- **Privacy and safety considerations:** Public iCalendar links are bearer links: anyone who obtains a link may be able to read its feed. Use unguessable per-school tokens, HTTPS, token rotation/revocation, and avoid embedding private household data. Google API access requires explicit user OAuth authorization and carefully scoped permissions.
- **Failure/degraded behavior:** Retain last known good events where appropriate, indicate stale data in feed metadata or diagnostics where supported, and never silently turn API failure into an empty valid menu. Ensure expired events are removed and menu changes update stable event identities rather than creating duplicates.
- **Acceptance criteria:**
  1. Each school has a separate calendar export.
  2. Each feed covers the next 14 calendar days where LINQ provides data.
  3. Breakfast and lunch are distinguishable, with school name and menu details.
  4. Menu corrections update existing events; repeated refreshes do not duplicate events.
  5. The rolling window advances and expired events are removed.
  6. Feed access can be revoked/rotated without exposing Home Assistant credentials.
  7. A non-Home-Assistant user can subscribe and receive updates through a supported calendar client.
  8. API failures, missing menu data, and confirmed no-menu days remain distinguishable.
  9. Tests cover serialization, stable UIDs, escaping/time zones, updates, deletions, rolling dates, and access control.
- **Automated tests:** Unit tests for event generation and iCalendar serialization; integration tests for feed access and synchronization; regression tests for menu edits, no-menu dates, API failures, and rolling date boundaries.
- **Home Assistant validation:** Verify external HTTPS reachability and subscription from Google Calendar and Apple Calendar using accounts/devices that do not have Home Assistant access.
- **Decision:** Accepted for design; implementation architecture awaits user choice.

### Architecture choices to resolve

1. **iCalendar subscription feed:** Publish one token-protected HTTPS `.ics` URL per school. Calendar apps subscribe to the URL and refresh on their own schedule. A feed must be reachable from outside the home network; the user must understand that anyone with the secret URL can access it.
2. **Direct Google Calendar synchronization:** With explicit Google OAuth, create and maintain six secondary Google calendars. This can provide native Google sharing controls and faster synchronization, but adds Google credential setup, token storage/refresh, API scopes, quota/error handling, and ongoing OAuth maintenance.
3. **Both:** Implement the portable iCalendar feed first, then add Google API synchronization as an optional second delivery method if the user wants it.

A Home Assistant iCalendar API integration exists and can expose selected Home Assistant calendar entities as iCalendar feeds. Evaluate whether it can safely provide the per-school feed requirement before implementing a custom HTTP feed endpoint. Do not assume it provides all desired token, isolation, and maintenance semantics without testing.

No Google OAuth client, public endpoint, calendar, or feed should be created until the architecture and sharing model are confirmed.
