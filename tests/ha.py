"""Home Assistant test helpers, from the package of the installed test group.

``pytest-homeassistant`` (group ``test``) starts at Home Assistant 2026.11. The
minimum supported version (group ``test-min``) is older and needs
``pytest-homeassistant-custom-component``.
"""

import pytest

try:
    from pytest_homeassistant.common import (
        MockConfigEntry,
        async_fire_time_changed,
        snapshot_platform,
    )
    from pytest_homeassistant.components.diagnostics import (
        get_diagnostics_for_config_entry,
    )
    from pytest_homeassistant.syrupy import HomeAssistantSnapshotExtension
    from pytest_homeassistant.typing import ClientSessionGenerator, WebSocketGenerator

    IS_MINIMUM_HA = False
except ModuleNotFoundError as err:
    if err.name != "pytest_homeassistant":
        raise
    from pytest_homeassistant_custom_component.common import (
        MockConfigEntry,
        async_fire_time_changed,
        snapshot_platform,
    )
    from pytest_homeassistant_custom_component.components.diagnostics import (
        get_diagnostics_for_config_entry,
    )
    from pytest_homeassistant_custom_component.syrupy import (
        HomeAssistantSnapshotExtension,
    )
    from pytest_homeassistant_custom_component.typing import (
        ClientSessionGenerator,
        WebSocketGenerator,
    )

    IS_MINIMUM_HA = True

# Registry entries are not serialized the same way by the two packages.
platform_snapshot = pytest.mark.skipif(
    IS_MINIMUM_HA, reason="Entity snapshots are made with the current Home Assistant"
)

__all__ = [
    "IS_MINIMUM_HA",
    "ClientSessionGenerator",
    "HomeAssistantSnapshotExtension",
    "MockConfigEntry",
    "WebSocketGenerator",
    "async_fire_time_changed",
    "get_diagnostics_for_config_entry",
    "platform_snapshot",
    "snapshot_platform",
]
