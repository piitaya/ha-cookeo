"""The Cookeo integration."""

import aiohttp

from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers import issue_registry as ir

from .const import (
    DOMAIN,
    MOULINEX_MARKETPLACE_URL,
    REPLACED_ISSUE_ID,
    REPLACED_LEARN_MORE_URL,
)
from .coordinator import CookeoConfigEntry, CookeoCoordinator
from .lib import CookeoError

PLATFORMS: list[Platform] = [
    Platform.BINARY_SENSOR,
    Platform.SENSOR,
]


async def async_setup_entry(hass: HomeAssistant, entry: CookeoConfigEntry) -> bool:
    """Set up Cookeo from a config entry."""
    ir.async_create_issue(
        hass,
        DOMAIN,
        REPLACED_ISSUE_ID,
        is_fixable=False,
        learn_more_url=REPLACED_LEARN_MORE_URL,
        severity=ir.IssueSeverity.WARNING,
        translation_key=REPLACED_ISSUE_ID,
        translation_placeholders={"moulinex_url": MOULINEX_MARKETPLACE_URL},
    )
    coordinator = CookeoCoordinator(hass, entry)
    try:
        await coordinator.async_connect()
    except (CookeoError, aiohttp.ClientError, TimeoutError) as err:
        raise ConfigEntryNotReady(
            translation_domain=DOMAIN,
            translation_key="connection_failed",
            translation_placeholders={"error": str(err)},
        ) from err
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: CookeoConfigEntry) -> bool:
    """Unload a Cookeo config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def async_remove_entry(hass: HomeAssistant, entry: CookeoConfigEntry) -> None:
    """Remove the replacement notice with the last Cookeo config entry."""
    if not hass.config_entries.async_entries(DOMAIN):
        ir.async_delete_issue(hass, DOMAIN, REPLACED_ISSUE_ID)
