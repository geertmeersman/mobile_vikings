"""Config flow to configure the MobileVikings integration."""

from abc import ABC, abstractmethod
import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry, ConfigFlow, OptionsFlow
from homeassistant.const import CONF_PASSWORD, CONF_USERNAME
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowHandler, FlowResult
from homeassistant.helpers import config_entry_oauth2_flow
import homeassistant.helpers.config_validation as cv
from homeassistant.helpers.selector import (
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)
from homeassistant.helpers.typing import Undefined
import voluptuous as vol

from .client import MobileVikingsClient
from .const import (
    DOMAIN,
    JIM_MOBILE,
    MOBILE_VIKINGS,
    NAME,
    OAUTH2_AUTHORIZE_URL,
    OAUTH2_CLIENT_ID,
    OAUTH2_REDIRECT_URI,
    OAUTH2_SCOPES,
    OAUTH2_TOKEN_URL,
)
from .exceptions import (
    BadCredentialsException,
    MFAEnabledException,
    MFARequiredException,
    MobileVikingsServiceException,
)
from .models import MobileVikingsConfigEntryData

_LOGGER = logging.getLogger(__name__)

DEFAULT_ENTRY_DATA = MobileVikingsConfigEntryData(
    username=None,
    password=None,
    mobile_platform=None,
    oauth2_client_id=None,
    oauth2_client_secret=None,
    token=None,
)


class MobileVikingsOAuth2Implementation(
    config_entry_oauth2_flow.LocalOAuth2ImplementationWithPkce
):
    """OAuth2 implementation for Mobile Vikings with PKCE and custom scopes."""

    @property
    def redirect_uri(self) -> str:
        """Return the fixed redirect URI."""
        _LOGGER.debug("OAuth2 redirect_uri: %s", OAUTH2_REDIRECT_URI)
        return OAUTH2_REDIRECT_URI

    @property
    def extra_authorize_data(self) -> dict:
        """Add required scopes and PKCE challenge."""
        data = {"scope": OAUTH2_SCOPES}
        data.update(super().extra_authorize_data)
        _LOGGER.debug("OAuth2 extra_authorize_data: %s", data)
        return data

    @property
    def name(self) -> str:
        """Name of the implementation."""
        return "Mobile Vikings"


class MobileVikingsCommonFlow(ABC, FlowHandler):
    """Base class for MobileVikings flows."""

    def __init__(self, initial_data: MobileVikingsConfigEntryData) -> None:
        """Initialize MobileVikingsCommonFlow."""
        self.initial_data = initial_data
        self.new_entry_data = MobileVikingsConfigEntryData()
        self.new_title: str | None = None
        self._oauth2_impl: MobileVikingsOAuth2Implementation | None = None

    @abstractmethod
    def finish_flow(self) -> FlowResult:
        """Finish the flow."""

    def new_data(self):
        """Construct new data."""
        return DEFAULT_ENTRY_DATA | self.initial_data | self.new_entry_data

    async def async_step_connection_init(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Handle connection configuration — platform selection."""
        errors: dict = {}

        if user_input is not None:
            platform = user_input["mobile_platform"]
            self.new_entry_data |= MobileVikingsConfigEntryData(
                mobile_platform=platform,
            )
            if platform == MOBILE_VIKINGS:
                return await self.async_step_mv_login_method()
            else:
                return await self.async_step_jim_login()

        fields = {
            vol.Required("mobile_platform"): SelectSelector(
                SelectSelectorConfig(
                    options=[MOBILE_VIKINGS, JIM_MOBILE],
                    mode=SelectSelectorMode.DROPDOWN,
                )
            ),
        }
        return self.async_show_form(
            step_id="connection_init",
            data_schema=vol.Schema(fields),
            errors=errors,
        )

    async def async_step_mv_login_method(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Choose between password or OAuth2 for Mobile Vikings."""
        if user_input is not None:
            if user_input["login_method"] == "oauth2":
                return await self.async_step_oauth2_auth()
            return await self.async_step_mv_password_login()

        return self.async_show_form(
            step_id="mv_login_method",
            data_schema=vol.Schema(
                {
                    vol.Required("login_method", default="password"): SelectSelector(
                        SelectSelectorConfig(
                            options=["password", "oauth2"],
                            mode=SelectSelectorMode.DROPDOWN,
                            translation_key="login_method",
                        )
                    ),
                }
            ),
        )

    async def async_step_mv_password_login(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Handle Mobile Vikings username/password login."""
        errors: dict = {}

        if user_input is not None:
            user_input = self.new_data() | user_input
            try:
                client = MobileVikingsClient(
                    hass=self.hass,
                    username=user_input[CONF_USERNAME],
                    password=user_input[CONF_PASSWORD],
                    mobile_platform=MOBILE_VIKINGS,
                )
                await client.get_customer_info()
                self.new_title = user_input[CONF_USERNAME]
                self.new_entry_data |= MobileVikingsConfigEntryData(
                    username=user_input[CONF_USERNAME],
                    password=user_input[CONF_PASSWORD],
                    token=None,
                    oauth2_client_id=None,
                    oauth2_client_secret=None,
                )
                await self.async_set_unique_id(
                    f"{DOMAIN}_{MOBILE_VIKINGS}_{user_input[CONF_USERNAME]}"
                )
                if self.source != "reauth":
                    self._abort_if_unique_id_configured()
                return self.finish_flow()
            except MFARequiredException:
                errors["base"] = "mfa_required"
            except MFAEnabledException:
                errors["base"] = "mfa_enabled"
            except BadCredentialsException:
                errors["base"] = "invalid_auth"
            except MobileVikingsServiceException:
                errors["base"] = "service_error"
            except Exception as exception:
                errors["base"] = "unknown"
                _LOGGER.debug(exception)

        fields = {
            vol.Required(CONF_USERNAME): TextSelector(
                TextSelectorConfig(type=TextSelectorType.EMAIL, autocomplete="username")
            ),
            vol.Required(CONF_PASSWORD): TextSelector(
                TextSelectorConfig(
                    type=TextSelectorType.PASSWORD, autocomplete="current-password"
                )
            ),
        }
        return self.async_show_form(
            step_id="mv_password_login",
            data_schema=vol.Schema(fields),
            errors=errors,
        )

    async def async_step_oauth2_auth(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Handle the OAuth2 authorization step."""
        if self._oauth2_impl is None:
            self._oauth2_impl = MobileVikingsOAuth2Implementation(
                hass=self.hass,
                domain=DOMAIN,
                client_id=OAUTH2_CLIENT_ID,
                client_secret="",
                authorize_url=OAUTH2_AUTHORIZE_URL,
                token_url=OAUTH2_TOKEN_URL,
            )
            self.new_entry_data |= MobileVikingsConfigEntryData(
                oauth2_client_id=OAUTH2_CLIENT_ID,
                oauth2_client_secret=None,
            )

        if user_input is not None:
            _LOGGER.debug("OAuth2 auth callback received: %s", user_input)
            token = await self._oauth2_impl.async_resolve_external_data(user_input)
            _LOGGER.debug(
                "OAuth2 token received: expires_in=%s, has_refresh=%s",
                token.get("expires_in"),
                bool(token.get("refresh_token")),
            )
            self.new_entry_data |= MobileVikingsConfigEntryData(token=token)
            return self.async_external_step_done(next_step_id="oauth2_finish")

        url = await self._oauth2_impl.async_generate_authorize_url(self.flow_id)
        _LOGGER.debug("OAuth2 authorize URL: %s", url)
        return self.async_external_step(step_id="oauth2_auth", url=url)

    async def async_step_oauth2_finish(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Finish the OAuth2 flow after external step."""
        token = self.new_data().get("token")
        client = MobileVikingsClient(
            hass=self.hass,
            username=None,
            password=None,
            mobile_platform=MOBILE_VIKINGS,
            oauth2_token=token,
            oauth2_client_id=self.new_data().get("oauth2_client_id"),
            oauth2_client_secret=self.new_data().get("oauth2_client_secret"),
        )
        profile = await client.get_customer_info()
        username = (
            profile.get("email")
            or profile.get("username")
            or profile.get("customer_number", "unknown")
        )
        self.new_entry_data |= MobileVikingsConfigEntryData(username=username)
        self.new_title = username
        await self.async_set_unique_id(f"{DOMAIN}_{MOBILE_VIKINGS}_{username}")
        if self.source != "reauth":
            self._abort_if_unique_id_configured()
        return self.finish_flow()

    async def async_step_jim_login(self, user_input: dict | None = None) -> FlowResult:
        """Handle JIM Mobile username/password login."""
        errors: dict = {}

        if user_input is not None:
            user_input = self.new_data() | user_input
            try:
                client = MobileVikingsClient(
                    hass=self.hass,
                    username=user_input[CONF_USERNAME],
                    password=user_input[CONF_PASSWORD],
                    mobile_platform=JIM_MOBILE,
                )
                await client.get_customer_info()
                self.new_title = user_input[CONF_USERNAME]
                self.new_entry_data |= MobileVikingsConfigEntryData(
                    username=user_input[CONF_USERNAME],
                    password=user_input[CONF_PASSWORD],
                )
                await self.async_set_unique_id(
                    f"{DOMAIN}_{JIM_MOBILE}_{user_input[CONF_USERNAME]}"
                )
                if self.source != "reauth":
                    self._abort_if_unique_id_configured()
                return self.finish_flow()
            except (MFARequiredException, MFAEnabledException):
                errors["base"] = "mfa_enabled"
            except BadCredentialsException:
                errors["base"] = "invalid_auth"
            except MobileVikingsServiceException:
                errors["base"] = "service_error"
            except Exception as exception:
                errors["base"] = "unknown"
                _LOGGER.debug(exception)

        fields = {
            vol.Required(CONF_USERNAME): TextSelector(
                TextSelectorConfig(type=TextSelectorType.EMAIL, autocomplete="username")
            ),
            vol.Required(CONF_PASSWORD): TextSelector(
                TextSelectorConfig(
                    type=TextSelectorType.PASSWORD, autocomplete="current-password"
                )
            ),
        }
        return self.async_show_form(
            step_id="jim_login",
            data_schema=vol.Schema(fields),
            errors=errors,
        )

    async def async_step_password(self, user_input: dict | None = None) -> FlowResult:
        """Configure password (options flow for JIM Mobile)."""
        errors: dict = {}

        if user_input is not None:
            user_input = self.new_data() | user_input
            try:
                client = MobileVikingsClient(
                    hass=self.hass,
                    username=user_input[CONF_USERNAME],
                    password=user_input[CONF_PASSWORD],
                    mobile_platform=JIM_MOBILE,
                )
                profile = await client.get_customer_info()
                self.new_entry_data |= MobileVikingsConfigEntryData(
                    password=user_input[CONF_PASSWORD],
                )
                _LOGGER.debug(f"Password changed for {profile.get('customer_number')}")
                return self.finish_flow()
            except Exception as exception:
                errors["base"] = "unknown"
                _LOGGER.debug(exception)

        fields = {vol.Required(CONF_PASSWORD): cv.string}
        return self.async_show_form(
            step_id="password",
            data_schema=self.add_suggested_values_to_schema(
                vol.Schema(fields),
                self.initial_data | MobileVikingsConfigEntryData(password=None),
            ),
            errors=errors,
        )


class MobileVikingsOptionsFlow(MobileVikingsCommonFlow, OptionsFlow):
    """Handle MobileVikings options."""

    def __init__(self, config_entry: ConfigEntry) -> None:
        """Initialize MobileVikings options flow."""
        super().__init__(initial_data=config_entry.data)  # type: ignore[arg-type]

    @callback
    def finish_flow(self) -> FlowResult:
        """Update the ConfigEntry and finish the flow."""
        new_data = DEFAULT_ENTRY_DATA | self.initial_data | self.new_entry_data

        if self.config_entry:
            self.hass.config_entries.async_update_entry(
                self.config_entry,
                data=new_data,
                title=self.new_title or Undefined,
            )
            self.hass.async_create_task(
                self.hass.config_entries.async_reload(self._config_entry_id)
            )
        return self.async_create_entry(title="", data={})

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manage MobileVikings options."""
        platform = self.initial_data.get("mobile_platform", MOBILE_VIKINGS)
        if platform == JIM_MOBILE:
            return self.async_show_menu(
                step_id="init",
                menu_options=["password"],
            )
        using_password = not self.initial_data.get("token")
        current_method = "password" if using_password else "oauth2"
        if using_password:
            return self.async_show_menu(
                step_id="init",
                menu_options=["mv_login_method", "mv_password_update"],
                description_placeholders={"current_method": current_method},
            )
        return self.async_show_menu(
            step_id="init",
            menu_options=["mv_login_method"],
            description_placeholders={"current_method": current_method},
        )

    async def async_step_mv_login_method(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """In options flow: offer switch to the other login method."""
        using_password = not self.initial_data.get("token")
        if using_password:
            return await self.async_step_mv_switch_to_oauth2()
        else:
            return await self.async_step_mv_switch_to_password()

    async def async_step_mv_switch_to_oauth2(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Confirm switch to OAuth2, then start reauth."""
        if user_input is not None:
            self.config_entry.async_start_reauth(self.hass)
            return self.async_create_entry(title="", data={})
        return self.async_show_form(
            step_id="mv_switch_to_oauth2",
            data_schema=vol.Schema({}),
        )

    async def async_step_mv_switch_to_password(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Switch from OAuth2 to password login."""
        errors: dict = {}

        if user_input is not None:
            try:
                client = MobileVikingsClient(
                    hass=self.hass,
                    username=self.initial_data.get(CONF_USERNAME),
                    password=user_input[CONF_PASSWORD],
                    mobile_platform=MOBILE_VIKINGS,
                )
                await client.get_customer_info()
                self.new_entry_data |= MobileVikingsConfigEntryData(
                    password=user_input[CONF_PASSWORD],
                    token=None,
                    oauth2_client_id=None,
                    oauth2_client_secret=None,
                )
                return self.finish_flow()
            except MFARequiredException:
                errors["base"] = "mfa_required"
            except MFAEnabledException:
                errors["base"] = "mfa_enabled"
            except BadCredentialsException:
                errors["base"] = "invalid_auth"
            except Exception as exception:
                errors["base"] = "unknown"
                _LOGGER.debug(exception)

        return self.async_show_form(
            step_id="mv_switch_to_password",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_PASSWORD): TextSelector(
                        TextSelectorConfig(
                            type=TextSelectorType.PASSWORD,
                            autocomplete="current-password",
                        )
                    ),
                }
            ),
            errors=errors,
        )

    async def async_step_oauth2_finish(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """In options flow, skip unique_id check."""
        token = self.new_data().get("token")
        client = MobileVikingsClient(
            hass=self.hass,
            username=None,
            password=None,
            mobile_platform=MOBILE_VIKINGS,
            oauth2_token=token,
            oauth2_client_id=self.new_data().get("oauth2_client_id"),
            oauth2_client_secret=self.new_data().get("oauth2_client_secret"),
        )
        profile = await client.get_customer_info()
        username = (
            profile.get("email")
            or profile.get("username")
            or profile.get("customer_number", "unknown")
        )
        self.new_entry_data |= MobileVikingsConfigEntryData(username=username)
        self.new_title = username
        return self.finish_flow()

    async def async_step_mv_password_update(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Update Mobile Vikings password in options flow."""
        errors: dict = {}

        if user_input is not None:
            try:
                client = MobileVikingsClient(
                    hass=self.hass,
                    username=self.initial_data.get(CONF_USERNAME),
                    password=user_input[CONF_PASSWORD],
                    mobile_platform=MOBILE_VIKINGS,
                )
                await client.get_customer_info()
                self.new_entry_data |= MobileVikingsConfigEntryData(
                    password=user_input[CONF_PASSWORD],
                    token=None,
                    oauth2_client_id=None,
                    oauth2_client_secret=None,
                )
                return self.finish_flow()
            except MFARequiredException:
                errors["base"] = "mfa_required"
            except MFAEnabledException:
                errors["base"] = "mfa_enabled"
            except BadCredentialsException:
                errors["base"] = "invalid_auth"
            except Exception as exception:
                errors["base"] = "unknown"
                _LOGGER.debug(exception)

        return self.async_show_form(
            step_id="mv_password_update",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_PASSWORD): TextSelector(
                        TextSelectorConfig(
                            type=TextSelectorType.PASSWORD,
                            autocomplete="current-password",
                        )
                    ),
                }
            ),
            errors=errors,
        )


class MobileVikingsConfigFlow(MobileVikingsCommonFlow, ConfigFlow, domain=DOMAIN):
    """Handle a config flow for MobileVikings."""

    VERSION = 1

    def __init__(self) -> None:
        """Initialize MobileVikings Config Flow."""
        super().__init__(initial_data=DEFAULT_ENTRY_DATA)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> MobileVikingsOptionsFlow:
        """Get the options flow for this handler."""
        return MobileVikingsOptionsFlow(config_entry)

    @callback
    def finish_flow(self) -> FlowResult:
        """Create the ConfigEntry, or update it on reauth."""
        title = self.new_title or NAME
        if self.source == "reauth":
            entry = self.hass.config_entries.async_get_entry(self.context["entry_id"])
            return self.async_update_reload_and_abort(
                entry,
                data=DEFAULT_ENTRY_DATA | dict(entry.data) | dict(self.new_entry_data),
                reason="reauth_successful",
            )
        return self.async_create_entry(
            title=title,
            data=DEFAULT_ENTRY_DATA | self.new_entry_data,
        )

    async def async_step_user(self, user_input: dict | None = None) -> FlowResult:
        """Handle a flow initialized by the user."""
        return await self.async_step_connection_init()

    async def async_step_reauth(self, entry_data: dict) -> FlowResult:
        """Handle re-authentication."""
        self.new_entry_data = MobileVikingsConfigEntryData(
            **{
                k: entry_data.get(k)
                for k in MobileVikingsConfigEntryData.__annotations__
            }
        )
        platform = entry_data.get("mobile_platform", MOBILE_VIKINGS)
        if platform == JIM_MOBILE:
            return await self.async_step_jim_login()
        return await self.async_step_mv_login_method()

    async def async_step_reauth_confirm(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Needed by HA reauth flow — delegate to platform-specific step."""
        entry = self.hass.config_entries.async_get_entry(self.context["entry_id"])
        platform = (
            entry.data.get("mobile_platform", MOBILE_VIKINGS)
            if entry
            else MOBILE_VIKINGS
        )
        if platform == JIM_MOBILE:
            return await self.async_step_jim_login()
        return await self.async_step_mv_login_method()
