# Current Status

_Last reconciled: 2026-12-30_

## Repository baseline

- Repository: [kraroed/shelley-sd60-school-lunches](https://github.com/kraroed/shelley-sd60-school-lunches)
- Default branch: `main`
- Baseline `main` HEAD: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`
- Integration domain: `linq_shelley`
- Stable installed baseline: `1.5.3`
- Prerelease candidate manifest version: `1.6.0b1`
- Baseline exact-head CI run [43380365006](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/43380365006) passed Python compile/tests and HACS validation.
- Open issues: two issues are present; neither blocks the approved calendar-feed prerelease work.
- Draft PR #2 and draft PR #3 remain open and unmerged.

## Active work — native shareable calendar feeds

- Approved design: `CALENDAR_FEED_ARCHITECTURE.md`.
- Feature branch: `feature/native-shareable-calendar-feeds`.
- Feature PR: [#3 — Add native shareable school meal calendar feeds](https://github.com/kraroed/shelley-sd60-school-lunches/pull/3), open, draft, unmerged, targeting `main`.
- Governance PR: [#2 — Add project governance and continuity documentation](https://github.com/kraroed/shelley-sd60-school-lunches/pull/2), open, draft, unmerged.
- Prerelease candidate: `1.6.0b1`; manifest and changelog have been updated for opt-in testing.
- Latest candidate-preparation head before this status reconciliation: `830d86aa264c2873f87ae6b94e4cad2e072eedc5`.
- Exact-head CI for the prerelease candidate is queued; current run [52882397839](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52882397839) is testing head `830d86aa264c2873f87ae6b94e4cad2e072eedc5`. Previous exact-head workflow [52880065975](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52880065975) passed Python compilation/tests and HACS validation on the prior feature head `40010c4b0de26fd56efebee63ff6c6486edcbeb7`.
- Earlier exact-head workflow [52879688208](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52879688208) passed all jobs on `659ed95f3966f07f20f974aca1692fa80eb19d06`.

## Implemented capabilities

- Each school coordinator parses Breakfast and Lunch from one existing LINQ request per polling cycle.
- Legacy configured-meal sensor data and existing configured-meal calendar unique IDs are preserved.
- Six complementary meal calendars have been added, for 12 meal-specific calendars total.
- Eighteen read-only iCalendar feeds are implemented: combined, breakfast-only, and lunch-only for each of six schools.
- Feeds use stable school/meal/date UIDs, all-day events, RFC 5545 escaping and UTF-8-safe line folding, and a rolling 14-local-calendar-day window.
- Eighteen independent bearer tokens are stored using Home Assistant private storage. The authenticated options flow displays links and can rotate all tokens.
- Public feed requests require a configured HTTPS external URL. Unknown tokens return 404; feeds without an initial source snapshot return 503; stale last-known data is served with a stale-data response header.

## Remaining validation and limitations

- Exact-head CI for `1.6.0b1` must pass before tagging/publishing.
- Physical installation/update on the user's Home Assistant OS instance has not occurred.
- Existing entity IDs and the 12 calendar entities still require physical HA verification.
- Public HTTPS reachability and external access must be tested.
- Google Calendar web subscription and Apple Calendar subscription must be tested using clients without Home Assistant access.
- Menu correction behavior, stable UID updates, token rotation/revocation, and stale-data behavior require physical end-to-end validation.
- External calendar providers control their own URL refresh cadence; updates may be delayed.
- A live LINQ API payload was not independently verified during the earlier audit. CI fixtures do not establish live data completeness.
- This is an opt-in prerelease candidate, not a stable release. Direct Google Calendar API synchronization remains deferred.

## Next actions

1. Confirm exact-head CI on the prerelease candidate.
2. Publish GitHub prerelease `1.6.0b1` from the feature branch only after CI passes.
3. Install through Home Assistant Marketplace with prereleases enabled and validate existing entities plus all 12 calendars.
4. Verify public HTTPS access, Google Calendar and Apple Calendar subscriptions, menu correction propagation, stale-data behavior, and token revocation.
5. Do not merge either draft PR or publish a stable release without explicit user authorization.
