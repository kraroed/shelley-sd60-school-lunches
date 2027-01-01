# Task Checklist

## Completed — merge and physical calendar validation

- [x] Merge native shareable calendar feed implementation and governance documentation into `main` via PR #3.
- [x] Verify PR #3 merged at `0f6af5a9ac27827a95fd0d25555959df173f8918`.
- [x] Close PR #2 as superseded; its governance documentation is included in PR #3.
- [x] Confirm exact-head workflow [52922110504](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52922110504) passed Python compilation, full pytest, and HACS validation on the merged feature head.
- [x] User installed prerelease 1.6.0b4 and restarted Home Assistant.
- [x] User completed the authorized all-18 feed rotation flow; Home Assistant displayed 18 replacement links.
- [x] User replaced the sole active Shelley High School Apple Calendar subscription with the new feed.
- [x] Physically validate grouped menu ordering and readable plain-text descriptions in Apple Calendar.
- [x] Record Apple Calendar's lack of bold HTML heading rendering as a client limitation, not a blocker.

## Stable 1.6.0 release and installation

- [x] Update manifest version to stable `1.6.0`.
- [x] Add stable 1.6.0 changelog entry describing the merged feature set and physical validation.
- [x] Reconcile current status, checklist, and development log after merge.
- [x] Pass exact-head Python compilation and full pytest suite on the final stable 1.6.0 candidate.
- [x] Pass exact-head HACS validation on the final stable 1.6.0 candidate.
- [x] Create temporary branch `release/1.6.0` pointing to the exact CI-tested candidate commit `12b96964a826f31166006a742a98cec71e3013ad`.
- [x] Publish GitHub tag/release `1.6.0` with target `release/1.6.0`.
- [x] Verify stable release is published and not marked prerelease.
- [x] User confirms HACS shows installed version 1.6.0.
- [x] User confirms Home Assistant was restarted after installing stable 1.6.0.
- [x] User confirms Shelley entities and functionality work after the stable installation.
- [ ] Investigate why no corresponding entry is visible in Settings → Devices & services → Integrations. This is an unresolved UI/discovery discrepancy, not a reported functional failure. Do not remove, reload, or reinstall the working integration as a diagnostic shortcut.

## Future validation — do not block stable release

- [ ] When a real menu correction naturally occurs, verify coordinator data updates, feed DESCRIPTION changes, event UID remains stable, and Apple Calendar eventually refreshes the existing event without duplication. Do not modify live school menu data to manufacture a correction.
- [ ] Test other feed variants or calendar clients only if useful; the user reported no other active subscribers.
- [ ] Keep direct Google Calendar API synchronization deferred unless separately approved.

## Security notes

- [x] Treat the previously exposed bearer URL as compromised; never reproduce it in chat, docs, logs, release notes, or PRs.
- [x] Treat pre-rotation feed URLs as revoked based on the successful Home Assistant rotation UI and replacement subscription. Do not claim independent negative HTTP checks for every old URL.
- [x] Do not request or display current calendar feed URLs or bearer tokens during post-release verification.
