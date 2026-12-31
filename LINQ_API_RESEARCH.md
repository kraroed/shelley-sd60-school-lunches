# LINQ Connect API Research Notes

## Purpose and evidence rules

This document records what the integration currently knows about the public LINQ Connect menu endpoint. LINQ's API is not treated as a stable, formally documented public contract. Keep observations, test fixtures, and hypotheses separate.

## Current implementation observations

- The client is implemented in `custom_components/linq_shelley/api.py`.
- The endpoint constant is defined in `custom_components/linq_shelley/const.py`.
- Requests use the public `FamilyMenu` endpoint with `buildingId`, `districtId`, `startDate`, and `endDate` query parameters.
- The request currently sends browser-like `User-Agent`, `Accept`, and `Referer` headers and applies a 20-second timeout.
- The client expects a JSON object containing a list-valued `FamilyMenuSessions` field.
- HTTP errors, non-JSON responses, unexpected response structures, and connection/time-out failures are converted to `LinqError`.
- Parsing recursively examines nested menu structures, normalizes supported date formats, filters meal sessions, and extracts recipe names.
- Menu-group parsing supports the current Shelley High and Hobbs group sensor use cases, including normalization of LINQ's `2nd Line` label.

## Regression coverage

See:
- `tests/test_api.py`
- `tests/test_parser.py`
- `tests/test_calendar.py`

Tests establish behavior for their supplied fixtures. A synthetic fixture does not establish that LINQ currently returns the same shape for every school or date.

## Current evidence limitations

- During the 2026-12-30 audit, the live endpoint request could not be independently retrieved through the available inspection path.
- The current live payload for Hobbs Second Line was therefore not confirmed.
- The latest exact-HEAD CI run confirms automated tests and HACS validation, not live endpoint availability or physical Home Assistant operation.

## Research protocol for future API changes

1. Capture a minimal, sanitized response sample from a real request when possible.
2. Remove student, family, account, or other personal information; avoid committing full raw payloads.
3. Record the date range, school/building identifier, meal selection, observation time, and relevant response keys.
4. Compare observed payloads across schools, meal types, and dates before generalizing.
5. Add a minimized fixture and parser regression test for each newly observed schema.
6. Preserve graceful errors for blocked, malformed, and changed responses.
7. Document uncertainty when live observations are unavailable.

## Open research questions

- Does the current live Hobbs Middle payload include a populated `2nd Line` / `Second Line` group?
- Are response structures consistent across all six schools and both meal types?
- Does LINQ return explicit no-menu days, omit them, or vary by school/meal?
- Are there stable source fields suitable for menu-change detection or nutrition/allergen metadata? Do not expose such features until authoritative fields and semantics are verified.
