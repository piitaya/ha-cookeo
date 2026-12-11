"""Constants for the Cookeo integration."""

import logging

DOMAIN = "cookeo"

LOGGER = logging.getLogger(__package__)

MANUFACTURER = "Moulinex"

CONF_APPLIANCE = "appliance"
CONF_PROFILE_PERIMETER = "profile_perimeter"
CONF_REGION = "region"
CONF_TOKENS = "tokens"

CREDENTIALS_RENEWAL_MARGIN = 300

REPLACED_ISSUE_ID = "replaced_by_moulinex"
REPLACED_LEARN_MORE_URL = "https://github.com/piitaya/ha-cookeo#switching-to-moulinex"
MOULINEX_MARKETPLACE_URL = "https://my.home-assistant.io/redirect/marketplace_repository/?owner=piitaya&repository=ha-moulinex&category=integration"
