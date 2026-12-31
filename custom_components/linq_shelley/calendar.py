from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

from homeassistant.components.calendar import CalendarEntity, CalendarEvent
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, MEAL_BREAKFAST, MEAL_LUNCH, SCHOOLS
from .coordinator import LinqCoordinator


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinators = hass.data[DOMAIN][entry.entry_id]
    entities = []
    for school_id, school in SCHOOLS.items():
        coordinator = coordinators[school_id]
        # Add the configured meal first so its existing unique ID remains intact.
        meals = (coordinator.meal, MEAL_BREAKFAST if coordinator.meal == MEAL_LUNCH else MEAL_LUNCH)
        entities.extend(
            LinqMenuCalendar(coordinator, school_id, school["name"], meal)
            for meal in meals
        )
    async_add_entities(entities)


class LinqMenuCalendar(CoordinatorEntity[LinqCoordinator], CalendarEntity):
    """Read-only all-day menu calendar for one school and meal."""

    _attr_icon = "mdi:calendar-account"

    def __init__(
        self,
        coordinator: LinqCoordinator,
        school_id: str,
        school_name: str,
        meal: str | None = None,
    ) -> None:
        super().__init__(coordinator)
        self._meal = meal or coordinator.meal
        self._school_id = school_id
        self._school_name = school_name
        self._attr_name = f"{school_name} {self._meal} Calendar"
        self._attr_unique_id = f"{school_id}_{self._meal.lower()}_calendar"
        self._attr_device_info = {
            "identifiers": {(DOMAIN, school_id)},
            "name": school_name,
            "manufacturer": "LINQ Connect",
            "model": "School Menu",
        }

    @property
    def event(self) -> CalendarEvent | None:
        return None

    def _menu_data(self) -> dict[str, list[str]]:
        """Return the selected meal data, with a legacy-test fallback."""
        menus = getattr(self.coordinator, "menus", None)
        if isinstance(menus, dict) and self._meal in menus:
            return menus[self._meal]
        if self._meal == self.coordinator.meal:
            return self.coordinator.data or {}
        return {}

    async def async_get_events(
        self, hass: HomeAssistant, start_date: datetime, end_date: datetime
    ) -> list[CalendarEvent]:
        events: list[CalendarEvent] = []
        data = self._menu_data()
        current = start_date.date()
        while current < end_date.date():
            key = current.isoformat()
            items = data.get(key, [])
            if items:
                events.append(
                    CalendarEvent(
                        uid=f"{self._school_id}-{self._meal.lower()}-{current:%Y%m%d}@linq-shelley",
                        summary=f"{self._meal}: {items[0]}",
                        start=current,
                        end=current + timedelta(days=1),
                        description="\n".join(f"• {item}" for item in items),
                        location=self._school_name,
                    )
                )
            current += timedelta(days=1)
        return events
