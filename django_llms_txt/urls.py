from django.urls import path

from .views import LLMSFullTxtView, LLMSTxtView

urlpatterns = [
    path("llms.txt", LLMSTxtView.as_view(), name="llms_txt"),
    path("llms-full.txt", LLMSFullTxtView.as_view(), name="llms_full_txt"),
]
