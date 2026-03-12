# Example: Add to your Django settings.py

INSTALLED_APPS = [
    # ... your apps
    "django_llms_txt",
]

LLMS_TXT = {
    "SITE_NAME": "My Django Project",
    "SITE_URL": "https://example.com",
    "DESCRIPTION": "A brief description of your website for AI assistants.",
    # Static sections — manually define links
    "SECTIONS": [
        {
            "title": "Documentation",
            "links": [
                {
                    "name": "Getting Started",
                    "url": "/docs/getting-started/",
                    "description": "Quick start guide for new users",
                },
                {
                    "name": "API Reference",
                    "url": "/docs/api/",
                    "description": "Complete API documentation",
                },
            ],
        },
        {
            "title": "Company",
            "links": [
                {"name": "About Us", "url": "/about/"},
                {"name": "Contact", "url": "/contact/"},
            ],
        },
    ],
    # Auto-generated sections — reads from Django models
    "AUTO_SECTIONS": [
        {
            "title": "Blog Posts",
            "model": "blog.Post",
            "filter": {"status": "published"},
            "ordering": ["-published_date"],
            "name_field": "title",
            "url_method": "get_absolute_url",
            "description_field": "excerpt",
            "full_text_field": "content",  # Used in llms-full.txt
            "limit": 50,
        },
    ],
    # Set to True to also serve /llms-full.txt
    "FULL_TEXT": True,
}
