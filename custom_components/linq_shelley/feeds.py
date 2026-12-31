from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
import hashlib
import html
import secrets
from typing import Any
from urllib.parse import quote, urlsplit

from aiohttp import web
from homeassistant.components.http import HomeAssistantView
from homeassistant.core import HomeAssistant
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from .const import DOMAIN, MEAL_BREAKFAST, MEAL_LUNCH, SCHOOLS

STORAGE_VERSION = 1
STORAGE_KEY = f"{DOMAIN}_calendar_feed_tokens"
FEED_TYPES = ("combined", "breakfast", "lunch")
FEED_MEALS = {
    "combined": (MEAL_BREAKFAST, MEAL_LUNCH),
    "breakfast": (MEAL_BREAKFAST,),
    "lunch": (MEAL_LUNCH,),
}


def feed_id(school_id: str, feed_type: str) -> str:
    """Return the stable internal identifier for a school feed."""
    return f"{school_id}:{feed_type}"


def escape_ical_text(value: str) -> str:
    """Escape a TEXT value according to RFC 5545."""
    return (
        value.replace("\\", "\\\\")
        .replace("\r\n", "\n")
        .replace("\r", "\n")
        .replace("\n", "\\n")
        .replace(";", "\\;")
        .replace(",", "\\,")
    )


def fold_ical_line(line: str, limit: int = 75) -> str:
    """Fold a content line at the RFC 5545 octet limit without splitting UTF-8."""
    chunks: list[str] = []
    current = ""
    current_bytes = 0
    for character in line:
        char_bytes = len(character.encode("utf-8"))
        if current and current_bytes + char_bytes > limit:
            chunks.append(current)
            current = " " + character
            current_bytes = 1 + char_bytes
        else:
            current += character
            current_bytes += char_bytes
    chunks.append(current)
    return "\r\n".join(chunks)


def serialize_calendar(
    calendar_name: str,
    school_id: str,
    school_name: str,
    feed_type: str,
    menus: dict[str, dict[str, list[str]]],
    menu_groups: dict[str, dict[str, dict[str, list[str]]]] | None = None,
    *,
    today: date | None = None,
    now: datetime | None = None,
) -> str:
    """Serialize one school's filtered menu snapshot as an RFC 5545 calendar."""
    start_date = today or dt_util.now().date()
    timestamp = now or datetime.now(timezone.utc)
    stamp = timestamp.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    end_date = start_date + timedelta(days=14)
    selected_meals = FEED_MEALS[feed_type]
    lines = [
        "BEGIN:VCALENDAR",
        "PRODID:-//Shelley SD60 School Lunches//Calendar Feeds//EN",
        "VERSION:2.0",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{escape_ical_text(calendar_name)}",
    ]

    events: list[tuple[date, str, list[str], dict[str, list[str]]]] = []
    for meal in selected_meals:
        meal_menu = menus.get(meal, {})
        for day_key, items in meal_menu.items():
            try:
                event_date = date.fromisoformat(day_key)
            except (TypeError, ValueError):
                continue
            if start_date <= event_date < end_date and items:
                groups = (menu_groups or {}).get(meal, {}).get(day_key, {})
                events.append((event_date, meal, items, groups))

    for event_date, meal, items, groups in sorted(events, key=lambda event: (event[0], event[1])):
        summary = f"{meal}: {items[0]}"
        description, html_description = _format_menu_description(items, groups)
        uid = f"{school_id}-{meal.lower()}-{event_date:%Y%m%d}@linq-shelley"
        event_lines = [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{stamp}",
            f"LAST-MODIFIED:{stamp}",
            f"DTSTART;VALUE=DATE:{event_date:%Y%m%d}",
            f"DTEND;VALUE=DATE:{event_date + timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{escape_ical_text(summary)}",
            f"DESCRIPTION:{escape_ical_text(description)}",
        ]
        if html_description is not None:
            # Best-effort rich description for clients that support X-ALT-DESC.
            # Keep DESCRIPTION as the standards-based plain-text fallback.
            event_lines.append(
                f"X-ALT-DESC;FMTTYPE=text/html:{escape_ical_text(html_description)}"
            )
        event_lines.extend(
            [
                f"LOCATION:{escape_ical_text(school_name)}",
                "END:VEVENT",
            ]
        )
        lines.extend(event_lines)

    lines.append("END:VCALENDAR")
    return "\r\n".join(fold_ical_line(line) for line in lines) + "\r\n"


def _format_menu_description(
    items: list[str], groups: dict[str, list[str]]
) -> tuple[str, str | None]:
    """Format grouped choices first, keeping shared items last and all items visible."""
    available_groups = {
        name: list(dict.fromkeys(item for item in group_items if item))
        for name, group_items in groups.items()
        if isinstance(group_items, list) and group_items
    }
    available_groups = {name: values for name, values in available_groups.items() if values}
    if not available_groups:
        return "\n".join(items), None

    preferred_order = ("Main Menu", "Hot n Ready", "Grab N Go", "Second Line")
    ordered_names = [name for name in preferred_order if name in available_groups]
    ordered_names.extend(
        name for name in available_groups
        if name not in preferred_order and name != "Shared Items"
    )
    if "Shared Items" in available_groups:
        ordered_names.append("Shared Items")

    plain_lines: list[str] = []
    html_lines: list[str] = []
    included = {
        item for group_items in available_groups.values() for item in group_items
    }
    # Preserve source items that LINQ did not assign to a named group.
    ungrouped = [item for item in items if item and item not in included]
    other_items_written = False
    for name in ordered_names:
        # Keep Shared Items as the final section, even when a source item is ungrouped.
        if name == "Shared Items" and ungrouped:
            plain_lines.append("Other Items:")
            html_lines.append("<strong>Other Items</strong>")
            plain_lines.extend(f"• {item}" for item in ungrouped)
            html_lines.extend(f"• {html.escape(item, quote=True)}" for item in ungrouped)
            other_items_written = True
        group_items = available_groups[name]
        plain_lines.append(f"{name}:")
        html_lines.append(f"<strong>{html.escape(name)}</strong>")
        for item in group_items:
            plain_lines.append(f"• {item}")
            html_lines.append(f"• {html.escape(item, quote=True)}")
    if ungrouped and not other_items_written:
        plain_lines.append("Other Items:")
        html_lines.append("<strong>Other Items</strong>")
        plain_lines.extend(f"• {item}" for item in ungrouped)
        html_lines.extend(f"• {html.escape(item, quote=True)}" for item in ungrouped)

    html_description = "<html><body>" + "<br>".join(html_lines) + "</body></html>"
    return "\n".join(plain_lines), html_description


class CalendarFeedManager:
    """Persist per-feed bearer tokens and render feeds from coordinator snapshots."""

    def __init__(self, hass: HomeAssistant, coordinators: dict[str, Any]) -> None:
        self.hass = hass
        self.coordinators = coordinators
        self.store = Store(hass, STORAGE_VERSION, STORAGE_KEY, private=True)
        self.tokens: dict[str, str] = {}

    async def async_load(self) -> None:
        """Load tokens and create any missing feed tokens."""
        stored = await self.store.async_load()
        if not isinstance(stored, dict):
            stored = {}
        tokens = stored.get("tokens", {})
        if not isinstance(tokens, dict):
            tokens = {}
        expected_keys = {
            feed_id(school_id, feed_type)
            for school_id in SCHOOLS
            for feed_type in FEED_TYPES
        }
        self.tokens = {}
        used_tokens: set[str] = set()
        changed = False
        for key in sorted(expected_keys):
            value = tokens.get(key)
            if (
                not isinstance(value, str)
                or len(value) < 32
                or not value.isascii()
                or value in used_tokens
            ):
                value = secrets.token_urlsafe(32)
                changed = True
            self.tokens[key] = value
            used_tokens.add(value)
        if changed or self.tokens != tokens:
            await self._async_save()

    async def _async_save(self) -> None:
        await self.store.async_save({"tokens": self.tokens})

    async def async_rotate_tokens(self) -> None:
        """Persist replacement tokens before making them active in memory."""
        new_tokens = {
            feed_id(school_id, feed_type): secrets.token_urlsafe(32)
            for school_id in SCHOOLS
            for feed_type in FEED_TYPES
        }
        # Keep the current tokens active unless the complete replacement set
        # has been durably saved. A failed save must not revoke live URLs.
        await self.store.async_save({"tokens": new_tokens})
        self.tokens = new_tokens

    def feed_links(self) -> list[tuple[str, str]]:
        """Return administrator-facing links, preferring the configured external URL."""
        base_url = self.hass.config.external_url
        if not base_url or urlsplit(base_url).scheme.lower() != "https":
            base_url = None
        links: list[tuple[str, str]] = []
        for school_id, school in SCHOOLS.items():
            for feed_type in FEED_TYPES:
                key = feed_id(school_id, feed_type)
                path = f"/api/{DOMAIN}/calendar/{quote(self.tokens[key], safe='')}"
                url = f"{base_url.rstrip('/')}{path}" if base_url else path
                label = f"{school['name']} — {feed_type.replace('_', ' ').title()}"
                links.append((label, url))
        return links

    def render(self, token: str) -> tuple[str, bool] | None:
        """Return the iCalendar body and stale-data flag for a valid token."""
        if not token.isascii():
            return None
        matched_feed = next(
            (key for key, known_token in self.tokens.items() if secrets.compare_digest(token, known_token)),
            None,
        )
        if matched_feed is None:
            return None
        school_id, feed_type = matched_feed.split(":", 1)
        coordinator = self.coordinators.get(school_id)
        if coordinator is None:
            return None
        if coordinator.data is None:
            return ("", True)
        menus = getattr(coordinator, "menus", None)
        if not isinstance(menus, dict):
            menus = {coordinator.meal: coordinator.data}
        groups = getattr(coordinator, "menu_groups_by_meal", {})
        school_name = SCHOOLS[school_id]["name"]
        feed_name = f"{school_name} {feed_type.title()} Menu"
        body = serialize_calendar(
            feed_name,
            school_id,
            school_name,
            feed_type,
            menus,
            groups,
            now=getattr(coordinator, "last_successful_update", None),
        )
        return body, not coordinator.last_update_success


class CalendarFeedView(HomeAssistantView):
    """Read-only public iCalendar endpoint protected by a per-feed bearer URL."""

    url = f"/api/{DOMAIN}/calendar/{{token}}"
    name = f"api:{DOMAIN}:calendar_feed"
    requires_auth = False

    def __init__(self, hass: HomeAssistant) -> None:
        self.hass = hass

    async def get(self, request: web.Request, token: str) -> web.Response:
        """Serve exactly the feed associated with the supplied bearer token."""
        manager: CalendarFeedManager | None = self.hass.data.get(DOMAIN, {}).get("feed_manager")
        if manager is None:
            return web.Response(status=503, text="Calendar feeds are temporarily unavailable")
        external_url = self.hass.config.external_url
        if not external_url or urlsplit(external_url).scheme.lower() != "https":
            return web.Response(status=503, text="Configure a secure HTTPS external URL before sharing feeds")
        rendered = manager.render(token)
        if rendered is None:
            return web.Response(status=404, text="Calendar feed not found")
        body, stale = rendered
        if not body:
            return web.Response(status=503, text="Menu data has not been retrieved yet")
        etag = hashlib.sha256(body.encode("utf-8")).hexdigest()
        if request.headers.get("If-None-Match", "").strip('"') == etag:
            return web.Response(status=304, headers={"ETag": f'"{etag}"'})
        headers = {
            "Cache-Control": "public, max-age=300",
            "Content-Disposition": 'inline; filename="school-menu.ics"',
            "ETag": f'"{etag}"',
            "X-Content-Type-Options": "nosniff",
            "Referrer-Policy": "no-referrer",
        }
        if stale:
            headers["X-Menu-Data-Stale"] = "true"
        return web.Response(
            text=body,
            content_type="text/calendar",
            charset="utf-8",
            headers=headers,
        )
