from django.http import HttpResponse
from django.views import View

from .builders import LLMSBuilder


class LLMSTxtView(View):
    """Serve the llms.txt file."""

    def get(self, request):
        builder = LLMSBuilder()
        content = builder.build()
        return HttpResponse(content, content_type="text/plain; charset=utf-8")


class LLMSFullTxtView(View):
    """Serve the llms-full.txt file."""

    def get(self, request):
        builder = LLMSBuilder()
        content = builder.build_full()
        return HttpResponse(content, content_type="text/plain; charset=utf-8")
