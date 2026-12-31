from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.const import CONF_SCAN_INTERVAL
from homeassistant.core import callback

from .const import (
    CONF_MEAL,
    DISTRICT_ID,
    DOMAIN,
    MEAL_BREAKFAST,
    MEAL_LUNCH,
)
from .feeds import CalendarFeedManager


class ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Shelley SD60 School Lunches."""

    VERSION = 3

    async def async_step_user(
        self, user_input: dict | None = None
    ):
        """Handle the user setup flow."""
        if user_input is not None:
            await self.async_set_unique_id(DISTRICT_ID)
            self._abort_if_unique_id_configured()

            return self.async_create_entry(
                title="Shelley SD60 School Lunches",
                data={
                    "district_id": DISTRICT_ID,
                    **user_input,
                },
            )

        schema = vol.Schema(
            {
                vol.Required(
                    CONF_MEAL,
                    default=MEAL_LUNCH,
                ): vol.In(
                    [
                        MEAL_LUNCH,
                        MEAL_BREAKFAST,
                    ]
                ),
                vol.Required(
                    CONF_SCAN_INTERVAL,
                    default=60,
                ): vol.All(
                    vol.Coerce(int),
                    vol.Range(min=15, max=1440),
                ),
            }
        )

        return self.async_show_form(
            step_id="user",
            data_schema=schema,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: config_entries.ConfigEntry):
        """Return the shareable-calendar options flow."""
        return CalendarFeedOptionsFlow()


class CalendarFeedOptionsFlow(config_entries.OptionsFlow):
    """Show and rotate the 18 public calendar feed URLs."""

    async def async_step_init(self, user_input: dict | None = None):
        return self.async_show_menu(
            step_id="init",
            menu_options=["show_feeds", "rotate_feeds"],
        )

    async def async_step_show_feeds(self, user_input: dict | None = None):
        if user_input is not None:
            return self.async_abort(reason="done")

        manager: CalendarFeedManager | None = self.hass.data.get(DOMAIN, {}).get("feed_manager")
        if manager is None:
            return self.async_abort(reason="feeds_unavailable")

        lines = [f"{label}: {url}" for label, url in manager.feed_links()]
        if not self.hass.config.external_url or not self.hass.config.external_url.lower().startswith("https://"):
            lines.insert(
                0,
                "SHARING NOT READY: Configure a public HTTPS Home Assistant external URL. "
                "The paths below are relative and will not work for people outside your network.",
            )
        else:
            lines.insert(
                0,
                "Anyone who receives a feed URL can read that school's public menu. "
                "Keep links private if you want to limit access.",
            )
        return self.async_show_form(
            step_id="show_feeds",
            data_schema=vol.Schema(
                {
                    vol.Required("done", default=True): bool,
                }
            ),
            description_placeholders={"feeds": "\n\n".join(lines)},
        )

    async def async_step_rotate_feeds(self, user_input: dict | None = None):
        if user_input is not None:
            if not user_input.get("confirm"):
                return self.async_abort(reason="rotation_cancelled")
            manager: CalendarFeedManager | None = self.hass.data.get(DOMAIN, {}).get("feed_manager")
            if manager is None:
                return self.async_abort(reason="feeds_unavailable")
            await manager.async_rotate_tokens()
            return await self.async_step_show_feeds()

        return self.async_show_form(
            step_id="rotate_feeds",
            data_schema=vol.Schema(
                {
                    vol.Required("confirm", default=False): bool,
                }
            ),
        )
