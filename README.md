# Shelley SD60 School Lunches

Home Assistant custom integration for the public **LINQ Connect** school meal menus used by Shelley School District 60 in Idaho.

[![Validate](https://github.com/kraroed/shelley-sd60-school-lunches/actions/workflows/test.yml/badge.svg)](https://github.com/kraroed/shelley-sd60-school-lunches/actions/workflows/test.yml)

## Supported schools

- Dean Goodsell Elementary
- Hobbs Middle School
- Riverview Elementary
- Shelley High School
- Stuart Elementary
- Sunrise Elementary

The integration uses the district's public LINQ Connect menu API. No LINQ account, student credentials, or personal information are required.

## Features

- Breakfast or lunch menu selection during setup
- Today's menu sensor for every school
- Tomorrow's menu sensor for every school
- 14-day menu sensor for every school
- Separate breakfast and lunch calendar entities for every school (12 total)
- 18 read-only, token-protected iCalendar feeds: combined, breakfast-only, and lunch-only for each school
- Authenticated options flow to display feed links and rotate/revoke all feed tokens
- Rolling 14-day feeds generated from the existing coordinator data without extra LINQ requests
- Full menu data in entity attributes
- Separate Shelley High School lunch group sensors for Main Menu, Hot n Ready, Grab N Go, and Shared Items
- Separate Hobbs Middle School lunch group sensors for Main Menu, Second Line, and Shared Items
- Automatic polling with a configurable interval
- Separate Home Assistant device for each school
- HACS-compatible repository layout

## Installation with HACS

### Custom repository

1. Open **HACS → Integrations**.
2. Open the three-dot menu and choose **Custom repositories**.
3. Add `https://github.com/kraroed/shelley-sd60-school-lunches`.
4. Select **Integration** as the category.
5. Install **Shelley SD60 School Lunches**.
6. Restart Home Assistant.
7. Go to **Settings → Devices & services → Add Integration**.
8. Search for **Shelley SD60 School Lunches**.
9. Choose **Lunch** or **Breakfast** and the polling interval.

### Manual installation

Copy the `custom_components/linq_shelley` directory into:

```text
/config/custom_components/linq_shelley
```

Restart Home Assistant and add the integration from **Settings → Devices & services**.

## Dashboard example

A simple entities card:

```yaml
type: entities
title: Shelley School Lunch
show_header_toggle: false
entities:
  - entity: sensor.dean_goodsell_elementary_lunch_today
    name: Dean Goodsell
  - entity: sensor.hobbs_middle_school_lunch_today
    name: Hobbs Middle
  - entity: sensor.riverview_elementary_lunch_today
    name: Riverview
  - entity: sensor.shelley_high_school_lunch_today
    name: Shelley High
  - entity: sensor.stuart_elementary_lunch_today
    name: Stuart
  - entity: sensor.sunrise_elementary_lunch_today
    name: Sunrise
```

Entity IDs can vary slightly depending on existing entities and Home Assistant's naming rules; use the entity picker if necessary.

A more complete dashboard example is included in [`examples/lunch-dashboard.yaml`](examples/lunch-dashboard.yaml).

## Sensors and attributes

Each school receives:

- `<School> <Meal> Today` – item count (or `No menu`), with the complete list in the `menu` attribute
- `<School> <Meal> Tomorrow` – item count (or `No menu`), with the complete list in the `menu` attribute
- `<School> <Meal> Menu` – number of days returned, with the full date-to-items mapping in `menu`
- `<School> <Meal> 14 Day Menu` – number of days returned, with the full date-to-items mapping in `menu`
- `<School> Breakfast Calendar` and `<School> Lunch Calendar` – all-day events with stable event UIDs

The Shelley High and Hobbs Middle lunch group sensors also expose date-to-items mappings for their respective menu groups. Daily sensors use Home Assistant's configured timezone when determining the menu date.

## Shareable calendars

The integration publishes 18 read-only iCalendar subscription feeds:

- One combined breakfast-and-lunch feed for each school
- One breakfast-only feed for each school
- One lunch-only feed for each school

The feeds use the same six school coordinators as the sensors. Each school is queried once per polling cycle, and both meal types are parsed from that response. Feed requests do not trigger additional LINQ requests.

### Get the feed links

The integration includes its English Home Assistant runtime translations under `custom_components/linq_shelley/translations/en.json`. These provide the visible options-flow menu labels and the feed-link description on custom installations. A regression test checks that this runtime file stays synchronized with `strings.json`; the corrected packaging was published in prerelease `1.6.0b2` and was physically verified by the user.

1. Open **Settings → Devices & services → Shelley SD60 School Lunches**.
2. Choose **Configure**.
3. Select **Show calendar feed links**.
4. Copy the URL for the school and meal combination you want to share.

The integration generates an independent, unguessable bearer URL for each feed. Anyone who has a URL can read that school's public menu feed. Treat the URLs as shareable secrets.

To revoke every existing feed URL, choose **Configure → Rotate all calendar feed links** and confirm. All 18 old URLs stop working and new URLs are generated.

### External access requirement

To share feeds with people outside your home network, configure a publicly reachable **HTTPS** Home Assistant external URL and ensure your Home Assistant instance is reachable from the internet (for example through a supported secure remote-access setup). If no HTTPS external URL is configured, the options flow shows relative paths and warns that they are not externally shareable yet.

### Calendar clients and update timing

The iCalendar URLs can be subscribed to by calendar clients that support iCalendar URL subscriptions, including Google Calendar, Apple Calendar, and Outlook. Google Calendar URL subscriptions are added from its web interface; the Google Calendar mobile app does not provide the add-by-URL workflow.

Each feed contains the next 14 local calendar days for which LINQ menu data is available. The integration refreshes its source data according to the configured polling interval. Calendar providers decide when they re-fetch subscribed URLs, so changes may take additional time to appear in an external calendar. The integration does not write to Google accounts or require Google OAuth. During the 1.6.0b3 physical validation, the existing Shelley High School subscription in the user's iPhone Calendar did not visibly refresh after Home Assistant was updated and restarted or after the Calendar app's calendar-list pull-down refresh. The subscription was also not listed under **Settings → Apps → Calendar → Calendar Accounts** on that iPhone. Subsequent inspection of the Calendar app's **Calendars** list located **Shelley High School** under the **iCloud** section. The user then opened the calendar's info panel and reported four available controls: change calendar color, toggle event alerts, open subscription details, and unsubscribe. The user then opened subscription details. iOS displayed the subscribed-to Home Assistant feed URL and two toggles, **Remove Alerts** and **Remove Attachments**. The URL contained a private bearer token and was inadvertently pasted into the chat; the secret is intentionally not reproduced in project documentation. Treat that feed token as exposed. The user explicitly authorized rotation of all 18 feed links. The first attempt produced Home Assistant's generic “Unknown error occurred” response and no replacement links were displayed. The user then privately compared the Shelley High School lunch token shown by **Show calendar feed links** with the existing iPhone Calendar subscription and confirmed they were identical. This establishes that this feed's currently displayed token had not changed; it does not independently verify every feed token or persistent storage. Do not retry rotation on 1.6.0b3. The transactional rotation fix is implemented on draft PR #3: replacement tokens are persisted before they replace the active in-memory set, so a failed save leaves existing URLs active. Its implementation commit passed exact-head CI; the version-bumped 1.6.0b4 candidate still requires its own exact-head CI and separate authorization before publication. The exposed token remains compromised until a successful rotation is completed, and a successful all-feed rotation will invalidate all 18 old URLs and require updating subscribers. The subscription details did not establish a refresh interval or explain the stale event description. This is a client-side observation only: the cause and the subscription's actual refresh schedule have not been established. Do not infer that the feed is stale or that the integration failed; verify the fetched feed content independently before changing subscriptions.

Each event has a stable UID based on school, meal, and date, so a menu correction retains the same event identity when a calendar provider refreshes the feed.

### Menu choices in calendar descriptions

For schools with LINQ menu groups, the plain-text event description lists menu choices first in a predictable order: Main Menu, Hot n Ready, Grab N Go, Second Line (when present), and Shared Items last. Items are listed beneath their group, and any ungrouped source items are retained under Other Items. Feeds also include a best-effort HTML `X-ALT-DESC` with bold group headings for calendar clients that support that extension; the standard plain-text `DESCRIPTION` remains available as a fallback. Calendar apps vary in their support for rich descriptions, so bold headings are not guaranteed in every client.

## LINQ configuration

The integration is preconfigured for Shelley School District 60:

- District ID: `bff2ebbd-7278-eb11-a2d4-c8076e69fc1e`
- Six LINQ building IDs are stored in `custom_components/linq_shelley/const.py`.

These identifiers are public menu identifiers, not credentials.

## Development and automated validation

The repository's GitHub Actions workflow runs two independent jobs on pushes and pull requests targeting `main`:

1. **Python compile and tests** – installs Home Assistant and the test tools, compiles the integration, and runs the complete pytest suite.
2. **HACS validation** – checks the repository using the HACS validation action.

Run the same Python checks locally in a Home Assistant-compatible Python environment:

```bash
python -m pip install homeassistant pytest pytest-asyncio
python -m compileall -q custom_components/linq_shelley
python -m pytest -q
```

The tests cover all six district building IDs, LINQ date normalization, breakfast/lunch parsing from one response, menu de-duplication, known menu-group labels, API request parameters, malformed responses, HTTP errors, connection failures, calendar event UIDs, iCalendar serialization and escaping, UTF-8-safe line folding, 18-feed token isolation, and token rotation.

## License

MIT. See [`LICENSE`](LICENSE).

## Disclaimer

This project is an independent community integration and is not affiliated with, endorsed by, or sponsored by LINQ Connect or Shelley School District 60.
