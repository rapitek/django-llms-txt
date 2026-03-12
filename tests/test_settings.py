from django.test import TestCase, override_settings

from django_llms_txt.settings import DEFAULTS, get_config


class SettingsTest(TestCase):
    def test_defaults_without_user_config(self):
        config = get_config()
        self.assertEqual(config["SITE_NAME"], "")
        self.assertEqual(config["SECTIONS"], [])
        self.assertEqual(config["AUTO_SECTIONS"], [])
        self.assertFalse(config["FULL_TEXT"])

    @override_settings(
        LLMS_TXT={
            "SITE_NAME": "Custom Site",
            "FULL_TEXT": True,
        }
    )
    def test_user_config_overrides_defaults(self):
        config = get_config()
        self.assertEqual(config["SITE_NAME"], "Custom Site")
        self.assertTrue(config["FULL_TEXT"])
        # Non-overridden defaults should still be present
        self.assertEqual(config["SECTIONS"], [])
        self.assertEqual(config["DESCRIPTION"], "")

    def test_all_default_keys_present(self):
        expected_keys = {
            "SITE_NAME",
            "SITE_URL",
            "DESCRIPTION",
            "SECTIONS",
            "AUTO_SECTIONS",
            "FULL_TEXT",
            "EXCLUDE_PATTERNS",
        }
        self.assertEqual(set(DEFAULTS.keys()), expected_keys)
