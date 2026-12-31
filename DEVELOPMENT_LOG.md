# Development Log

## 2026-12-30 — Approved native shareable calendar feeds

- User approved native Shelley-managed iCalendar feeds as phase one; direct Google Calendar API synchronization is deferred.
- Confirmed 18 feeds: combined breakfast/lunch, breakfast-only, and lunch-only for each of six schools.
- Added `CALENDAR_FEED_ARCHITECTURE.md` with the endpoint security model, persistent per-feed bearer tokens, authenticated link display and rotation, external HTTPS requirements, RFC 5545 serialization, compatibility constraints, and acceptance gates.
- Updated the roadmap and status to reflect implementation authorization.
- Feature branch: `feature/native-shareable-calendar-feeds`, based on the governance documentation branch.
- Exact-head CI for preceding governance documentation head `ee2c504877b0c23de98c947f45efc5408f617f0e` passed both HACS validation and Python compile/tests. This does not validate the new feature branch commits.
- No runtime code has changed yet. Next: implement dual-meal coordinator data, complementary calendar entities, feed endpoint, options-flow link display/rotation, and tests.


## 2026-12-30 — Shareable calendar requirements and architecture investigation

- User confirmed 18 school-specific feeds: combined breakfast/lunch, breakfast-only, and lunch-only for each of the six schools.
- Refreshed live GitHub state: draft PR #2 remains open and unmerged; branch `docs/project-governance-baseline` is at `22cfe22383673427d2c99062f350999491e201d5`; `main` remains at `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`; no open issues were found.
- Exact-head workflow run `52871649348` completed successfully. Both HACS validation and Python compile/tests passed; no artifacts were reported.
- Inspected the existing integration implementation. Config flow currently selects one meal and uses the district ID as a unique config-entry ID, so a second breakfast/lunch config entry is not supported. Each entry creates six school calendar entities for its selected meal.
- LINQ client response is parsed into a selected meal by the coordinator. Investigate parsing both meal types from each school's single response, retaining existing entity unique IDs and avoiding duplicate network requests.
- Reviewed the existing Home Assistant iCalendar API project's documented behavior: one feed URL per config entry, included-calendar selection, secret URL with rotation, cached last-successful events, 503 when no successful source snapshot exists, and a broad default time window. Eighteen feeds would require eighteen config entries if using this integration; verify practical manageability and 14-day window behavior.
- No runtime code, endpoint, Google OAuth client, feed, or calendar was created. Direct Google Calendar API synchronization remains undecided; recommend iCalendar first and Google sync as optional later work.
- **Next step:** confirm delivery-method scope, then design source calendars, feed configuration, security, and compatibility migration before implementation.


This log records meaningful implementation, research, validation, and project-management events. Newest entries go first.

## 2026-12-30 — Initial project governance baseline

- Confirmed the correct repository: `kraroed/shelley-sd60-school-lunches`.
- Confirmed default branch `main` at `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`.
- Confirmed integration version `1.5.3` and domain `linq_shelley`.
- Reviewed README, changelog, manifest, API client, coordinator, sensor/calendar/config-flow implementation, CI workflow, and test inventory.
- Confirmed no open issues or pull requests at audit time.
- Confirmed exact-HEAD CI run `43380365006` passed both Python compile/tests and HACS validation.
- Recorded limits: no independent live LINQ response retrieval and no physical Home Assistant verification during this audit.
- Started documentation governance work on branch `docs/project-governance-baseline`.
- No integration runtime code or released version changed in this work cycle.

## Entry template

### YYYY-MM-DD — Short title

- **Context:**
- **Changes:**
- **Evidence / tests:**
- **Outcome:**
- **Remaining limitations:**
- **Next step:**
