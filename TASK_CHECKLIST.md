# Task Checklist

This checklist is the operational queue. Keep it aligned with `CURRENT_STATUS.md`, `IMPLEMENTATION_ROADMAP.md`, and `DEVELOPMENT_LOG.md`.

## Project governance baseline

- [ ] Review the new governance documents for factual accuracy.
- [ ] Verify documentation links and Markdown formatting.
- [ ] Run or confirm the appropriate documentation checks on the exact commit.
- [ ] Reconcile `CURRENT_STATUS.md` with the resulting commit and CI run.
- [ ] Record completion in `DEVELOPMENT_LOG.md`.

## Runtime verification

- [ ] Confirm the integration loads cleanly on the user's current Home Assistant version.
- [ ] Confirm all six school devices/entities are present and update successfully.
- [ ] Inspect current Hobbs Middle School menu groups and verify whether Second Line is populated.
- [ ] Confirm today's and tomorrow's menus against LINQ's current public menu.
- [ ] Confirm the 14-day menu range and calendar event dates.
- [ ] Verify polling refresh and recovery after a temporary API/network failure.
- [ ] Verify date rollover using Home Assistant's configured timezone.
- [ ] Capture sanitized logs only if a reproducible issue requires them.

## Automated quality and compatibility

- [ ] Keep parser/API/calendar regression tests aligned with observed payload behavior.
- [x] Add tests for accepted feature behavior and the date-window boundary regression.
- [ ] Check Home Assistant API/deprecation compatibility before using newer platform features.
- [ ] Confirm the Lovelace card remains compatible with entity states and attributes.
- [x] Python compilation passed on latest feature head `659ed95f3966f07f20f974aca1692fa80eb19d06`.
- [x] Full pytest suite passed on latest feature head `659ed95f3966f07f20f974aca1692fa80eb19d06`.
- [x] HACS validation passed on latest feature head `659ed95f3966f07f20f974aca1692fa80eb19d06`.
- [x] Exact-head workflow [52879688208](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52879688208) passed all jobs.
- [x] Documentation-only commits after the validated code/test commit are included in the successful exact-head run.

## Shareable meal-calendar feature — accepted design

- [x] Confirm 18 school-specific feed types: combined, breakfast-only, and lunch-only for each of six schools.
- [x] Inspect current coordinator, calendar entity, and config-flow architecture.
- [x] Evaluate existing Home Assistant iCalendar API feed capabilities and limitations.
- [x] Defer direct Google Calendar API synchronization; phase one is native iCalendar feeds.
- [x] Design both-meal parsing from one LINQ response per school.
- [x] Preserve existing entity unique IDs and config-entry compatibility.
- [x] Choose a dedicated feed endpoint instead of 18 separate iCalendar integration config entries.
- [x] Define external HTTPS, bearer URL secrecy, token rotation/revocation, and failure/cache behavior.
- [x] Define a rolling 14-day feed window; physical Google/Apple subscription behavior remains to be proven.
- [x] Document implementation, tests, and migration/compatibility constraints and obtain approval before runtime changes.

## Native shareable calendar feeds — implementation in progress

- [x] User approved native Shelley-managed iCalendar feeds for phase one.
- [x] Confirmed 18 feeds: combined, breakfast-only, and lunch-only for each of six schools.
- [x] Document endpoint, bearer-token, external HTTPS, event UID, serialization, and test architecture.
- [x] Parse both meals from each school's existing LINQ response without extra requests.
- [x] Preserve existing sensor data and configured-meal calendar unique IDs.
- [x] Add complementary meal calendar entities (12 school/meal calendars total).
- [x] Implement 18 read-only iCalendar feeds with a rolling 14-day window.
- [x] Persist 18 independent tokens with private storage and support revocation/rotation.
- [x] Provide authenticated options-flow display of share links; do not expose tokens in recorder-persisted entity state.
- [x] Add parser, calendar, feed, token, and serialization regression tests.
- [x] Diagnose and correct the initial CI test's exclusive all-day DTEND boundary assertion.
- [x] Pass exact-head compile, full pytest, and HACS validation on latest feature head `659ed95f3966f07f20f974aca1692fa80eb19d06`.
- [ ] Complete physical Home Assistant install/update and external HTTPS tests.
- [ ] Validate subscription and menu correction behavior in Google Calendar and Apple Calendar.
- [x] Update README, unreleased changelog, roadmap, architecture, and task documentation.

## New implementation proposals

- [ ] Capture each user proposal in `IMPLEMENTATION_ROADMAP.md`.
- [ ] Clarify expected user benefit and target Home Assistant experience.
- [ ] Check feasibility against available LINQ data and existing entity/card architecture.
- [ ] Assess compatibility, privacy, maintenance, API stability, and failure behavior.
- [ ] Define acceptance criteria and regression tests.
- [ ] Obtain user approval before implementation.
- [ ] Update scope, status, changelog, and docs when accepted or delivered.

## Release readiness

- [ ] Update integration version and changelog consistently.
- [ ] Verify README, manifest, HACS metadata, and release package.
- [ ] Pass required CI on the release commit.
- [ ] Complete required Home Assistant installation checks.
- [ ] Prepare user-facing release notes and migration notes, if any.

Do not merge PR #2 or PR #3, publish a release, or bump the integration version without explicit user authorization.
