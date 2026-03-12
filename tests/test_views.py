from django.test import RequestFactory, TestCase, override_settings

from django_llms_txt.views import LLMSFullTxtView, LLMSTxtView


@override_settings(
    LLMS_TXT={
        "SITE_NAME": "View Test",
        "DESCRIPTION": "Testing views.",
        "SITE_URL": "https://example.com",
        "SECTIONS": [
            {
                "title": "Pages",
                "links": [{"name": "Home", "url": "/", "description": "Homepage"}],
            }
        ],
        "FULL_TEXT": True,
    }
)
class LLMSTxtViewTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_llms_txt_view(self):
        request = self.factory.get("/llms.txt")
        response = LLMSTxtView.as_view()(request)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/plain; charset=utf-8")
        content = response.content.decode()
        self.assertIn("# View Test", content)
        self.assertIn("> Testing views.", content)
        self.assertIn("- [Home](https://example.com/): Homepage", content)

    def test_llms_full_txt_view(self):
        request = self.factory.get("/llms-full.txt")
        response = LLMSFullTxtView.as_view()(request)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/plain; charset=utf-8")
        content = response.content.decode()
        self.assertIn("# View Test", content)
