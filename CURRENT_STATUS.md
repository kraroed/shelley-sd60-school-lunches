# Current Status

_Last reconciled: 2026-12-30_

## Repository baseline

- Repository: [kraroed/shelley-sd60-school-lunches](https://github.com/kraroed/shelley-sd60-school-lunches)
- Default branch: `main`
- Baseline `main` HEAD: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`
- Integration domain: `linq_shelley`
- Integration version in manifest: `1.5.3`
- Latest `main` commit: **Add regression tests and strengthen CI** (2026-11-13); `main` remains unchanged during governance work.
- Open issues at baseline audit: none found
- Open pull requests at baseline audit: none found

## CI baseline

Exact-HEAD workflow run:
- Run: [43380365006](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/43380365006)
- Commit: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`
- Result: completed successfully on 2026-11-13.
- Python compile and tests: passed.
- HACS validation: passed.

This is the verified CI baseline for `main`; separate exact-head validation for the governance branch is recorded below.

## Governance branch validation

- Draft PR: [#2 — Add project governance and continuity documentation](https://github.com/kraroed/shelley-sd60-school-lunches/pull/2)
- Branch: `docs/project-governance-baseline`
- Latest HEAD: `22cfe22383673427d2c99062f350999491e201d5`
- Exact-head workflow run: [52871649348](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52871649348)
- Result: completed successfully; HACS validation and Python compile/tests both passed.
- Artifacts: none reported.
- PR state: open, draft, unmerged. `main` remains at `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`.
- Live repository check on 2026-12-30: no open issues found.

## Implemented capabilities

See `PROJECT_SCOPE.md` and `README.md`. The repository currently documents six schools, breakfast/lunch selection, daily and 14-day menu sensors, calendars, school-specific menu-group sensors, polling, and a dashboard example/card.

## Existing automated coverage

The repository contains:
- `tests/test_api.py`
- `tests/test_calendar.py`
- `tests/test_parser.py`

The documented suite covers date parsing, meal filtering, menu de-duplication, menu-group normalization, school identifiers, request behavior, malformed responses, HTTP/connection failures, and calendar event behavior.

## Known limitations and unverified areas

- A direct live LINQ API request could not be independently retrieved during the audit; this is an access limitation of the audit path, not evidence that LINQ is down.
- The Hobbs Middle School `2nd Line` to `Second Line` normalization has regression coverage, but the current live Hobbs payload has not been independently confirmed in this audit.
- Actual operation on the user's Home Assistant installation has not been re-verified in this session.
- Recovery after a real LINQ outage, current menu freshness, all six schools' live data, and date rollover need installation-level validation.
- Home Assistant compatibility beyond the dependencies and versions exercised by CI should be evaluated before adopting newer APIs.
- The repository's custom Lovelace card is part of the product surface and should be audited alongside integration changes that affect entity attributes or names.

## Active work

**Design the 18 per-school shareable meal-calendar feeds and confirm the delivery architecture.**

Working branch: `docs/project-governance-baseline`  
Baseline parent: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`

This documentation pass is separate from feature implementation. New implementation proposals should first be recorded and evaluated in `IMPLEMENTATION_ROADMAP.md`.

## Shareable calendar implementation — in progress

- User approved native Shelley-managed iCalendar feeds as phase one; direct Google Calendar API synchronization is deferred.
- Target: 18 read-only feeds (combined, breakfast-only, lunch-only for each of six schools).
- Approved design: `CALENDAR_FEED_ARCHITECTURE.md`.
- Feature branch: `feature/native-shareable-calendar-feeds`, based on the governance documentation branch head.
- Runtime work is authorized but not yet complete. No release or physical Home Assistant validation has occurred.

### Implementation gates

1. Parse both meals from one existing LINQ request per school without changing legacy sensor data.
2. Add six complementary calendar entities while preserving all existing entity unique IDs.
3. Implement 18 token-isolated RFC 5545 feeds with 14-day rolling windows and authenticated link management.
4. Add token rotation and safe external URL handling.
5. Add unit/integration tests for parsing, entity compatibility, serialization, feed isolation, and token rotation.
6. Pass exact-head CI, then complete physical Home Assistant and external calendar-client validation before release.
