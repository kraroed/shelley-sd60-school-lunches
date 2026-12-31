from __future__ import annotations

from datetime import date, datetime, timezone
from types import SimpleNamespace

import pytest

from custom_components.linq_shelley.feeds import (
    CalendarFeedManager,
    CalendarFeedView,
    escape_ical_text,
    feed_id,
    fold_ical_line,
    serialize_calendar,
)
from custom_components.linq_shelley.const import DOMAIN


def _menus():
    return {
        "Breakfast": {
            "2026-01-05": ["Pancakes, syrup", "Fresh fruit"],
            "2026-01-18": ["Within range"],
        },
        "Lunch": {
            "2026-01-05": ["Pizza; cheese", "Salad"],
            "2026-01-19": ["Outside rolling window"],
        },
    }


def test_escape_ical_text_escapes_rfc5545_text_characters():
    assert escape_ical_text("A\\B, C;D\r\nE") == "A\\\\B\\, C\\;D\\nE"


def test_fold_ical_line_respects_utf8_octet_limit():
    folded = fold_ical_line("SUMMARY:" + "🍎" * 40)
    lines = folded.split("\r\n")

    assert all(len(line.encode("utf-8")) <= 75 for line in lines)
    assert all(line.startswith(" ") for line in lines[1:])
    assert "".join(line[1:] if index else line for index, line in enumerate(lines)) == (
        "SUMMARY:" + "🍎" * 40
    )


def test_combined_feed_contains_both_meals_and_school_metadata():
    body = serialize_calendar(
        "Dean Goodsell Combined Menu",
        "dean_goodsell",
        "Dean Goodsell Elementary",
        "combined",
        _menus(),
        today=date(2026, 1, 5),
        now=datetime(2026, 1, 5, 12, tzinfo=timezone.utc),
    )

    assert body.startswith("BEGIN:VCALENDAR\r\n")
    assert body.endswith("END:VCALENDAR\r\n")
    assert "SUMMARY:Breakfast: Pancakes\\, syrup" in body
    assert "SUMMARY:Lunch: Pizza\\; cheese" in body
    assert "SUMMARY:Breakfast: Within range" in body
    assert "LOCATION:Dean Goodsell Elementary" in body
    assert "LAST-MODIFIED:20260105T120000Z" in body
    assert "UID:dean_goodsell-breakfast-20260105@linq-shelley" in body
    assert "UID:dean_goodsell-lunch-20260105@linq-shelley" in body
    # January 19 is the exclusive DTEND for the January 18 all-day event.
    # It must not appear as a DTSTART or as the out-of-window lunch event.
    assert "DTSTART;VALUE=DATE:20260119" not in body
    assert "SUMMARY:Lunch: Outside rolling window" not in body
    assert body.count("BEGIN:VEVENT") == 3


def test_breakfast_and_lunch_feeds_filter_independently():
    breakfast = serialize_calendar(
        "Breakfast",
        "hobbs_middle",
        "Hobbs Middle School",
        "breakfast",
        _menus(),
        today=date(2026, 1, 5),
    )
    lunch = serialize_calendar(
        "Lunch",
        "hobbs_middle",
        "Hobbs Middle School",
        "lunch",
        _menus(),
        today=date(2026, 1, 5),
    )

    assert "SUMMARY:Breakfast:" in breakfast
    assert "SUMMARY:Lunch:" not in breakfast
    assert "SUMMARY:Lunch:" in lunch
    assert "SUMMARY:Breakfast:" not in lunch



def test_grouped_menu_choices_precede_items_and_include_bold_html_alternative():
    menus = {
        "Lunch": {
            "2026-01-05": [
                "Russet Super Nachos",
                "Refried Beans",
                "Salsa",
                "Pizza Ripper",
                "Assorted Chips",
                "Green Salad",
                "Hamburger",
                "Russet Bacon Hamburger",
                "Grab N Go Toppings",
                "Corn",
                "Baby Carrots",
            ]
        }
    }
    groups = {
        "Lunch": {
            "2026-01-05": {
                "Shared Items": ["Corn", "Baby Carrots"],
                "Grab N Go": ["Hamburger", "Russet Bacon Hamburger", "Grab N Go Toppings"],
                "Hot n Ready": ["Pizza Ripper", "Assorted Chips", "Green Salad"],
                "Main Menu": ["Russet Super Nachos", "Refried Beans", "Salsa"],
            }
        }
    }

    body = serialize_calendar(
        "Shelley High Lunch",
        "shelley_high",
        "Shelley High School",
        "lunch",
        menus,
        groups,
        today=date(2026, 1, 5),
    )

    unfolded = body.replace("\r\n ", "")
    description = unfolded.split("DESCRIPTION:", 1)[1].split("\r\n", 1)[0]
    assert description.startswith("Main Menu:\\n• Russet Super Nachos")
    assert description.index("Main Menu:") < description.index("Hot n Ready:")
    assert description.index("Hot n Ready:") < description.index("Grab N Go:")
    assert description.index("Grab N Go:") < description.index("Shared Items:")
    assert "X-ALT-DESC;FMTTYPE=text/html:" in unfolded
    assert "<strong>Main Menu</strong>" in unfolded
    assert "<strong>Hot n Ready</strong>" in unfolded
    assert "<strong>Shared Items</strong>" in unfolded


def test_ungrouped_menu_description_remains_plain_text():
    body = serialize_calendar(
        "Lunch",
        "riverview",
        "Riverview Elementary",
        "lunch",
        {"Lunch": {"2026-01-05": ["Pizza", "Salad"]}},
        today=date(2026, 1, 5),
    )

    assert "DESCRIPTION:Pizza\\nSalad" in body
    assert "X-ALT-DESC;FMTTYPE=text/html:" not in body


def test_event_uid_is_stable_when_menu_text_changes():
    first = serialize_calendar(
        "Lunch",
        "riverview",
        "Riverview Elementary",
        "lunch",
        {"Lunch": {"2026-01-05": ["Pizza"]}},
        today=date(2026, 1, 5),
    )
    corrected = serialize_calendar(
        "Lunch",
        "riverview",
        "Riverview Elementary",
        "lunch",
        {"Lunch": {"2026-01-05": ["Tacos"]}},
        today=date(2026, 1, 5),
    )

    uid = "UID:riverview-lunch-20260105@linq-shelley"
    assert uid in first
    assert uid in corrected
    assert "SUMMARY:Lunch: Pizza" in first
    assert "SUMMARY:Lunch: Tacos" in corrected


def test_feed_manager_tokens_are_isolated_to_one_school_feed():
    coordinator = SimpleNamespace(
        data={"2026-01-05": ["Pancakes"]},
        menus={"Breakfast": {"2026-01-05": ["Pancakes"]}, "Lunch": {}},
        menu_groups_by_meal={},
        meal="Lunch",
        last_update_success=True,
    )
    from homeassistant.util import dt as dt_util

    today = dt_util.now().date().isoformat()
    coordinator.menus = {"Breakfast": {today: ["Pancakes"]}, "Lunch": {}}
    manager = object.__new__(CalendarFeedManager)
    manager.tokens = {feed_id("dean_goodsell", "breakfast"): "a-secret-token"}
    manager.coordinators = {"dean_goodsell": coordinator}

    rendered = manager.render("a-secret-token")

    assert rendered is not None
    assert "SUMMARY:Breakfast: Pancakes" in rendered[0]
    assert manager.render("another-token") is None


class _MemoryStore:
    def __init__(self):
        self.data = None

    async def async_load(self):
        return self.data

    async def async_save(self, data):
        self.data = data


@pytest.mark.asyncio
async def test_feed_tokens_are_persisted_and_rotation_revokes_old_urls():
    from custom_components.linq_shelley.const import SCHOOLS
    from custom_components.linq_shelley.feeds import FEED_TYPES

    manager = object.__new__(CalendarFeedManager)
    manager.store = _MemoryStore()
    manager.tokens = {}

    await manager.async_load()
    first_tokens = set(manager.tokens.values())

    assert len(manager.tokens) == len(SCHOOLS) * len(FEED_TYPES) == 18
    assert len(first_tokens) == 18
    assert manager.store.data["tokens"] == manager.tokens

    await manager.async_rotate_tokens()

    assert len(manager.tokens) == 18
    assert first_tokens.isdisjoint(manager.tokens.values())
    assert manager.store.data["tokens"] == manager.tokens


@pytest.mark.asyncio
async def test_failed_token_rotation_keeps_existing_tokens_active():
    class _FailingStore(_MemoryStore):
        async def async_save(self, data):
            raise OSError("simulated storage failure")

    from custom_components.linq_shelley.const import SCHOOLS
    from custom_components.linq_shelley.feeds import FEED_TYPES

    old_tokens = {
        feed_id(school_id, feed_type): f"existing-token-{school_id}-{feed_type}"
        for school_id in SCHOOLS
        for feed_type in FEED_TYPES
    }
    manager = object.__new__(CalendarFeedManager)
    manager.store = _FailingStore()
    manager.tokens = old_tokens.copy()

    with pytest.raises(OSError, match="simulated storage failure"):
        await manager.async_rotate_tokens()

    assert manager.tokens == old_tokens
    assert manager.store.data is None


def test_feed_links_include_all_18_and_use_https_external_url():
    from custom_components.linq_shelley.const import SCHOOLS
    from custom_components.linq_shelley.feeds import FEED_TYPES

    manager = object.__new__(CalendarFeedManager)
    manager.hass = SimpleNamespace(
        config=SimpleNamespace(external_url="https://menus.example.org")
    )
    manager.tokens = {
        feed_id(school_id, feed_type): f"token-{school_id}-{feed_type}-long-enough"
        for school_id in SCHOOLS
        for feed_type in FEED_TYPES
    }

    links = manager.feed_links()

    assert len(links) == 18
    assert all(url.startswith("https://menus.example.org/api/linq_shelley/calendar/") for _, url in links)


@pytest.mark.asyncio
async def test_feed_endpoint_requires_https_external_url():
    view = CalendarFeedView(
        SimpleNamespace(
            data={DOMAIN: {"feed_manager": object()}},
            config=SimpleNamespace(external_url=None),
        )
    )

    response = await view.get(SimpleNamespace(headers={}), "valid-looking-token")

    assert response.status == 503


def test_feed_links_are_relative_when_https_external_url_is_not_configured():
    from custom_components.linq_shelley.const import SCHOOLS
    from custom_components.linq_shelley.feeds import FEED_TYPES

    manager = object.__new__(CalendarFeedManager)
    manager.hass = SimpleNamespace(config=SimpleNamespace(external_url="http://home.example.org"))
    manager.tokens = {
        feed_id(school_id, feed_type): f"token-{school_id}-{feed_type}-long-enough"
        for school_id in SCHOOLS
        for feed_type in FEED_TYPES
    }

    links = manager.feed_links()

    assert len(links) == 18
    assert all(url.startswith("/api/linq_shelley/calendar/") for _, url in links)
