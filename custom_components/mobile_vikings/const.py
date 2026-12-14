"""Constants used by MobileVikings."""

from datetime import timedelta
import json
import logging
from pathlib import Path
from typing import Final

from homeassistant.const import Platform

_LOGGER = logging.getLogger(__name__)

PLATFORMS: Final = [Platform.SENSOR, Platform.BINARY_SENSOR]

ATTRIBUTION: Final = "Data provided by MobileVikings"

# Date and time format used in the Mobile Vikings API responses
DATETIME_FORMAT = "%Y-%m-%dT%H:%M:%S%z"

MOBILE_VIKINGS = "Mobile Vikings"
JIM_MOBILE = "Jim Mobile"

# Client ID for OAuth2 authentication FPID2.2.MCaIbSP%2FL5s3sb2U72khFTgLJ68VabpnVuB6HzKd494%3D.1737890525
CLIENT_ID = "orIbwDyPep4Cju3CksWC4AXiIezY6JVHDix8I9pL"

# Client secret for OAuth2 authentication
CLIENT_SECRET = "QquFECtjqYev6DgApjrBsOzTPFwCEv8DTBQOBMSNs77YtwIzxPGagNhDpwwt8wxOwP8B4nd4gCTvVZfuWccTfKCPSh1xVruqHjrFBs1fH4Y8lSSRcw7PPL1QlcZwAY24"

CLIENT_SECRET_TAG = "client_secret"

CLIENT_SECRET_TAG_JIMMOBILE = "grant_type"
CLIENT_SECRET_VALUE_JIMMOBILE = "password"
CLIENT_ID_JIMMOBILE = "JIM"

# Base URL for the Mobile Vikings API
BASE_URL = "https://uwa.mobilevikings.be/latest/mv"

# Base URL for the JimMobile API
BASE_URL_JIMMOBILE = "https://uwa.mobilevikings.be/jim"

# OAuth2 / OIDC endpoints for Mobile Vikings (authorization code flow with PKCE)
OAUTH2_AUTHORIZE_URL = "https://auth.mobilevikings.be/oauth2/v1/apps/authorize"
OAUTH2_TOKEN_URL = "https://auth.mobilevikings.be/oauth2/v1/apps/token"
OAUTH2_SCOPES = "openid offline_access uwa:account"
OAUTH2_CLIENT_ID = "UGV1YzEzNWR4Z0lnb1J0RG8wVXFTc3dzNzFVR3A2cm86VFBBM05TcDY3YTV5c1lzTk91aEM1RllVRmpVUXZC"
OAUTH2_REDIRECT_URI = "https://my.home-assistant.io/redirect/oauth"

COORDINATOR_UPDATE_INTERVAL = timedelta(minutes=15)
CONNECTION_RETRY = 5
REQUEST_TIMEOUT = 20
WEBSITE = "https://mobilevikings.be/nl/my-viking"
WEBSITE_JIMMOBILE = "https://jimmobile.be/nl/"

CARD_FILENAME = "mobile-vikings-card.js"
CARD_URL = "/mobile_vikings/mobile-vikings-card.js"
ICON_FILENAME = "icon.png"
ICON_URL = "/mobile_vikings/icon.png"
JIM_ICON_FILENAME = "jimmobile.png"
JIM_ICON_URL = "/mobile_vikings/jimmobile.png"
CARD_REGISTERED = "card_registered"

DEFAULT_ICON = "mdi:help-circle-outline"

manifestfile = Path(__file__).parent / "manifest.json"
with open(manifestfile) as json_file:
    manifest_data = json.load(json_file)

DOMAIN = manifest_data.get("domain")
NAME = manifest_data.get("name")
VERSION = manifest_data.get("version")
ISSUEURL = manifest_data.get("issue_tracker")
STARTUP = f"""
-------------------------------------------------------------------
{NAME}
Version: {VERSION}
This is a custom component
If you have any issues with this you need to open an issue here:
{ISSUEURL}
-------------------------------------------------------------------
"""
