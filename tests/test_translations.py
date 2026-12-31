from __future__ import annotations

import json
from pathlib import Path


INTEGRATION = Path(__file__).parents[1] / "custom_components" / "linq_shelley"


def test_custom_integration_runtime_translations_match_source_strings():
    """Custom integrations load translations/en.json, not strings.json."""
    source = json.loads((INTEGRATION / "strings.json").read_text(encoding="utf-8"))
    runtime = json.loads(
        (INTEGRATION / "translations" / "en.json").read_text(encoding="utf-8")
    )

    assert runtime == source
