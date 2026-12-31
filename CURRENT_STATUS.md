# Current Status

## Active status — stable 1.6.0 release candidate

- Repository: `kraroed/shelley-sd60-school-lunches`; default branch: `main`.
- Native shareable school meal calendar feeds and the current governance documentation are merged into `main` through PR #3.
- Merge commit: `0f6af5a9ac27827a95fd0d25555959df173f8918`.
- PR #3 is merged. PR #2 was closed as superseded because its governance documents were included in PR #3.
- Integration manifest is being prepared as stable version `1.6.0`; the release has not yet been tagged or published.
- The exact-head workflow [52922110504](https://github.com/kraroed/shelley-sd60-school-lunches/actions/runs/52922110504) passed Python compilation, the full pytest suite, and HACS validation on the merged feature head before stable release metadata was updated. A fresh exact-head run is required for the final 1.6.0 candidate.
- Prerelease `1.6.0b4` is installed on the user's Home Assistant instance. The user physically confirmed that the new Shelley High School Apple Calendar subscription works, the menu appears in the intended grouped order, and the plain-text description reads adequately.
- The Home Assistant UI displayed all 18 replacement feed links after the authorized rotation. The user replaced the only active Shelley High School Apple Calendar subscription. Do not reproduce any feed URLs or tokens. The previous exposed bearer URL remains treated as compromised.
- Apple Calendar does not render the optional bold HTML headings. This is a client limitation; the plain-text grouped description is readable and accepted.
- Menu-correction propagation through Home Assistant and Apple Calendar is pending a natural correction. Do not alter live school menu data to force a test; this is a future validation, not a stable-release blocker.
- The remaining 17 feed variants have not been individually tested; no other active subscribers were reported. Testing them is optional unless a new issue arises.
- Direct Google Calendar API synchronization remains out of scope for phase one.

## Release next steps

1. Complete exact-head Python compilation, full pytest, and HACS validation on the final `main` candidate.
2. Create temporary branch `release/1.6.0` at the exact CI-tested candidate commit.
3. Create and verify the stable GitHub Release/tag `1.6.0`, with release target `release/1.6.0`.
4. Confirm the published release is not marked prerelease.
5. User installs stable 1.6.0 and confirms Home Assistant restart and integration operation.

_Last reconciled: 2026-12-31_
