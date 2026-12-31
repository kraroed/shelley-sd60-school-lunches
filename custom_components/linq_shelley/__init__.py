from __future__ import annotations

import asyncio

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_SCAN_INTERVAL
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.storage import Store

from .api import LinqClient
from .const import DOMAIN, DISTRICT_ID, MEAL_LUNCH, CONF_MEAL, SCHOOLS
from .coordinator import LinqCoordinator
from .feeds import CalendarFeedManager, CalendarFeedView, STORAGE_KEY, STORAGE_VERSION

PLATFORMS = ["sensor", "calendar"]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    session = async_get_clientsession(hass)
    meal = entry.data.get(CONF_MEAL, MEAL_LUNCH)
    interval = entry.data.get(CONF_SCAN_INTERVAL, 60)

    coordinators = {}
    for school_id, school in SCHOOLS.items():
        client = LinqClient(session, school["building_id"], DISTRICT_ID)
        coordinators[school_id] = LinqCoordinator(
            hass,
            client,
            school["name"],
            meal,
            interval,
        )

    # Refresh all schools concurrently. If one school is temporarily unavailable,
    # keep the other schools available rather than failing the entire integration.
    results = await asyncio.gather(
        *(coordinator.async_config_entry_first_refresh() for coordinator in coordinators.values()),
        return_exceptions=True,
    )
    for school_id, result in zip(coordinators, results):
        if isinstance(result, Exception):
            coordinators[school_id].last_update_success = False

    domain_data = hass.data.setdefault(DOMAIN, {})
    if not domain_data.get("feed_view_registered"):
        hass.http.register_view(CalendarFeedView(hass))
        domain_data["feed_view_registered"] = True

    feed_manager = CalendarFeedManager(hass, coordinators)
    await feed_manager.async_load()
    domain_data["feed_manager"] = feed_manager
    domain_data[entry.entry_id] = coordinators

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if ok:
        domain_data = hass.data.get(DOMAIN, {})
        domain_data.pop(entry.entry_id, None)
        domain_data["feed_manager"] = None
    return ok


async def async_remove_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Revoke stored public feed URLs when the integration entry is removed."""
    store = Store(hass, STORAGE_VERSION, STORAGE_KEY, private=True)
    await store.async_remove()
