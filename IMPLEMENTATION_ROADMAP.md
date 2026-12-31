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

The shareable meal-calendar proposal below is the first feature approved after the initial 2026-12-30 governance baseline. Other candidate areas remain unapproved.

## Accepted direction — Per-school shareable meal calendars

### Shareable school meal calendars — In progress

- **User problem / benefit:** Allow parents, caregivers, and other family members who do not use Home Assistant to follow each school's upcoming breakfast and lunch menus.
- **Expected behavior:** Provide 18 independently subscribable feeds: for each of six schools, one combined breakfast-and-lunch feed, one breakfast-only feed, and one lunch-only feed. Maintain them from the same LINQ response data, targeting a rolling 14-day horizon subject to actual source availability.
- **Target surface:** Native integration calendar export and user-facing setup/sharing documentation. Direct Google Calendar API synchronization is deferred.
- **Required source data:** Parsed school/date/meal/menu items and any verified menu-group details already obtained by the coordinator.
- **Evidence that the source supports it:** Existing integration sensors and calendar entities represent school menu data. Live availability and completeness across all six schools still require verification.
- **Compatibility impact:** Preserve existing Home Assistant calendar entities and entity IDs. Treat external feeds/calendars as an additive feature.
- **Privacy and safety considerations:** Public iCalendar links are bearer links: anyone who obtains a link may be able to read its feed. Use unguessable per-feed tokens, HTTPS, token rotation/revocation, and avoid embedding private household data.
- **Failure/degraded behavior:** Retain last known good events where appropriate, indicate stale data in response metadata, and never silently turn API failure into a new empty snapshot. Ensure expired events are removed and menu changes update stable event identities rather than creating duplicates.
- **Acceptance criteria:**
  1. Each of the six schools has three separate exports: combined breakfast/lunch, breakfast-only, and lunch-only (18 feeds total).
  2. Each feed covers the next 14 calendar days where LINQ provides data.
  3. Breakfast and lunch are distinguishable, with school name and menu details.
  4. Menu corrections update existing events; repeated refreshes do not duplicate events.
  5. The rolling window advances and expired events are removed.
  6. Feed access can be revoked/rotated without exposing Home Assistant credentials.
  7. A non-Home-Assistant user can subscribe and receive updates through a supported calendar client.
  8. API failures, missing menu data, and confirmed no-menu days remain distinguishable.
  9. Tests cover serialization, stable UIDs, escaping, date boundaries, updates, rolling dates, and access control.
- **Automated tests:** Unit tests for event generation and iCalendar serialization; integration tests for feed access and synchronization; regression tests for menu edits, no-menu dates, API failures, and rolling date boundaries.
- **Home Assistant validation:** Verify external HTTPS reachability and subscription from Google Calendar and Apple Calendar using accounts/devices that do not have Home Assistant access.
- **Decision:** User approved native Shelley-managed iCalendar feeds as phase one. Direct Google Calendar API synchronization is deferred as an optional future phase. The 18-feed requirement is confirmed.

### Approved phase-one architecture

1. **Native Shelley-managed iCalendar feeds:** Publish 18 independently subscribable read-only `.ics` URLs from one integration HTTP view. Each URL has its own cryptographically random bearer token, and the token maps to exactly one fixed school/feed combination. Store tokens with Home Assistant's private storage helper; rotate tokens through the authenticated integration options flow. Show links only in that administrator-facing flow, not as entity attributes or recorder-persisted states.
2. **External access:** Use Home Assistant's configured external URL when it is HTTPS. Sharing requires public HTTPS reachability. If no HTTPS external URL is configured, show relative paths and explain the prerequisite rather than presenting a misleading local-only URL as shareable.
3. **Feed generation:** Generate RFC 5545 all-day events on demand from existing coordinator snapshots, with stable UIDs derived from school, meal, and date. Combined feeds include both meals; filtered feeds include one meal. Target the next 14 local calendar days, constrained by actual LINQ data.
4. **Dual-meal source data:** Each of the six existing coordinators continues one LINQ request per polling cycle but parses both Breakfast and Lunch. Keep legacy selected-meal data and menu-group behavior unchanged. Add the complementary meal calendar entity while preserving existing unique IDs.
5. **Direct Google Calendar API synchronization — deferred:** No OAuth client, scopes, or Google API writes in phase one. Consider only as a separately approved future feature.

### Implementation and validation status

- Runtime implementation is present on `feature/native-shareable-calendar-feeds` and is proposed in draft PR #3.
- The implementation adds dual-meal parsing, six complementary calendar entities, 18 token-isolated feeds, an authenticated options flow, token rotation, and RFC 5545 serialization.
- Initial feature CI run [52878702067](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52878702067) found one faulty test assertion about an exclusive all-day event end date; Python compilation and HACS validation passed, and 41 other tests passed.
- The test assertion was corrected to distinguish the in-window January 18 event's exclusive January 19 `DTEND` from an out-of-window January 19 `DTSTART`.
- The corrected feature head must pass exact-head CI before the automated gate is complete.
- Physical Home Assistant installation, public HTTPS reachability, Google Calendar/Apple Calendar subscriptions, menu-correction propagation, and token revocation remain unverified acceptance gates.
- No release version bump, merge, or release is authorized by this roadmap entry.


## Accepted improvement — Grouped menu choices in calendar feeds (2026-12-30)

- **User request:** For schools with menu choices, show the choice headings before their items and make headings bold so families can scan the choices quickly.
- **Behavior:** Grouped descriptions use Main Menu, Hot n Ready, Grab N Go, Second Line when present, and Shared Items last. Each group's items appear beneath its heading. Any flat source items not present in a group remain visible under Other Items. Schools without groups retain their existing simple item-list descriptions.
- **Formatting:** Keep standard RFC 5545 `DESCRIPTION` plain text for broad compatibility. Add a best-effort HTML `X-ALT-DESC;FMTTYPE=text/html` with bold headings for clients that support the extension. Client rendering varies; bold is not guaranteed universally.
- **Compatibility:** No change to feed URLs, tokens, event UIDs, event dates, LINQ request count, polling, or calendar entity IDs. No token rotation is required.
- **Approval:** User explicitly approved implementation on existing draft PR #3 on 2026-12-30.
- **Acceptance:** Tests verify deterministic group ordering, Shared Items last, preservation of all flat items, bold HTML alternative, plain-text fallback, and unchanged simple formatting when no groups are present. Physical rendering must be checked in the user's calendar client before claiming cross-client bold support.
