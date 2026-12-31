# Current Status

_Last reconciled: 2026-12-30_

## Repository baseline

- Repository: [kraroed/shelley-sd60-school-lunches](https://github.com/kraroed/shelley-sd60-school-lunches)
- Default branch: `main`
- Baseline `main` HEAD: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`
- Integration domain: `linq_shelley`
- Integration version in manifest: `1.5.3`
- Latest baseline commit: **Add regression tests and strengthen CI** (2026-11-13)
- Open issues at baseline audit: none found
- Open pull requests at baseline audit: none found

## CI baseline

Exact-HEAD workflow run:
- Run: [43380365006](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/43380365006)
- Commit: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`
- Result: completed successfully on 2026-11-13.
- Python compile and tests: passed.
- HACS validation: passed.

This is the latest verified CI baseline found during the 2026-12-30 audit. It does not validate any later commit.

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

**Establish project governance and a durable implementation roadmap.**

Working branch: `docs/project-governance-baseline`  
Baseline parent: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`

This documentation pass is separate from feature implementation. New implementation proposals should first be recorded and evaluated in `IMPLEMENTATION_ROADMAP.md`.

## Next acceptance criteria

1. Governance documents are reviewed for factual accuracy and committed.
2. Documentation CI passes on the exact documentation commit (or any limitations are recorded).
3. The user supplies the new implementation ideas for triage and prioritization.
4. Each accepted idea receives explicit scope, compatibility impact, tests, and acceptance criteria before code changes.
