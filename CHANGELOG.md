# Changelog

## Unreleased

- No unreleased changes recorded.

## 1.6.0 - 2026-12-31 (published stable release)

- Add breakfast and lunch calendar entities for all six schools while preserving existing configured-meal entity IDs and sensor behavior.
- Add 18 independently tokenized, read-only iCalendar feeds: combined, breakfast-only, and lunch-only for each school.
- Add authenticated feed-link display and transactional all-feed token rotation; require HTTPS for externally shareable URLs.
- Use stable event UIDs and source-change revision timestamps; serialize RFC 5545 events with safe escaping and UTF-8-aware folding.
- Group menu choices before their items, keep Shared Items last, retain ungrouped items, and provide plain-text descriptions with a best-effort HTML alternative.
- Include Home Assistant runtime English translations and regression coverage for translation parity and failed token-save rollback.

**Release and validation:** Stable release [1.6.0](https://github.com/kraroed/shelley-sd60-school-lunches/releases/tag/1.6.0) was published on 2026-12-31, targeting temporary branch `release/1.6.0` at exact candidate commit `12b96964a826f31166006a742a98cec71e3013ad`. The release is neither draft nor prerelease. Exact-head workflow [52923004220](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52923004220) passed Python compilation, the full pytest suite, and HACS validation. After installing stable 1.6.0 and restarting Home Assistant, the user confirmed Shelley entities and functionality work. The user cannot find a corresponding entry in Settings → Devices & services → Integrations; device information reached through an entity identifies the provider as “School Menu” by “LINQ Connect” and the device as “Shelley SD60 School Lunches.” Track this as an unresolved integration-list visibility discrepancy, not a reported functional failure. Do not remove, reload, or reinstall the working integration as a diagnostic shortcut. Earlier prerelease physical validation confirmed the all-feed rotation UI and replacement Shelley High School Apple Calendar subscription. Apple Calendar does not render optional bold HTML headings; plain-text grouping is readable and accepted. Menu-correction propagation remains a future natural-change validation. Do not expose feed URLs or bearer tokens.

## 1.6.0b4 - 2026-12-31 (published prerelease)

- Make all-feed token rotation transactional: persist the complete replacement token set before switching the active in-memory tokens, so a storage failure does not revoke currently active links.
- Add a regression test proving that a failed token save leaves the existing active tokens unchanged.

**Release and validation:** Published prerelease `1.6.0b4` targets temporary branch `release/1.6.0b4` at exact commit `ffece4a63cfa7f06778d15230783fecf80bd50e1`. Exact-head workflow [52916833862](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52916833862) passed Python compilation, the full pytest suite, and HACS validation. User installed the prerelease and restarted Home Assistant. The user then submitted the authorized rotation; Home Assistant displayed all 18 replacement feed links. The user removed the old Shelley High School subscription from iPhone Apple Calendar and successfully added the replacement link. The menu appears in the intended grouped order and reads adequately. Apple Calendar does not render the optional bold HTML headings; the plain-text fallback is accepted. Treat old feed URLs as revoked; direct negative testing of each old URL was not performed. No bearer URL or token is reproduced here.

## 1.6.0b3 - 2026-12-30 (published prerelease)

- Improve grouped menu descriptions in shareable calendar feeds: list Main Menu, Hot n Ready, Grab N Go, and Second Line choices before their items; keep Shared Items last; retain ungrouped source items under Other Items.
- Add a best-effort HTML `X-ALT-DESC` with bold group headings for supporting calendar clients while preserving the standard plain-text `DESCRIPTION` fallback.
- Preserve the existing 18 feed URLs and tokens; this change does not rotate or revoke them.

**Validation:** The published tag and release target commit `3cc03ce2ce1467b7ffa8b6226e65124d10685a9f`; exact-head workflow [52908395761](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52908395761) passed HACS validation, Python compilation, and the full pytest suite. The user has installed 1.6.0b3 in Home Assistant and restarted. The existing Shelley High School iPhone Calendar subscription did not visibly refresh after a calendar-list pull-down refresh. It is listed under the **iCloud** section in the Calendar app's Calendars list; its info panel provides color, event-alert, subscription-details, and unsubscribe controls. Subscription Details showed the Home Assistant feed URL and the **Remove Alerts** and **Remove Attachments** toggles. The bearer URL was inadvertently exposed in chat and is treated as compromised. The user authorized rotation of all 18 links and attempted it on 1.6.0b3; Home Assistant displayed “Unknown error occurred” and no replacement links. A private comparison later confirmed that the Shelley High School lunch token currently shown by the integration was identical to the existing iPhone subscription token. This verifies that this one feed's displayed token had not changed, but does not independently establish all 18 token values or storage state. No successful rotation has been confirmed. Do not retry on 1.6.0b3. A transactional persistence-before-activation fix and regression test are now in Unreleased and require exact-head CI before release. Physical verification of grouped ordering, Shared Items placement, and bold-heading rendering remains pending. Only one feed was previously physically opened over cellular data.

## 1.6.0b2 - 2026-12-30 (opt-in prerelease candidate)

- Correct Home Assistant custom-integration runtime translations by including `translations/en.json`, restoring Configure menu labels and the feed-link description on affected custom installations.
- Add a regression test requiring the runtime English translation file to remain in parity with `strings.json`.
- Retain the 1.6.0b1 calendar-feed functionality: 12 meal calendars and 18 independently tokenized iCalendar feeds.

**Validation:** Exact-head workflow [52890047141](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52890047141) passed on translation-fix feature head `3e62ba39faf148f2f0c16cd54417c550e3e4b0cf`. The version-bumped candidate passed its own exact-head CI run [52890509112](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52890509112): Python compilation, full pytest suite, and HACS validation all passed. Physical iPhone options-flow verification, external HTTPS reachability, and calendar subscriptions remain outstanding. This candidate is not published; do not create a tag or GitHub release until explicitly authorized.

## 1.6.0b1 - 2026-12-30 (prerelease)

- Add breakfast and lunch calendar entities for every school while preserving existing configured-meal entity IDs.
- Parse both meals from each school's existing LINQ response, without additional polling requests.
- Add 18 read-only token-protected iCalendar feeds (combined, breakfast-only, and lunch-only for each school), with a rolling 14-day window.
- Add authenticated options-flow access to feed URLs and all-feed token rotation.
- Add stable event UIDs and RFC 5545 serialization, escaping, and UTF-8-safe line folding.
- Preserve the existing `linq_shelley` integration domain and existing configured-meal sensor contract.

**Prerelease validation status:** Automated Python compilation, the full pytest suite, and HACS validation must pass on the exact tagged commit. Physical Home Assistant installation, public HTTPS reachability, and Google/Apple calendar subscription behavior remain to be validated. This prerelease is intended for opt-in testing and is not a stable release.

## 1.5.3 - 2026-11-12

- Validate the LINQ FamilyMenuSessions response before parsing it, with clearer handling of unexpected response shapes.
- Add regression tests for date parsing, meal filtering, menu-group normalization, all six school identifiers, API request behavior, and API failure cases.
- Add calendar entity regression tests for event dates and metadata.
- Run Python compilation, pytest, and HACS validation in separate GitHub Actions jobs.
- Correct README documentation for sensor states, attributes, and CI checks.

## 1.5.0 - 2026-10-27

- Recognize LINQ's "2nd Line" label as the Hobbs Middle School "Second Line" sensor group.

## 1.4.9 - 2026-10-27

- Added separate Hobbs Middle School lunch sensors for Main Menu, Second Line, and Shared Items.

## 1.4.8 - 2026-10-27

- Separate Shelley High School lunch into Main Menu, Hot n Ready, Grab N Go, and Shared Items sensors while preserving existing combined-menu sensors.

## 1.4.7 - 2026-10-27

- Add a concise summary of all LINQ menu group names and IDs found in the response, so users do not need to search through individual nested debug lines.

## 1.4.6 - 2026-10-27

- Added targeted debug logging for LINQ menu-group labels and object keys to diagnose why menu-group names are missing.

## 1.4.5 - 2026-10-27

- Expanded LINQ menu diagnostics to log nested object keys and list lengths even when group labels use unexpected field names.

## 1.4.4 - 2026-10-27

- Added targeted debug logging for LINQ menu-group labels and object keys, including null values, to diagnose why menu-group names are missing.

## 1.4.3 - 2026-10-27

- Prevented long lunch lists from exceeding Home Assistant's 255-character state limit; the Today and Tomorrow sensors now show an item count while keeping the complete menu in attributes.
- Use Home Assistant's configured timezone for menu date selection and date attributes.

## 1.4.2 - 2026-10-27

- Fixed LINQ menu parsing for alternate/nested response structures.
- Added normalization for common LINQ date formats.
- Added debug logging for matched serving sessions and parsed menu days.
- Preserved existing configuration entry and entity IDs.

## 1.4.1 - 2026-10-26

- Added browser-like request headers for LINQ Connect, which may block requests without them.
- Improved API error reporting so HTTP blocks and unexpected/non-JSON responses are visible in Home Assistant logs.

## 1.4.0 - 2026-10-26

- Renamed the project branding to **Shelley School District 60 School Lunches**.
- Updated README, HACS metadata, and GitHub links for `shelley-sd60-school-lunches`.
- Kept the Home Assistant integration domain `linq_shelley` unchanged to preserve configuration compatibility.

## 1.3.0 - 2026-10-26

- Prepared repository for HACS/custom-repository installation.
- Added complete README with installation, configuration, entities, and dashboard documentation.
- Added a ready-to-use Lovelace dashboard example.
- Added changelog, MIT license, issue templates, and repository metadata.
- Removed generated Python cache files from the distribution.

## 1.2.0

- Added calendar entities.
- Added 14-day menu sensors.
- Added direct Today and Tomorrow menu states.
- Added all six Shelley District 60 LINQ schools.

## 1.1.0

- Added all six Shelley LINQ building IDs.

## 1.0.0

- Initial Shelley LINQ Connect integration.
