from django.test import TestCase, override_settings

from django_llms_txt.builders import LLMSBuilder


class LLMSBuilderTest(TestCase):
    def test_empty_config(self):
        builder = LLMSBuilder(config={})
        result = builder.build()
        self.assertEqual(result, "")

    def test_site_name_and_description(self):
        config = {
            "SITE_NAME": "Test Site",
            "DESCRIPTION": "A test website.",
        }
        builder = LLMSBuilder(config=config)
        result = builder.build()
        self.assertIn("# Test Site", result)
        self.assertIn("> A test website.", result)

    def test_static_section(self):
        config = {
            "SITE_NAME": "Test Site",
            "SITE_URL": "https://example.com",
            "SECTIONS": [
                {
                    "title": "Docs",
                    "links": [
                        {
                            "name": "Getting Started",
                            "url": "/docs/start/",
                            "description": "Quick start guide",
                        },
                        {
                            "name": "API Reference",
                            "url": "https://api.example.com/docs/",
                        },
                    ],
                }
            ],
        }
        builder = LLMSBuilder(config=config)
        result = builder.build()
        self.assertIn("## Docs", result)
        self.assertIn(
            "- [Getting Started](https://example.com/docs/start/): Quick start guide",
            result,
        )
        # Absolute URLs should not be prefixed
        self.assertIn(
            "- [API Reference](https://api.example.com/docs/)", result
        )

    def test_multiple_sections(self):
        config = {
            "SITE_NAME": "My Site",
            "SITE_URL": "https://example.com",
            "SECTIONS": [
                {
                    "title": "Section A",
                    "links": [{"name": "Link A", "url": "/a/"}],
                },
                {
                    "title": "Section B",
                    "links": [{"name": "Link B", "url": "/b/"}],
                },
            ],
        }
        builder = LLMSBuilder(config=config)
        result = builder.build()
        self.assertIn("## Section A", result)
        self.assertIn("## Section B", result)
        self.assertIn("- [Link A](https://example.com/a/)", result)
        self.assertIn("- [Link B](https://example.com/b/)", result)

    def test_link_without_description(self):
        config = {
            "SITE_URL": "https://example.com",
            "SECTIONS": [
                {
                    "title": "Links",
                    "links": [{"name": "Home", "url": "/"}],
                }
            ],
        }
        builder = LLMSBuilder(config=config)
        result = builder.build()
        self.assertIn("- [Home](https://example.com/)", result)
        # Should NOT have a trailing colon
        self.assertNotIn(": ", result.split("- [Home]")[1].split("\n")[0])

    def test_site_url_trailing_slash_handling(self):
        config = {
            "SITE_URL": "https://example.com/",
            "SECTIONS": [
                {
                    "title": "Links",
                    "links": [{"name": "About", "url": "/about/"}],
                }
            ],
        }
        builder = LLMSBuilder(config=config)
        result = builder.build()
        # Should not have double slashes
        self.assertIn("https://example.com/about/", result)
        self.assertNotIn("https://example.com//about/", result)

    def test_build_full(self):
        config = {
            "SITE_NAME": "Full Site",
            "DESCRIPTION": "Full description.",
            "SECTIONS": [
                {
                    "title": "Pages",
                    "links": [{"name": "Home", "url": "/"}],
                }
            ],
        }
        builder = LLMSBuilder(config=config)
        result = builder.build_full()
        self.assertIn("# Full Site", result)
        self.assertIn("> Full description.", result)
        self.assertIn("## Pages", result)


class LLMSBuilderSettingsIntegrationTest(TestCase):
    @override_settings(
        LLMS_TXT={
            "SITE_NAME": "Settings Test",
            "DESCRIPTION": "From Django settings.",
        }
    )
    def test_reads_from_django_settings(self):
        builder = LLMSBuilder()
        result = builder.build()
        self.assertIn("# Settings Test", result)
        self.assertIn("> From Django settings.", result)
