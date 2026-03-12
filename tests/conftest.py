import django
from django.conf import settings


def pytest_configure():
    settings.configure(
        DATABASES={
            "default": {
                "ENGINE": "django.db.backends.sqlite3",
                "NAME": ":memory:",
            }
        },
        INSTALLED_APPS=[
            "django.contrib.contenttypes",
            "django.contrib.auth",
            "django_llms_txt",
        ],
        ROOT_URLCONF="django_llms_txt.urls",
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
    )
    django.setup()
