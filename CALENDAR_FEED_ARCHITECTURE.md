# Native Shareable Calendar Feed Architecture

Status: Approved for phase-one implementation on 2026-12-30.

## User-visible result

The integration exposes 18 independently subscribable read-only iCalendar feeds:

- Six combined feeds (breakfast and lunch) — one per school.
- Six breakfast-only feeds — one per school.
- Six lunch-only feeds — one per school.

Each feed covers the rolling 14-day window beginning on the current Home Assistant local date, limited to dates for which LINQ provides menu data. The feed is generated on request from the latest coordinator snapshot; it does not maintain a separate event database.

## Runtime data path

1. The existing single district config entry remains the source of configuration and continues to select which meal drives the legacy sensor set.
2. Each of the six existing school coordinators makes its existing LINQ request once per polling cycle.
3. Parse both Breakfast and Lunch from that same payload. Keep the coordinator's legacy `data` and `menu_groups` properties aligned with the configured meal so existing sensors retain their current behavior.
4. Add the complementary meal calendar entity for each school. Preserve the existing configured-meal calendar unique IDs; add stable new unique IDs for the complementary meal.
5. The feed endpoint reads the same in-memory dual-meal coordinator data and renders combined or filtered feeds on demand.

No extra LINQ requests are introduced by the feed endpoint or by calendar subscribers.

## Feed URL and access model

- Register one read-only Home Assistant HTTP view with authentication disabled only because external calendar clients cannot provide a Home Assistant login.
- Require an unguessable, per-feed bearer token in every request. A token grants read-only access to exactly one feed.
- Generate tokens with a cryptographically secure random generator and persist them using Home Assistant's `Store` helper with private file permissions.
- Never accept a school or meal selector from the request independently of the token mapping. The token itself selects exactly one fixed feed definition.
- Invalid or revoked tokens return 404 and reveal no feed metadata.
- Support rotating all feed tokens through the integration options flow; old URLs stop working after rotation.
- Never expose Home Assistant access tokens or other credentials.
- Display feed links only in an authenticated administrator-facing options-flow screen, not as sensor attributes or recorder-persisted states.
- Use `hass.config.external_url` when configured. The endpoint returns HTTP 503 unless an HTTPS external URL is configured. If no external HTTPS URL is configured, the options flow shows relative feed paths and explains that external HTTPS reachability must be configured before sharing.

The feed is intended for public school-menu information. Nevertheless, bearer URLs are secrets: anyone who receives one can read that feed. HTTPS is required when sharing outside the local network. A configured HTTPS URL alone does not prove that the host is publicly reachable; external reachability is a physical acceptance test.

## iCalendar serialization

- Emit RFC 5545 `VCALENDAR` and all-day `VEVENT` entries.
- Use stable event UIDs derived from school ID, meal, and menu date. The UID remains unchanged when menu text is corrected.
- Set `DTSTAMP` and `LAST-MODIFIED` from the last successful source update that actually changed parsed menu content, not from every feed request. This keeps event revision metadata stable between unchanged polling cycles and gives subscribers a meaningful revision timestamp.
- Combined feeds include breakfast and lunch events; filtered feeds include only the selected meal.
- Include the school name in the location and a clear meal label in the summary.
- Include all available menu items in the description.
- When LINQ menu groups are available, list named choices first in this order: Main Menu, Hot n Ready, Grab N Go, Second Line (if present), then Shared Items. List each group's items beneath its heading; retain any source items not represented in a group under Other Items.
- Keep the RFC 5545 `DESCRIPTION` plain-text and add a best-effort HTML `X-ALT-DESC;FMTTYPE=text/html` with bold headings. Clients that ignore this non-standard extension still receive the complete ordered plain-text description; rich formatting is not guaranteed across providers. Physical iPhone testing confirms Apple Calendar displays the grouped plain-text menu in the intended order and reads adequately, but does not render the optional bold HTML headings. Treat the HTML alternative as best-effort only.
- Escape backslashes, commas, semicolons, and line breaks; fold content lines at the RFC 5545 octet limit without splitting UTF-8 characters.
- Set `DTSTART;VALUE=DATE` to the menu date and `DTEND;VALUE=DATE` to the exclusive next date, as required for all-day events.
- Return `Content-Type: text/calendar; charset=utf-8` and a short cache lifetime.
- Empty/missing menu data must not be represented as an invented menu event. The endpoint must not turn a LINQ failure into a new empty snapshot; it serves the coordinator's last known data only while Home Assistant retains that snapshot and marks stale data in a response header.

## Compatibility

- Keep the integration domain `linq_shelley`, the single district config entry, the meal selection, and polling interval.
- Preserve all existing sensor unique IDs and existing configured-meal calendar unique IDs.
- Add only the six complementary meal calendar entities.
- Do not migrate or rename existing entities.
- Do not change existing menu group sensor behavior.
- No new external Python dependency is required.

## Automated testing gates

Automated tests must cover:

- Parsing both meals from one payload and preserving legacy selected-meal data.
- One LINQ request per school update cycle.
- Both meal calendar entities and unchanged existing unique IDs.
- Stable event UIDs across menu corrections.
- All 18 token/feed mappings and one-token/one-feed isolation.
- Unknown, malformed, and rotated tokens.
- RFC 5545 escaping, UTF-8-safe line folding, all-day date boundaries, and content type.
- Combined, breakfast-only, and lunch-only filtering.
- Rolling 14-day window, missing days, empty menus, and last-known-data behavior.
- Options-flow display and token rotation.

## Physical Home Assistant acceptance required before release

- Install/update the integration on the user's Home Assistant instance.
- Confirm existing entities remain and six complementary calendars appear.
- Open the options flow and copy feed URLs.
- Confirm HTTPS access from outside the home network.
- Subscribe to at least one feed in Google Calendar and Apple Calendar using clients/accounts without Home Assistant access.
- Confirm a later menu correction updates the existing event and does not duplicate it.
- Confirm token rotation revokes the old URL.
- Verify stale data is served and clearly marked after a temporary LINQ failure.

## Explicitly deferred

Direct Google Calendar API synchronization is not part of phase one. It remains a possible future optional feature requiring explicit Google OAuth authorization, token refresh/storage, scopes, quotas, sharing semantics, and separate testing.
