# Current Status

_Last reconciled: 2026-12-30_

## Repository baseline

- Repository: [kraroed/shelley-sd60-school-lunches](https://github.com/kraroed/shelley-sd60-school-lunches)
- Default branch: `main`
- Baseline `main` HEAD: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`
- Integration domain: `linq_shelley`
- Integration version in manifest: `1.5.3`
- Existing baseline exact-head CI run [43380365006](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/43380365006) passed Python compile/tests and HACS validation.
- Governance branch exact-head CI run [52871649348](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52871649348) passed both jobs.
- Open issues: none returned by the latest repository search.
- Draft PR #2 and draft PR #3 are open and unmerged.

## Active work — native shareable calendar feeds

- Approved design: `CALENDAR_FEED_ARCHITECTURE.md`.
- Feature branch: `feature/native-shareable-calendar-feeds`.
- Feature PR: [#3 — Add native shareable school meal calendar feeds](https://github.com/kraroed/shelley-sd60-school-lunches/pull/3), open, draft, unmerged, targeting `main`.
- Governance PR: [#2 — Add project governance and continuity documentation](https://github.com/kraroed/shelley-sd60-school-lunches/pull/2), open, draft, unmerged.
- Feature commit under test: `a88a7968f1944c934747ebf908954f1a4af2bcb5`, correcting the rolling-window test assertion after the prior CI run.
- Previous feature head: `0e49783fd69f9294a0d13e458d0ebd9f47913275`.
- Previous exact-head workflow [52878702067](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52878702067) completed with failure: Python compile passed, 41 tests passed, one test failed; HACS validation passed.
- Failure diagnosis: the test incorrectly asserted that `20260119` must not occur anywhere in the iCalendar body. The valid January 18 all-day event has an exclusive `DTEND` of January 19. The corrected test now asserts that January 19 is not a `DTSTART`, the out-of-window lunch event is absent, and exactly three in-window events are present.
- Exact-head CI for `a88a7968f1944c934747ebf908954f1a4af2bcb5` is pending; no passing result is claimed yet.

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

- Exact-head CI must pass on the latest feature branch head.
- Physical installation/update on the user's Home Assistant OS instance has not occurred in this work cycle.
- Existing entity IDs and the 12 calendar entities still require physical HA verification.
- Public HTTPS reachability and external access must be tested.
- Google Calendar web subscription and Apple Calendar subscription must be tested using clients without Home Assistant access.
- Menu correction behavior, stable UID updates, token rotation/revocation, and stale-data behavior require physical end-to-end validation.
- External calendar providers control their own URL refresh cadence; updates may be delayed.
- A live LINQ API payload was not independently verified during the earlier audit. CI fixtures do not establish live data completeness.
- No version bump, merge, or release has occurred. Direct Google Calendar API synchronization remains deferred.

## Next actions

1. Check exact-head CI for `a88a7968f1944c934747ebf908954f1a4af2bcb5`.
2. If it fails, inspect the failed job and correct the underlying issue with tests and same-cycle documentation.
3. After CI passes, arrange physical Home Assistant validation and external calendar-client tests.
4. Do not merge either draft PR or publish a release without explicit user authorization.
