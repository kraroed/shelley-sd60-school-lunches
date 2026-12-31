from __future__ import annotations

import pytest

from custom_components.linq_shelley.coordinator import LinqCoordinator


class _FakeClient:
    def __init__(self):
        self.calls = 0

    async def async_get_menu(self, start, end):
        self.calls += 1
        return {
            "FamilyMenuSessions": [
                {
                    "ServingSession": "Breakfast",
                    "Days": [
                        {
                            "Date": "2026-01-05",
                            "MenuMeals": [{"Recipes": [{"RecipeName": "Pancakes"}]}],
                        }
                    ],
                },
                {
                    "ServingSession": "Lunch",
                    "Days": [
                        {
                            "Date": "2026-01-05",
                            "MenuMeals": [{"Recipes": [{"RecipeName": "Pizza"}]}],
                        }
                    ],
                },
            ]
        }


@pytest.mark.asyncio
async def test_coordinator_parses_both_meals_from_one_request():
    coordinator = object.__new__(LinqCoordinator)
    coordinator.client = _FakeClient()
    coordinator.school_name = "Dean Goodsell Elementary"
    coordinator.meal = "Lunch"
    coordinator.menus = {}
    coordinator.last_successful_update = None
    coordinator.menu_groups = {}
    coordinator.menu_groups_by_meal = {}

    legacy_data = await coordinator._async_update_data()

    assert coordinator.client.calls == 1
    assert coordinator.last_successful_update is not None
    assert coordinator.menus == {
        "Breakfast": {"2026-01-05": ["Pancakes"]},
        "Lunch": {"2026-01-05": ["Pizza"]},
    }
    assert legacy_data == {"2026-01-05": ["Pizza"]}
    assert coordinator.menu_groups == coordinator.menu_groups_by_meal["Lunch"]
