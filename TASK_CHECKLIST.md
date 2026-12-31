# Task Checklist

## Completed — 1.6.0b4 release, all-feed rotation, and Apple Calendar replacement

- [x] Implement save-before-activation token rotation in `CalendarFeedManager.async_rotate_tokens`.
- [x] Add regression test simulating persistent-storage failure and verifying existing active tokens remain unchanged.
- [x] Pass exact-head CI on implementation commit `7694eac8a28faa1862b9a4eee7709e906a3d778d`: workflow [52916343994](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52916343994).
- [x] Prepare and publish prerelease `1.6.0b4`; temporary release branch `release/1.6.0b4` points to exact candidate commit `ffece4a63cfa7f06778d15230783fecf80bd50e1`.
- [x] Pass exact-head CI for `1.6.0b4`: workflow [52916833862](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52916833862), including Python compilation, full pytest suite, and HACS validation.
- [x] User installed `1.6.0b4` and restarted Home Assistant.
- [x] User submitted all-18 feed rotation; Home Assistant displayed all 18 replacement feeds. Treat old links as revoked; direct negative testing of every old URL was not performed.
- [x] User removed the old Shelley High School iPhone Apple Calendar subscription and added the replacement feed.
- [x] Physically validate grouped menu ordering/readability in iPhone Apple Calendar; plain-text content reads adequately.
- [x] Record Apple Calendar client limitation: bold HTML headings are not rendered; do not promise bold formatting in this client.
- [ ] If useful, physically test the remaining 17 feeds; no other active subscribers were reported.
- [ ] When a real menu correction naturally occurs, verify Home Assistant data, feed DESCRIPTION update with stable event UID, and eventual Apple Calendar refresh without a duplicate. Pending; do not modify live school menu data to force this test.
- [x] Reconcile physical validation and client limitations in project documentation; latest feature HEAD `f7019209938936686d8bdbdc9977a45e0a125a92` passed exact-head workflow [52921360723](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52921360723).
- [x] Keep PR #2 and PR #3 open, draft, and unmerged; no stable release or merge without separate authorization.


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
- [x] Python compilation passed on latest feature head `40010c4b0de26fd56efebee63ff6c6486edcbeb7`.
- [x] Full pytest suite passed on latest feature head `40010c4b0de26fd56efebee63ff6c6486edcbeb7`.
- [x] HACS validation passed on latest feature head `40010c4b0de26fd56efebee63ff6c6486edcbeb7`.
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
- [x] Pass exact-head compile, full pytest, and HACS validation on latest feature head `40010c4b0de26fd56efebee63ff6c6486edcbeb7`.
- [x] Diagnose blank Configure menu labels and missing feed-link description: custom integration lacked required `translations/en.json`.
- [x] Add runtime English translations and a regression test that keeps `translations/en.json` synchronized with `strings.json`.
- [x] Pass exact-head CI for the translation fix and parity test on commit `3e62ba39faf148f2f0c16cd54417c550e3e4b0cf` (workflow [52890047141](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52890047141)); Python compile/tests and HACS validation passed.
- [ ] After the user authorizes, publishes, and installs corrected prerelease `1.6.0b2`, retest the iPhone options flow and confirm all 18 feed links appear; do not rotate tokens during this display test.
- [ ] Validate subscription and menu correction behavior in Google Calendar and Apple Calendar.
- [x] Update README, unreleased changelog, roadmap, architecture, and task documentation.

## Grouped calendar menu descriptions

- [x] User approved grouped choices before items, with Shared Items last and bold headings where supported.
- [x] Implement deterministic menu-group ordering and preserve ungrouped source items.
- [x] Retain standards-based plain-text DESCRIPTION and add best-effort HTML X-ALT-DESC.
- [x] Add regression tests for ordering, item preservation, rich alternative, and ungrouped fallback.
- [x] Run Python compilation and the full pytest suite on exact PR #3 head `86f235ab2c353b18e3fb7763680c1599d87084fb`; both passed in workflow [52905218482](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52905218482).
- [x] Confirm HACS validation passes on that exact head in workflow [52905218482](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52905218482).
- [ ] Physically verify how the user's calendar app renders grouped headings; do not promise bold if the client ignores X-ALT-DESC.

## New implementation proposals

- [ ] Capture each user proposal in `IMPLEMENTATION_ROADMAP.md`.
- [ ] Clarify expected user benefit and target Home Assistant experience.
- [ ] Check feasibility against available LINQ data and existing entity/card architecture.
- [ ] Assess compatibility, privacy, maintenance, API stability, and failure behavior.
- [ ] Define acceptance criteria and regression tests.
- [ ] Obtain user approval before implementation.
- [ ] Update scope, status, changelog, and docs when accepted or delivered.

## Release readiness

- [x] Obtain explicit user authorization for an opt-in prerelease.
- [x] Update manifest version to `1.6.0b1` and document prerelease scope in the changelog.
- [x] Reconcile status and development log for prerelease preparation.
- [x] Verify the candidate manifest version and changelog; HACS validation passed.
- [x] Pass required CI on exact candidate commit `3076b7ca5018a6a5c47757648dc3e05e838986a7` (workflow [52882446777](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52882446777)).
- [x] Prepare corrected opt-in prerelease candidate `1.6.0b2` in manifest, changelog, README, status, checklist, and development log.
- [x] Pass exact-head CI on final version-bumped `1.6.0b2` candidate commit `9a7c15404bb138757ade3ba97e7d98a30030a22d` (workflow [52890509112](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52890509112)); Python compilation, full pytest suite, and HACS validation passed.
- [x] User explicitly authorized, published, and installed prerelease `1.6.0b2`.
- [x] Enable prereleases and install `1.6.0b2` in Home Assistant.
- [x] Physically verify the corrected Configure labels, all 18 links display, HTTPS external URL, and one feed's external cellular access and event content.
- [ ] Validate the remaining 17 feeds, calendar-client refresh/correction behavior, and rich-description rendering. Do not rotate tokens without separate explicit authorization.
- [x] Prepare copy-ready prerelease tag, title, and description; prerelease `1.6.0b2` is published and installed.

The user explicitly authorized publication of prerelease `1.6.0b2`, and confirmed it is published and installed. Do not merge PR #2 or PR #3 or publish a stable release without separate explicit authorization.


## 1.6.0b3 prerelease candidate preparation

- [x] User authorized preparation of candidate 1.6.0b3 for review; publication remains separately gated.
- [x] Update integration manifest version to 1.6.0b3.
- [x] Promote grouped calendar-description changes into the 1.6.0b3 changelog section.
- [x] Record candidate scope, prior exact-head CI evidence, and outstanding physical validation.
- [ ] Pass Python compilation, full pytest suite, and HACS validation on the final exact candidate commit.
- [ ] Obtain separate explicit user authorization before creating a tag or publishing a GitHub prerelease.
- [ ] Install only after publication is separately authorized; physically verify grouped ordering and whether the calendar client renders bold headings.
- [ ] Keep PR #2 and PR #3 open, draft, and unmerged; do not rotate or revoke feed tokens.
