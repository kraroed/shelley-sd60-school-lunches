# Current Status

## Active status — 1.6.0b4 installed; feed rotation and Apple Calendar replacement validated

- Repository: `kraroed/shelley-sd60-school-lunches`; active feature branch: `feature/native-shareable-calendar-feeds`, HEAD `f7019209938936686d8bdbdc9977a45e0a125a92`.
- Latest exact-head workflow [52921360723](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52921360723) completed successfully on that HEAD: Python compilation/full pytest and HACS validation both passed.
- Published prerelease `1.6.0b4` is installed in Home Assistant. Release target is `release/1.6.0b4`, which points to exact candidate commit `ffece4a63cfa7f06778d15230783fecf80bd50e1`; its exact-head workflow [52916833862](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52916833862) passed.
- User submitted the authorized all-18 feed rotation in 1.6.0b4; Home Assistant returned to the feed-link page and displayed all 18 replacement feeds. Treat all pre-rotation URLs as revoked. The old URLs were not independently probed for negative responses.
- User confirmed Shelley High School was the only active subscription. They removed the old subscription from iPhone Apple Calendar and successfully added the replacement feed.
- Physical Apple Calendar validation: the menu appears in the intended grouped order and reads adequately. Apple Calendar does not render the optional bold HTML headings; the plain-text DESCRIPTION fallback is clear and acceptable.
- Menu-correction propagation through Home Assistant and the external calendar-provider refresh cycle is **pending a natural correction**. No suitable upcoming correction is known. Do not alter live school menu data to manufacture a test.
- Testing the other 17 feed variants remains optional and has not been performed; the user reported no other active subscribers.
- The previously exposed bearer URL remains a security incident; never reproduce it in chat, logs, docs, or links. No feed URLs or tokens are recorded here.
- PR #2 and PR #3 remain open, draft, unmerged, targeting `main`. No merge or stable release is authorized.

_Last reconciled: 2026-12-31_

## Latest physical feed validation — 2026-12-30

- User installed and restarted published prerelease `1.6.0b2`.
- User confirmed both Configure option labels are readable and the Show calendar feed links option displays all 18 URLs. No URLs were shared in chat.
- User confirmed the Home Assistant external URL uses HTTPS.
- User opened one feed over cellular data with Wi-Fi disabled and saw actual all-day lunch events in Safari, confirming external reachability and populated iCalendar content for that feed.
- User added the Shelley High School feed to a calendar app. The rendered event showed the complete menu items and the LINQ choice groups (Main Menu, Hot n Ready, Grab N Go, Shared Items), but displayed a flat item list before the group summary. This prompted the approved grouped-description improvement.
- Only one feed has been physically tested. The remaining 17 feeds have not been individually tested. Calendar-client refresh behavior and rich-text rendering remain to be checked.
- All existing feed URLs/tokens remain unchanged; no rotation or revocation occurred.

## Repository baseline

- Repository: [kraroed/shelley-sd60-school-lunches](https://github.com/kraroed/shelley-sd60-school-lunches)
- Default branch: `main`
- Baseline `main` HEAD: `8e5e1d8cdcf61f2ea517aed294b4f2a8a99f0f14`
- Integration domain: `linq_shelley`
- Stable installed baseline: `1.5.3`
- Installed prerelease on the user's Home Assistant instance: `1.6.0b2`.
- Published and installed opt-in prerelease: `1.6.0b2`.
- Baseline exact-head CI run [43380365006](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/43380365006) passed Python compile/tests and HACS validation.
- Open issues: two issues are present; neither blocks the approved calendar-feed prerelease work.
- Draft PR #2 and draft PR #3 remain open and unmerged.

## Latest grouped-description implementation validation — 2026-12-31

- Grouped menu descriptions are implemented on PR #3 head `86f235ab2c353b18e3fb7763680c1599d87084fb`.
- Exact-head workflow [52905218482](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52905218482) passed: HACS validation, Python compilation, and full test suite.
- PR #3 remains open, draft, unmerged. The implementation is not included in the installed `1.6.0b2` release; no newer prerelease has been authorized or published.
- Physical rich-text/bold-heading rendering remains unverified. The plain-text grouped ordering remains the compatibility fallback.

## Active work — native shareable calendar feeds

- Approved design: `CALENDAR_FEED_ARCHITECTURE.md`.
- Feature branch: `feature/native-shareable-calendar-feeds`.
- Feature PR: [#3 — Add native shareable school meal calendar feeds](https://github.com/kraroed/shelley-sd60-school-lunches/pull/3), open, draft, unmerged, targeting `main`.
- Governance PR: [#2 — Add project governance and continuity documentation](https://github.com/kraroed/shelley-sd60-school-lunches/pull/2), open, draft, unmerged.
- Opt-in prerelease `1.6.0b2` is installed; the missing-runtime-translations defect from `1.6.0b1` was fixed and physically verified.
- Prerelease `1.6.0b2` is published and installed. User has now approved grouped calendar-description formatting work on this same draft PR.
- Exact prerelease candidate commit `3076b7ca5018a6a5c47757648dc3e05e838986a7` passed exact-head workflow [52882446777](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52882446777): Python compilation, full pytest suite, and HACS validation all passed. Previous exact-head workflow [52880065975](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52880065975) passed Python compilation/tests and HACS validation on the prior feature head `40010c4b0de26fd56efebee63ff6c6486edcbeb7`.
- Earlier exact-head workflow [52879688208](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52879688208) passed all jobs on `659ed95f3966f07f20f974aca1692fa80eb19d06`.

## Physical Home Assistant troubleshooting — options-flow translations

- User confirmed that the two Configure menu rows appeared blank and the feed-link screen showed only the Done checkbox, with no URLs.
- Root cause found in repository packaging: the custom integration had `strings.json` but no `translations/en.json`. Home Assistant's custom-integration runtime reads compiled files from `translations/`; it does not load `strings.json` directly.
- Added `custom_components/linq_shelley/translations/en.json` with the complete existing config/options translations and added a regression test requiring it to match `strings.json`.
- Fix commits: runtime translation file `5076d51b2f305706f6c8b885e511fafcc11faef9`; parity test `a7fff33c601204a911ca77c57d1c5914d2810a63`.
- Exact-head workflow [52890047141](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52890047141) completed successfully for feature head `3e62ba39faf148f2f0c16cd54417c550e3e4b0cf`: Python compile/tests and HACS validation both passed.
- Final corrected candidate `1.6.0b2` is prepared at `9a7c15404bb138757ade3ba97e7d98a30030a22d`. Exact-head workflow [52890509112](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52890509112) completed successfully: Python compilation, full pytest suite, and HACS validation all passed.
- The user published and installed prerelease `1.6.0b2`; the translation fix is physically confirmed.
- No feed tokens were rotated, revoked, or displayed in chat. Both draft PRs remain open, draft, and unmerged.


- Each school coordinator parses Breakfast and Lunch from one existing LINQ request per polling cycle.
- Legacy configured-meal sensor data and existing configured-meal calendar unique IDs are preserved.
- Six complementary meal calendars have been added, for 12 meal-specific calendars total.
- Eighteen read-only iCalendar feeds are implemented: combined, breakfast-only, and lunch-only for each of six schools.
- Feeds use stable school/meal/date UIDs, all-day events, RFC 5545 escaping and UTF-8-safe line folding, and a rolling 14-local-calendar-day window.
- Eighteen independent bearer tokens are stored using Home Assistant private storage. The authenticated options flow displays links and can rotate all tokens.
- Public feed requests require a configured HTTPS external URL. Unknown tokens return 404; feeds without an initial source snapshot return 503; stale last-known data is served with a stale-data response header.

## Remaining validation and limitations

- Exact-head CI for the published `1.6.0b2` release commit passed (workflow `52890509112`).
- Physical installation/update of `1.6.0b2` occurred and the user confirmed the Configure labels and all 18 feed links.
- Existing entity IDs and the 12 calendar entities still require physical HA verification.
- Public HTTPS reachability and external access must be tested.
- Google Calendar web subscription and Apple Calendar subscription must be tested using clients without Home Assistant access.
- Menu correction behavior, stable UID updates, token rotation/revocation, and stale-data behavior require physical end-to-end validation.
- External calendar providers control their own URL refresh cadence; updates may be delayed.
- A live LINQ API payload was not independently verified during the earlier audit. CI fixtures do not establish live data completeness.
- This is an opt-in prerelease candidate, not a stable release. Direct Google Calendar API synchronization remains deferred.

## Next actions

1. Physically verify rich-description rendering of grouped headings in the user's calendar client after a separately authorized prerelease is prepared, published, and installed.
3. After authorization and installation, verify the Configure labels and all 18 feed links on the user's iPhone without rotating tokens.
4. Continue public HTTPS reachability and Google Calendar / Apple Calendar subscription validation.
5. Do not merge either draft PR or publish a stable release without separate explicit authorization.
