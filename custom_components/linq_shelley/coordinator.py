from __future__ import annotations

from datetime import datetime, timedelta
import logging

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .api import LinqClient, LinqError, parse_menu, parse_menu_groups
from .const import MEAL_BREAKFAST, MEAL_LUNCH

_LOGGER = logging.getLogger(__name__)


class LinqCoordinator(DataUpdateCoordinator[dict[str, list[str]]]):
    """Fetch one school's LINQ payload and expose both meal menus."""

    def __init__(
        self,
        hass: HomeAssistant,
        client: LinqClient,
        school_name: str,
        meal: str,
        update_interval: int,
    ) -> None:
        self.client = client
        self.school_name = school_name
        # Retain the configured meal for legacy sensors and existing entity IDs.
        self.meal = meal
        self.menus: dict[str, dict[str, list[str]]] = {}
        self.last_successful_update: datetime | None = None
        self.menu_groups: dict[str, dict[str, list[str]]] = {}
        self.menu_groups_by_meal: dict[str, dict[str, dict[str, list[str]]]] = {}
        super().__init__(
            hass,
            logger=_LOGGER,
            name=f"{school_name} LINQ menu",
            update_interval=timedelta(minutes=update_interval),
        )

    async def _async_update_data(self) -> dict[str, list[str]]:
        # Use Home Assistant's configured timezone rather than the host OS date.
        today = dt_util.now().date()
        try:
            # One LINQ request supplies both meal sessions for this school.
            payload = await self.client.async_get_menu(today, today + timedelta(days=13))
            menus = {
                MEAL_BREAKFAST: parse_menu(payload, MEAL_BREAKFAST),
                MEAL_LUNCH: parse_menu(payload, MEAL_LUNCH),
            }
            menu_groups_by_meal = {
                MEAL_LUNCH: parse_menu_groups(payload, MEAL_LUNCH),
            }
            if (
                self.last_successful_update is None
                or menus != self.menus
                or menu_groups_by_meal != self.menu_groups_by_meal
            ):
                # Keep event LAST-MODIFIED stable between polls when menu content
                # has not changed, so subscribed clients do not see false updates.
                self.last_successful_update = dt_util.utcnow()
            self.menus = menus
            self.menu_groups_by_meal = menu_groups_by_meal
            # Preserve the existing coordinator data contract used by sensors.
            self.menu_groups = self.menu_groups_by_meal.get(self.meal, {})
            return self.menus.get(self.meal, {})
        except LinqError as err:
            raise UpdateFailed(f"{self.school_name}: {err}") from err
