from django.conf import settings

DEFAULTS = {
    "SITE_NAME": "",
    "SITE_URL": "",
    "DESCRIPTION": "",
    "SECTIONS": [],
    "AUTO_SECTIONS": [],
    "FULL_TEXT": False,
    "EXCLUDE_PATTERNS": [],
}


def get_config():
    """Return the merged LLMS_TXT settings with defaults."""
    user_config = getattr(settings, "LLMS_TXT", {})
    config = {**DEFAULTS, **user_config}
    return config
