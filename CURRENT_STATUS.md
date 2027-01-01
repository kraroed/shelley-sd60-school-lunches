# Current Status

## Active status — stable 1.6.0 published and installed

- Repository: `kraroed/shelley-sd60-school-lunches`; default branch: `main`.
- Stable release **1.6.0** is published at https://github.com/kraroed/shelley-sd60-school-lunches/releases/tag/1.6.0. It is not a draft or prerelease; the GitHub Release target is `release/1.6.0`.
- Release candidate commit: `12b96964a826f31166006a742a98cec71e3013ad`. Both `main` and temporary branch `release/1.6.0` were verified at this exact commit when the release was published.
- Exact-head workflow [52923004220](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52923004220) passed on the release candidate. Python compilation, the full pytest suite, and HACS validation all passed.
- The integration manifest declares stable version `1.6.0`.
- **Physical Home Assistant verification (user-confirmed, 2026-12-31):** HACS reports installed version 1.6.0; the user restarted Home Assistant; the user reports that Shelley functionality and entities work.
- **Integration-list visibility discrepancy (unresolved):** The user cannot find a corresponding entry in Settings → Devices & services → Integrations. Opening a Shelley entity and its device information identifies the provider as “School Menu” by “LINQ Connect” and the device as “Shelley SD60 School Lunches.” This discrepancy does not negate the user's confirmation that the integration's functionality works. Do not remove, reload, or reinstall the working integration as a diagnostic shortcut. Investigate separately only if useful and with a safe, non-disruptive method.
- Previously validated on prerelease 1.6.0b4: all-18 feed rotation UI, replacement of the active Shelley High School Apple Calendar subscription, and grouped menu readability. Apple Calendar does not render optional bold HTML headings; the plain-text grouped description is readable and accepted.
- Menu-correction propagation through Home Assistant and Apple Calendar remains pending a natural correction. Do not alter live school menu data to force the test; this is future validation, not a release blocker.
- The remaining 17 feed variants have not been individually tested; no other active subscribers were reported. Testing them is optional unless a new issue arises.
- Direct Google Calendar API synchronization remains out of scope for phase one.
- Never reproduce calendar feed URLs or bearer tokens. The previously exposed bearer URL remains treated as compromised; all-feed rotation was completed and the replacement Shelley High School subscription was physically validated.

## Remaining follow-up

1. Keep the integration in its current working state; do not remove, reload, or reinstall it solely because it is absent from the installed integrations list.
2. If investigating the visibility discrepancy, first gather non-sensitive Home Assistant evidence that does not interrupt the working entities. Record the exact observed UI labels and distinguish observation from explanation.
3. When a real menu correction naturally occurs, verify coordinator data updates, feed DESCRIPTION changes, stable event UID, and eventual Apple Calendar refresh without duplication. Do not manufacture a correction.
4. Continue optional calendar-client/feed-variant checks only when useful or when a new issue arises.

## Release evidence

- Published stable release: [1.6.0](https://github.com/kraroed/shelley-sd60-school-lunches/releases/tag/1.6.0); published 2026-12-31; `draft=false`, `prerelease=false`, target `release/1.6.0`.
- Exact candidate: `12b96964a826f31166006a742a98cec71e3013ad`.
- Exact-head CI: [52923004220](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52923004220) — HACS validation passed; Python compilation and full pytest passed.
- The current `main` documentation reconciliation is subsequent to the release candidate and does not change the tagged release.

_Last reconciled: 2026-12-31_
