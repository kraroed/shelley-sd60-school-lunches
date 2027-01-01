## 2026-12-31 — Stable 1.6.0 release and Home Assistant installation verified

- **Release:** Refreshed live GitHub state. Stable release `1.6.0` is published, `draft=false`, `prerelease=false`, with release target `release/1.6.0`. The temporary release branch and `main` both pointed to exact candidate commit `12b96964a826f31166006a742a98cec71e3013ad` at publication.
- **Automated evidence:** Exact-head workflow [52923004220](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52923004220) passed HACS validation, Python compilation, and the full pytest suite on the stable release candidate.
- **Physical installation:** User confirmed HACS reports installed version 1.6.0 and Home Assistant was restarted after installation.
- **Physical operation:** User reports Shelley functionality works and entities are present after the stable installation.
- **Visibility discrepancy:** User cannot find a corresponding entry in Settings → Devices & services → Integrations. Device information reached through an entity identifies “School Menu” by “LINQ Connect” and device “Shelley SD60 School Lunches.” This is recorded as an unresolved integration-list visibility discrepancy, not a functional failure. No removal, reload, or reinstall was attempted or recommended because the integration is working.
- **Documentation reconciliation:** Updated `CURRENT_STATUS.md`, `TASK_CHECKLIST.md`, and this log to mark release/CI/installation gates complete and preserve the separate visibility follow-up. Updated the 1.6.0 changelog heading and release evidence from “stable release candidate” to “published stable release.”
- **Scope:** Documentation-only updates after publication; no runtime code, manifest version, release tag, or release branch was changed. The tagged stable release remains at `12b96964a826f31166006a742a98cec71e3013ad`.
- **Security:** No calendar feed URLs or bearer tokens were accessed, copied, or recorded.
- **Remaining limitations:** Integration-list visibility remains unexplained. Menu-correction propagation remains future validation pending a natural source correction; do not modify live menu data to force a test. Other feed variants remain optional checks.
- **Next:** Preserve the working Home Assistant state. If investigating the visibility discrepancy, use non-disruptive, non-sensitive evidence and document observations separately from hypotheses.

## 2026-12-31 — Merge calendar feeds and prepare stable 1.6.0

- User authorized moving the validated calendar-feed implementation to `main` and treating real menu-correction propagation as future validation.
- Marked PR #3 ready for review and squash-merged it. GitHub confirmed merge commit `0f6af5a9ac27827a95fd0d25555959df173f8918`.
- Exact feature-head workflow [52922110504](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52922110504) passed both jobs: Python compilation/full pytest and HACS validation.
- Closed PR #2 as superseded after confirming PR #3 includes the governance documentation. Added a PR comment explaining the closure.
- Prepared stable version `1.6.0` in the integration manifest and changelog. Updated current status and checklist to reflect merge state, physical Apple Calendar validation, and the release gates.
- The stable candidate still requires a fresh exact-head CI run after these release metadata/documentation changes. No stable tag or GitHub Release has been created yet.
- The user's installed 1.6.0b4 has already physically validated the active Shelley High School Apple Calendar subscription and grouped plain-text menu readability. Apple Calendar's lack of bold HTML heading rendering is documented as a client limitation.
- Menu-correction propagation remains pending until a natural correction occurs. Do not change live school menu data to force the test; this is not a stable-release blocker.
- No feed URLs or bearer tokens were accessed or recorded.

## 2026-12-31 — Repository refresh and remaining validation clarified

- Refreshed live GitHub state. Feature branch `feature/native-shareable-calendar-feeds` is at `f7019209938936686d8bdbdc9977a45e0a125a92`; exact-head workflow [52921360723](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52921360723) completed successfully. Python compilation/full pytest and HACS validation jobs both passed.
- Verified prerelease `1.6.0b4` remains published as a prerelease with release target `release/1.6.0b4`; that branch still points to exact candidate `ffece4a63cfa7f06778d15230783fecf80bd50e1`.
- Verified PR #2 and PR #3 remain open, draft, and unmerged, both targeting `main`. No merge or stable release was performed.
- User reports no known upcoming school-menu correction. Menu-correction propagation is therefore deferred until a natural correction occurs; do not alter live school data to force the test. On a future correction, compare Home Assistant data, feed description, stable event UID, and Apple Calendar refresh.
- The remaining 17 feed variants are untested but optional; the user previously reported Shelley High School was the only active subscription.
- No runtime code or release metadata changed in this review. No bearer URLs or tokens were accessed or recorded.

## 2026-12-31 — 1.6.0b4 rotation and Apple Calendar replacement physically validated

- **Release:** Refreshed live GitHub state. Prerelease `1.6.0b4` is published, targets temporary branch `release/1.6.0b4`, and points to exact candidate commit `ffece4a63cfa7f06778d15230783fecf80bd50e1`. Exact-head workflow [52916833862](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52916833862) passed Python compilation, full pytest, and HACS validation.
- **Installation:** User confirmed 1.6.0b4 was installed and Home Assistant restarted.
- **Rotation:** User submitted the authorized all-18 feed rotation. Home Assistant returned to the shareable-feed page and displayed all 18 replacement feeds. Treat all previous links as revoked. No direct negative request was made to every old URL, so do not claim independent endpoint-by-endpoint revocation testing.
- **Subscriber inventory:** User confirmed Shelley High School was the only active subscription and that no other feeds were shared or subscribed.
- **Apple Calendar:** User removed the old Shelley High School subscription and successfully added the new replacement feed copied privately from Home Assistant. User confirmed the menu is listed correctly and reads adequately.
- **Rendering limitation:** Apple Calendar does not render the optional bold HTML headings. The standard plain-text grouped description is readable and accepted. Mark grouped ordering/readability physically validated; bold rendering is not supported in this tested client.
- **Security:** Never reproduce the previously exposed bearer URL or any replacement URL/token in project documentation, logs, or chat.
- **Project state:** PR #2 and PR #3 remain open, draft, and unmerged. No stable release or merge was performed.
- **Next:** Menu-correction refresh propagation through external calendar-provider polling remains to be tested if/when a suitable menu change occurs.

## 2026-12-31 — Transactional token rotation fix validated; prepare 1.6.0b4

- **Context:** The user authorized rotation of all 18 calendar-feed bearer links. The first attempt on installed 1.6.0b3 returned “Unknown error occurred” and no replacement links appeared. A private comparison found the currently displayed Shelley High School lunch token identical to the existing iPhone subscription token; this does not establish the state of all 18 feeds.
- **Security:** Treat the exposed bearer token as compromised. Do not reproduce it. Do not retry rotation on 1.6.0b3.
- **Implementation:** `async_rotate_tokens` now persists a separate complete replacement-token dictionary before assigning it to `self.tokens`. A storage exception therefore leaves the old in-memory token set active.
- **Regression test:** Added `test_failed_token_rotation_keeps_existing_tokens_active`, using a failing store to assert the old tokens remain unchanged after save failure.
- **Evidence:** Exact-head workflow [52916343994](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52916343994) passed on `7694eac8a28faa1862b9a4eee7709e906a3d778d`. Both Python compile/tests and HACS validation jobs completed successfully.
- **Candidate:** Prepared manifest/changelog version 1.6.0b4 for review. It is not published; final candidate exact-head CI and separate explicit publication authorization remain required.
- **Next:** Verify candidate CI; after user separately authorizes publication and installs the corrected prerelease, guide the already-authorized all-18 rotation. Update subscribers after rotation because all prior URLs will be invalidated.

# Development Log

## 2026-12-30 — Prepare grouped-calendar prerelease candidate 1.6.0b3

- User explicitly authorized preparing a 1.6.0b3 prerelease candidate for review; publication was not authorized.
- Updated the integration manifest from 1.6.0b2 to 1.6.0b3 and moved the grouped calendar-description changes into a dedicated changelog section.
- Candidate scope: deterministic menu-group ordering, Shared Items last, retention of ungrouped source items, and best-effort HTML bold headings with plain-text DESCRIPTION fallback.
- Prior implementation head passed exact-head workflow [52905218482](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52905218482); subsequent documentation-updated head passed exact-head workflow [52907929590](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52907929590). The new version-bumped candidate requires its own exact-head CI.
- Installed HA remains on 1.6.0b2. Physical grouped-description and bold-heading rendering remains unverified.
- No tag or GitHub release was created. No tokens were rotated or revoked. PR #2 and PR #3 remain open, draft, and unmerged.

## 2026-12-31 — Grouped calendar description exact-head CI passes

- Exact PR #3 head `86f235ab2c353b18e3fb7763680c1599d87084fb` passed workflow [52905218482](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52905218482).
- HACS validation passed; Python compilation passed; the full test suite passed.
- The passing run includes the grouped-description ordering tests and corrected iCalendar line-unfolding assertion.
- PR #3 remains open, draft, and unmerged. The user's installed integration remains `1.6.0b2`; grouped formatting has not been released or installed.
- Physical verification of bold-heading rendering in the user's calendar client remains outstanding. No feed tokens or URLs were changed or rotated. No release or merge was performed.


## 2026-12-30 — Grouped calendar menu descriptions

- User physically validated one Shelley High School feed in a calendar client and requested that menu choices precede their items, with bold headings.
- User approved implementation on the existing draft PR #3.
- Updated feed serialization to order Main Menu, Hot n Ready, Grab N Go, Second Line when present, and Shared Items last. Items absent from groups remain visible under Other Items.
- Kept standard plain-text DESCRIPTION and added best-effort HTML X-ALT-DESC with bold headings for clients that support it; client-specific rendering remains to be physically checked.
- Added regression tests for ordering, HTML alternative, and unchanged plain-text behavior when no groups are available.
- Automated validation and exact-head CI are pending. No feed tokens or URLs were changed; no token rotation occurred. PR #3 remains draft and unmerged.


## 2026-12-30 — Exact-head translation fix passes; prepare corrected prerelease candidate

- Confirmed PR #3 feature head `3e62ba39faf148f2f0c16cd54417c550e3e4b0cf` through exact-head workflow [52890047141](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52890047141).
- Both jobs completed successfully: Python compile and full pytest suite passed; HACS validation passed.
- Prepared corrected opt-in prerelease candidate `1.6.0b2` by updating the integration manifest, changelog, README, current status, checklist, and this log. The candidate includes `translations/en.json` and the parity regression test.
- Final candidate commit `9a7c15404bb138757ade3ba97e7d98a30030a22d` passed exact-head workflow [52890509112](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52890509112): Python compilation, full pytest suite, and HACS validation all passed.
- No Git tag or GitHub release has been created. User authorization for `1.6.0b1` does not authorize publication of `1.6.0b2`; wait for explicit authorization.
- Installed HA version remains `1.6.0b1`; the corrected options flow has not yet been physically verified on the user's iPhone.
- No feed bearer tokens were rotated, revoked, or disclosed. PR #2 and PR #3 remain open, draft, and unmerged.


## 2026-12-30 — Diagnose and fix blank options-flow UI

- Reproduced the reported behavior from the user's observations: blank Configure menu labels and a feed-link form that showed only the Done checkbox, with no description or URLs.
- Inspected the live feature branch and current Home Assistant developer documentation. Custom integrations load translations from `translations/<language>.json`; `strings.json` is a source file and is not read directly at runtime.
- Confirmed the feature branch contained `custom_components/linq_shelley/strings.json` but no `custom_components/linq_shelley/translations/en.json`. This packaging defect explains both missing labels and missing feed description.
- Added a complete `translations/en.json` mirroring the existing source strings in commit `5076d51b2f305706f6c8b885e511fafcc11faef9`.
- Added `tests/test_translations.py` to assert that the runtime English translations remain identical to `strings.json`, commit `a7fff33c601204a911ca77c57d1c5914d2810a63`.
- Exact-head CI and physical iPhone retest are pending. The installed 1.6.0b1 has not changed; do not assume the fix is installed or verified until a corrected opt-in prerelease is separately authorized, published, and installed.
- No feed tokens were rotated or revoked. PR #3 remains open, draft, and unmerged; PR #2 remains open, draft, and unmerged.


## 2026-12-30 — Exact-head prerelease validation passed

- Exact prerelease candidate commit `3076b7ca5018a6a5c47757648dc3e05e838986a7` passed workflow [52882446777](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52882446777).
- Python compilation and the full pytest suite passed.
- HACS validation passed.
- Verified the manifest declares `1.6.0b1` and the changelog contains the dedicated prerelease notes.
- PR #3 remains open, draft, unmerged, and targets `main`; PR #2 remains open, draft, and unmerged.
- The automated gate is cleared for an opt-in prerelease. Physical Home Assistant installation, external HTTPS access, and Google/Apple subscription behavior remain untested.
- A GitHub release/tag has not been published. Prepare the release using tag `1.6.0b1`, target branch `feature/native-shareable-calendar-feeds`, and mark it as a prerelease. Stable release and PR merges remain unauthorized.

## 2026-12-30 — Prepare opt-in calendar-feed prerelease candidate

- User explicitly authorized preparing and publishing prerelease `1.6.0b1` so the calendar-feed feature can be installed through Home Assistant Marketplace.
- Confirmed the installed Home Assistant integration baseline is `1.5.3`; user also confirmed a full Home Assistant backup has completed.
- Refreshed live GitHub state: PR #3 remains open, draft, and unmerged on `feature/native-shareable-calendar-feeds`; PR #2 remains open, draft, and unmerged on `docs/project-governance-baseline`.
- Confirmed the feature branch manifest still declared `1.5.3`; updated it to `1.6.0b1`.
- Promoted the implemented calendar-feed entries from the Unreleased changelog section into a dedicated `1.6.0b1` prerelease section, clearly noting that physical HA and external calendar-client validation remain outstanding.
- Updated `CURRENT_STATUS.md` to distinguish the stable installed baseline, prerelease candidate, previous passing CI, and pending exact-head validation.
- Prerelease candidate commit after manifest and changelog updates: `165cd0b385774f9257a0b06aafa568e3c99c28a8`; status documentation was subsequently reconciled in commit `1a5c31b67f3760b1cac898f556066eb14903c90f`.
- Previous exact-head CI [52880065975](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52880065975) passed on the prior feature head `40010c4b0de26fd56efebee63ff6c6486edcbeb7`; this does not validate the version/documentation changes.
- **Release gate:** run and confirm CI on the final exact candidate commit before creating the GitHub prerelease/tag.
- No tag or GitHub release has been published yet. Both PRs remain open, draft, and unmerged.
- Physical HA installation, public HTTPS reachability, Google/Apple subscriptions, event correction, stale-data, and token-revocation validation remain outstanding.

## 2026-12-30 — Latest feature head passes all automated CI gates

- Refreshed live GitHub state for draft PR #2 and draft PR #3. Both remain open, draft, unmerged, and mergeable; PR #3 still targets `main`.
- Confirmed PR #3 head `659ed95f3966f07f20f974aca1692fa80eb19d06`.
- Exact-head workflow [52879688208](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52879688208) completed successfully on that head.
- HACS validation: passed.
- Python compilation: passed.
- Full pytest suite: passed.
- No workflow artifacts were produced.
- This exact-head run validates the documentation-only reconciliations that followed the already passing feature code/test commit `993c2b479dbc741ba5b5ae368c7d24b0379e7118`; runtime code and tests were unchanged after that commit.
- Updated `CURRENT_STATUS.md`, `TASK_CHECKLIST.md`, and this log to reflect the latest successful exact-head result.
- Physical Home Assistant installation/update, public HTTPS reachability, Google Calendar and Apple Calendar subscription, menu correction propagation, stale-data behavior, and token revocation remain outstanding.
- No release version bump, merge, or release occurred.

## 2026-12-30 — Calendar-feed CI passes; reconcile architecture documentation

- Exact-head workflow [52879257585](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52879257585) passed on commit `993c2b479dbc741ba5b5ae368c7d24b0379e7118`.
- Python compilation passed; the full pytest suite passed; HACS validation passed.
- The run validated the corrected iCalendar date-boundary test. The serializer correctly includes an in-window January 18 event with exclusive January 19 `DTEND`, excludes a January 19 `DTSTART`, and does not include the out-of-window lunch event.
- After the passing code/test commit, made documentation-only reconciliations: clarified all-day `DTEND` and stable revision timestamps in `CALENDAR_FEED_ARCHITECTURE.md`; removed obsolete unresolved-design and pre-implementation language from `IMPLEMENTATION_ROADMAP.md`.
- These later changes do not modify runtime code or tests. The latest-head workflow above subsequently validated the complete branch including these documentation changes.
- Draft PR #2 and draft PR #3 remain open and unmerged. No version bump, merge, or release occurred.
- Next: arrange physical Home Assistant installation, public HTTPS reachability, and Google/Apple calendar subscription validation.

## 2026-12-30 — Correct iCalendar 14-day boundary regression assertion

- Refreshed live GitHub state: PR #2 and PR #3 remain open, draft, and unmerged; `main` remains at `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`.
- Exact-head feature workflow [52878702067](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52878702067) completed with Python compile passing, 41 tests passing, one test failing, and HACS validation passing.
- Inspected the failing combined-feed test and serializer. The serializer correctly uses the exclusive `DTEND` date for all-day events: an in-window January 18 event therefore contains `DTEND;VALUE=DATE:20260119`.
- The test incorrectly prohibited the date string `20260119` anywhere in the body and also expected only two events despite explicitly including an in-window January 18 breakfast event.
- Corrected the test to assert that January 19 is not an event `DTSTART`, the January 19 out-of-window lunch is absent, and the feed contains the three expected in-window events. No serializer behavior was changed.
- Correction commit: `a88a7968f1944c934747ebf908954f1a4af2bcb5`. Exact-head CI passed on the subsequent branch commit after the status/log/checklist reconciliation.
- Updated `CURRENT_STATUS.md`, `TASK_CHECKLIST.md`, and this log in the same work cycle.
- Remaining gates: physical Home Assistant installation, public HTTPS reachability, Google Calendar and Apple Calendar subscription tests, event correction behavior, and token revocation.
- No release, merge, or version bump was performed.

## 2026-12-30 — Approved native shareable calendar feeds

- User approved native Shelley-managed iCalendar feeds as phase one; direct Google Calendar API synchronization is deferred.
- Confirmed 18 feeds: combined breakfast/lunch, breakfast-only, and lunch-only for each of six schools.
- Added `CALENDAR_FEED_ARCHITECTURE.md` with the endpoint security model, persistent per-feed bearer tokens, authenticated link display and rotation, external HTTPS requirements, RFC 5545 serialization, compatibility constraints, and acceptance gates.
- Updated the roadmap and status to reflect implementation authorization.
- Feature branch: `feature/native-shareable-calendar-feeds`, based on the governance documentation branch.
- Exact-head CI for preceding governance documentation head `ee2c504877b0c23de98c947f45efc5408f617f0e` passed both HACS validation and Python compile/tests. This does not validate the new feature branch commits.
- No runtime code had changed at this design checkpoint.

## 2026-12-30 — Shareable calendar requirements and architecture investigation

- User confirmed 18 school-specific feeds: combined breakfast/lunch, breakfast-only, and lunch-only for each of six schools.
- Refreshed live GitHub state: draft PR #2 remained open and unmerged; branch `docs/project-governance-baseline` was at `22cfe22383673427d2c99062f350999491e201d5`; `main` was at `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`.
- Exact-head workflow run `52871649348` completed successfully. Both HACS validation and Python compile/tests passed; no artifacts were reported.
- Inspected the existing integration implementation. Config flow selected one meal and used the district ID as a unique config-entry ID, so a second breakfast/lunch config entry was not supported. Each entry created six school calendar entities for its selected meal.
- LINQ client response was parsed into a selected meal by the coordinator. Investigate parsing both meal types from one response, retaining existing sensor data and calendar unique IDs and avoiding duplicate network requests.
- No live LINQ response was independently verified during this architecture audit.

This log records meaningful implementation, research, validation, and project-management events. Newest entries go first.

## 2026-12-30 — Initial project governance baseline

- Confirmed the correct repository: `kraroed/shelley-sd60-school-lunches`.
- Confirmed default branch `main` at `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`.
- Confirmed integration version `1.5.3` and domain `linq_shelley`.
- Reviewed README, changelog, manifest, API client, coordinator, sensor/calendar/config-flow implementation, CI workflow, and test inventory.
- Confirmed exact-HEAD CI run `43380365006` passed both Python compile/tests and HACS validation.
- Recorded limits: no independent live LINQ response retrieval and no physical Home Assistant verification during that audit.
- Started documentation governance work on branch `docs/project-governance-baseline`.
- No integration runtime code or released version changed in that work cycle.

## 2026-12-30/31 — Native shareable calendar feed implementation

- Implemented dual-meal parsing in each existing school coordinator using one LINQ request per polling cycle. Legacy configured-meal coordinator data and lunch menu-group behavior remain available to existing sensors.
- Added the complementary meal calendar for each school, bringing the integration to 12 meal-specific calendars while retaining the configured-meal unique IDs.
- Added RFC 5545 feed serialization with 14-day local-date windows, all-day events, stable UIDs, escaped text, UTF-8-safe line folding, and source-content-based DTSTAMP/LAST-MODIFIED values.
- Added 18 independently tokenized feed URLs, stored with Home Assistant private storage permissions. The public HTTP view is read-only, rejects unknown tokens, requires an HTTPS external URL, and marks stale snapshots in a response header.
- Added an authenticated options flow to display all links and rotate/revoke all 18 URLs.
- Added tests for dual-meal single-request parsing, complementary calendars, stable event UIDs, feed filtering, date window, RFC escaping/folding, token persistence/rotation, link count, and HTTPS gating.
- Updated README, unreleased changelog, roadmap, task checklist, and architecture document.
- Draft feature PR #3 is open and unmerged, targeting main and stacked on draft governance PR #2.
- Physical Home Assistant and external calendar-client validation have not yet occurred.
- No release or merge was performed.

## Entry template

### YYYY-MM-DD — Short title

- **Context:**
- **Changes:**
- **Evidence / tests:**
- **Outcome:**
- **Remaining limitations:**
- **Next step:**
