"""MobileVikings/JimMobile integration."""

from __future__ import annotations

import logging
from pathlib import Path

from homeassistant.components.http import StaticPathConfig
from homeassistant.components.lovelace import DOMAIN as LOVELACE_DOMAIN
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_PASSWORD, CONF_USERNAME
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryAuthFailed, HomeAssistantError
from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.helpers.storage import STORAGE_DIR, Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .client import AuthenticationError, MobileVikingsClient
from .const import (
    CARD_FILENAME,
    CARD_REGISTERED,
    CARD_URL,
    COORDINATOR_UPDATE_INTERVAL,
    DOMAIN,
    ICON_FILENAME,
    ICON_URL,
    JIM_ICON_FILENAME,
    JIM_ICON_URL,
    MOBILE_VIKINGS,
    PLATFORMS,
)
from .exceptions import MFAEnabledException

_LOGGER = logging.getLogger(__name__)


async def _async_register_card(hass: HomeAssistant) -> None:
    """Serve the Lovelace card and register it as a resource."""
    if hass.data.setdefault(DOMAIN, {}).get(CARD_REGISTERED):
        return

    card_path = Path(__file__).parent / "frontend" / CARD_FILENAME
    if not await hass.async_add_executor_job(card_path.is_file):
        _LOGGER.warning("Lovelace card %s not found", card_path)
        return

    icon_path = Path(__file__).parent / "brand" / ICON_FILENAME
    jim_icon_path = Path(__file__).parent / "brand" / JIM_ICON_FILENAME
    static_paths = [StaticPathConfig(CARD_URL, str(card_path), False)]
    if await hass.async_add_executor_job(icon_path.is_file):
        static_paths.append(StaticPathConfig(ICON_URL, str(icon_path), True))
    if await hass.async_add_executor_job(jim_icon_path.is_file):
        static_paths.append(StaticPathConfig(JIM_ICON_URL, str(jim_icon_path), True))

    try:
        await hass.http.async_register_static_paths(static_paths)
    except (HomeAssistantError, RuntimeError, ValueError) as err:
        _LOGGER.error("Could not serve Lovelace card: %s", err)
        return

    hass.data[DOMAIN][CARD_REGISTERED] = True

    from homeassistant.loader import async_get_integration

    integration = await async_get_integration(hass, DOMAIN)
    url = f"{CARD_URL}?v={integration.version}"

    data = hass.data.get(LOVELACE_DOMAIN)
    resources = (
        (
            data.get("resources")
            if isinstance(data, dict)
            else getattr(data, "resources", None)
        )
        if data
        else None
    )

    if resources is None or not hasattr(resources, "async_create_item"):
        _LOGGER.warning(
            "Could not register Lovelace card automatically. Add %s as a JavaScript module under Settings -> Dashboards -> Resources",
            url,
        )
        return

    try:
        await resources.async_get_info()
        existing = [
            item
            for item in (resources.async_items() or [])
            if str(item.get("url", "")).split("?", 1)[0] == CARD_URL
        ]
        if not existing:
            await resources.async_create_item({"res_type": "module", "url": url})
            _LOGGER.debug("Lovelace card registered: %s", url)
        elif existing[0].get("url") != url:
            await resources.async_update_item(existing[0]["id"], {"url": url})
            _LOGGER.debug("Lovelace card updated: %s", url)
    except (HomeAssistantError, KeyError, TypeError, ValueError) as err:
        _LOGGER.warning(
            "Could not register Lovelace card (%s). Add %s manually as a JavaScript module.",
            err,
            url,
        )


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up MobileVikings / JimMobile from a config entry."""
    await _async_register_card(hass)

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = {}

    for platform in PLATFORMS:
        hass.data[DOMAIN][entry.entry_id].setdefault(platform, set())

    mobile_platform = entry.data.get("mobile_platform") or MOBILE_VIKINGS

    client = MobileVikingsClient(
        hass=hass,
        mobile_platform=mobile_platform,
        username=entry.data.get(CONF_USERNAME),
        password=entry.data.get(CONF_PASSWORD),
        oauth2_token=entry.data.get("token"),
        oauth2_client_id=entry.data.get("oauth2_client_id"),
        oauth2_client_secret=entry.data.get("oauth2_client_secret"),
    )

    storage_dir = Path(f"{hass.config.path(STORAGE_DIR)}/{DOMAIN}")
    if storage_dir.is_file():
        storage_dir.unlink()
    storage_dir.mkdir(exist_ok=True)
    store: Store = Store(hass, 1, f"{DOMAIN}/{entry.entry_id}")
    dev_reg = dr.async_get(hass)

    hass.data[DOMAIN][entry.entry_id]["coordinator"] = coordinator = (
        MobileVikingsDataUpdateCoordinator(
            hass,
            entry=entry,
            client=client,
            dev_reg=dev_reg,
            store=store,
        )
    )
    await coordinator.async_config_entry_first_refresh()

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    await coordinator.async_trigger_cleanup()

    return True


async def async_remove_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Handle removal of pubsub subscriptions created during config flow."""

    # Define blocking file operations
    def remove_storage_files():
        storage = Path(f"{hass.config.path(STORAGE_DIR)}/{DOMAIN}/{entry.entry_id}")
        storage.unlink(missing_ok=True)  # Unlink (delete) the storage file

        storage_dir = Path(f"{hass.config.path(STORAGE_DIR)}/{DOMAIN}")
        # If the directory exists and is empty, remove it
        if storage_dir.is_dir() and not any(storage_dir.iterdir()):
            storage_dir.rmdir()

    # Offload the file system operations to a thread
    await hass.async_add_executor_job(remove_storage_files)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""

    # Unload the platforms first
    if unload_ok := await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        hass.data[DOMAIN].pop(entry.entry_id)

        # Define blocking file operations
        def remove_storage_files():
            storage = Path(f"{hass.config.path(STORAGE_DIR)}/{DOMAIN}/{entry.entry_id}")
            storage.unlink(missing_ok=True)  # Unlink (delete) the storage file

            storage_dir = Path(f"{hass.config.path(STORAGE_DIR)}/{DOMAIN}")
            # If the directory exists and is empty, remove it
            if storage_dir.is_dir() and not any(storage_dir.iterdir()):
                storage_dir.rmdir()

        # Offload the file system operations to a thread
        await hass.async_add_executor_job(remove_storage_files)

    return unload_ok


class MobileVikingsDataUpdateCoordinator(DataUpdateCoordinator):
    """Data update coordinator for MobileVikings."""

    config_entry: ConfigEntry

    def __init__(
        self,
        hass: HomeAssistant,
        entry: ConfigEntry,
        client: MobileVikingsClient,
        dev_reg: dr.DeviceRegistry,
        store: Store,
    ) -> None:
        """Initialize coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=COORDINATOR_UPDATE_INTERVAL,
            config_entry=entry,
        )
        self._debug = _LOGGER.isEnabledFor(logging.DEBUG)
        self._init = True
        self._config_entry_id = entry.entry_id
        self._device_registry = dev_reg
        self.client = client
        self.hass = hass
        self.store = store
        self.entry = entry

    async def async_config_entry_first_refresh(self) -> None:
        """Refresh data for the first time when a config entry is setup."""
        self.data = await self.store.async_load() or {}
        await super().async_config_entry_first_refresh()

    async def get_data(self) -> dict | None:
        """Get the data from the MobileVikings client."""
        old_refresh_token = self.client.refresh_token
        old_access_token = self.client.access_token
        data = await self.client.get_data()
        if self.entry.data.get("token") and (
            self.client.refresh_token != old_refresh_token
            or self.client.access_token != old_access_token
        ):
            new_token = {
                **self.entry.data["token"],
                "refresh_token": self.client.refresh_token,
                "access_token": self.client.access_token,
                "expires_at": (
                    self.client.access_token_expiry.timestamp()
                    if self.client.access_token_expiry
                    else None
                ),
            }
            self.hass.config_entries.async_update_entry(
                self.entry, data={**self.entry.data, "token": new_token}
            )
            _LOGGER.debug("OAuth2 tokens persisted")
        if self._init:
            self._init = False
        for key, value in data.items():
            # Skip error dicts and False values (failed API calls)
            if value is False:
                continue
            if isinstance(value, dict) and value.get("error"):
                if self._debug:
                    _LOGGER.debug(
                        "Skipping key %s due to error: %s", key, value.get("error")
                    )
                continue  # Skip this key if "error" is present
            self.data[key] = value
        await self.store.async_save(self.data)

    async def _async_update_data(self) -> dict | None:
        """Update data."""
        try:
            await self.get_data()
        except (MFAEnabledException, AuthenticationError) as exc:
            raise ConfigEntryAuthFailed(str(exc)) from exc
        except Exception as exception:
            _LOGGER.warning(f"Exception {exception}")

        if self._debug and self.data:
            _LOGGER.debug(f"Returned items: {self.data}")

        if len(self.data) > 0:
            return self.data
        return {}

    async def async_trigger_cleanup(self) -> None:
        """Trigger entity cleanup."""
        entity_reg: er.EntityRegistry = er.async_get(self.hass)
        ha_entity_reg_list: list[er.RegistryEntry] = er.async_entries_for_config_entry(
            entity_reg, self.entry.entry_id
        )

        for entry in ha_entity_reg_list:
            # Check if the entity starts with any base entity ID or if it's restored
            entity_state = self.hass.states.get(entry.entity_id)
            if entity_state is not None:
                continue
            _LOGGER.info("Removing entity: %s", entry.entity_id)
            entity_reg.async_remove(entry.entity_id)
        self._async_remove_empty_devices(entity_reg)

    @callback
    def _async_remove_empty_devices(self, entity_reg: er.EntityRegistry) -> None:
        """Remove devices with no entities."""

        device_reg = dr.async_get(self.hass)
        device_list = dr.async_entries_for_config_entry(device_reg, self.entry.entry_id)
        for device_entry in device_list:
            if not er.async_entries_for_device(
                entity_reg,
                device_entry.id,
                include_disabled_entities=True,
            ):
                _LOGGER.info("Removing device: %s", device_entry.name)
                device_reg.async_remove_device(device_entry.id)
