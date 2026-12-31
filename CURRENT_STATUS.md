# Current Status

_Last reconciled: 2026-12-30_

## Repository baseline

- Repository: [kraroed/shelley-sd60-school-lunches](https://github.com/kraroed/shelley-sd60-school-lunches)
- Default branch: `main`
- Baseline `main` HEAD: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`
- Integration domain: `linq_shelley`
- Integration version in manifest: `1.5.3`
- Baseline exact-head CI run [43380365006](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/43380365006) passed Python compile/tests and HACS validation.
- Governance branch exact-head CI run [52871649348](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52871649348) passed both jobs.
- Open issues: none returned by the latest repository search.
- Draft PR #2 and draft PR #3 are open and unmerged.

## Active work — native shareable calendar feeds

- Approved design: `CALENDAR_FEED_ARCHITECTURE.md`.
- Feature branch: `feature/native-shareable-calendar-feeds`.
- Feature PR: [#3 — Add native shareable school meal calendar feeds](https://github.com/kraroed/shelley-sd60-school-lunches/pull/3), open, draft, unmerged, targeting `main`.
- Governance PR: [#2 — Add project governance and continuity documentation](https://github.com/kraroed/shelley-sd60-school-lunches/pull/2), open, draft, unmerged.
- Last feature code/test commit validated: `993c2b479dbc741ba5b5ae368c7d24b0379e7118`.
- Exact-head workflow [52879257585](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52879257585) completed successfully on that commit:
  - Python compilation: passed.
  - Full pytest suite: passed.
  - HACS validation: passed.
- The corrected date-boundary test verifies that an in-window January 18 all-day event may correctly have an exclusive January 19 `DTEND`, while January 19 is not included as an event `DTSTART` and the out-of-window lunch is excluded.
- Subsequent commits `d9c5704407188888d890d0652a504c8788de6d92`, `d73d5c4f9c745be7f8fd14e8e262aca08f52ecae`, and `ac466b0beba0512ad37eb22a7732e752f3a9f07c` contain documentation-only reconciliation. No runtime code or tests changed after the passing CI commit.
- Exact-head CI for the later documentation-only branch head has not yet been reported; the implementation and tests are validated on the preceding code/test commit.

## Implemented capabilities

- Each school coordinator parses Breakfast and Lunch from one existing LINQ request per polling cycle.
- Legacy configured-meal sensor data and existing configured-meal calendar unique IDs are preserved.
- Six complementary meal calendars have been added, for 12 meal-specific calendars total.
- Eighteen read-only iCalendar feeds are implemented: combined, breakfast-only, and lunch-only for each of six schools.
- Feeds use stable school/meal/date UIDs, all-day events, RFC 5545 escaping and UTF-8-safe line folding, and a rolling 14-local-calendar-day window.
- Eighteen independent bearer tokens are stored using Home Assistant private storage. The authenticated options flow displays links and can rotate all tokens.
- Public feed requests require a configured HTTPS external URL. Unknown tokens return 404; feeds without an initial source snapshot return 503; stale last-known data is served with a stale-data response header.
- README, changelog, architecture, roadmap, checklist, status, and development log describe the feature.

## Remaining validation and limitations

- Exact-head CI for the latest documentation-only branch head has not yet been confirmed; no runtime or test code changed after the passing CI commit above.
- Physical installation/update on the user's Home Assistant OS instance has not occurred in this work cycle.
- Existing entity IDs and the 12 calendar entities still require physical HA verification.
- Public HTTPS reachability and external access must be tested.
- Google Calendar web subscription and Apple Calendar subscription must be tested using clients without Home Assistant access.
- Menu correction behavior, stable UID updates, token rotation/revocation, and stale-data behavior require physical end-to-end validation.
- External calendar providers control their own URL refresh cadence; updates may be delayed.
- A live LINQ API payload was not independently verified during the earlier audit. CI fixtures do not establish live data completeness.
- No version bump, merge, or release has occurred. Direct Google Calendar API synchronization remains deferred.

## Next actions

1. Confirm whether GitHub Actions ran on the documentation-only commits after `993c2b479dbc741ba5b5ae368c7d24b0379e7118`; if not, treat the passing code/test commit as the current automated validation evidence.
2. Arrange physical Home Assistant installation/update and validate existing entities plus all 12 calendars.
3. Verify public HTTPS access, Google Calendar and Apple Calendar subscriptions, menu correction propagation, stale-data behavior, and token revocation.
4. Do not merge either draft PR or publish a release without explicit user authorization.
