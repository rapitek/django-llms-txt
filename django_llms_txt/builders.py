from django.apps import apps

from .settings import get_config


class LLMSBuilder:
    """Builds llms.txt content following the llmstxt.org specification."""

    def __init__(self, config=None):
        self.config = config or get_config()

    def build(self):
        """Build the llms.txt content string."""
        lines = []

        # Title
        site_name = self.config.get("SITE_NAME", "")
        if site_name:
            lines.append(f"# {site_name}")
            lines.append("")

        # Description
        description = self.config.get("DESCRIPTION", "")
        if description:
            lines.append(f"> {description}")
            lines.append("")

        # Static sections
        for section in self.config.get("SECTIONS", []):
            lines.extend(self._build_section(section))

        # Auto-generated sections from models
        for auto_section in self.config.get("AUTO_SECTIONS", []):
            lines.extend(self._build_auto_section(auto_section))

        return "\n".join(lines)

    def build_full(self):
        """Build the llms-full.txt content with expanded descriptions."""
        lines = []

        site_name = self.config.get("SITE_NAME", "")
        if site_name:
            lines.append(f"# {site_name}")
            lines.append("")

        description = self.config.get("DESCRIPTION", "")
        if description:
            lines.append(f"> {description}")
            lines.append("")

        for section in self.config.get("SECTIONS", []):
            lines.extend(self._build_section(section, full=True))

        for auto_section in self.config.get("AUTO_SECTIONS", []):
            lines.extend(self._build_auto_section(auto_section, full=True))

        return "\n".join(lines)

    def _build_section(self, section, full=False):
        """Build lines for a static section."""
        lines = []
        title = section.get("title", "")
        if title:
            lines.append(f"## {title}")
            lines.append("")

        for link in section.get("links", []):
            lines.append(self._format_link(link))

        if lines:
            lines.append("")
        return lines

    def _build_auto_section(self, section, full=False):
        """Build lines for an auto-generated section from a Django model."""
        lines = []
        title = section.get("title", "")
        if title:
            lines.append(f"## {title}")
            lines.append("")

        model_path = section.get("model", "")
        if not model_path:
            return lines

        try:
            app_label, model_name = model_path.rsplit(".", 1)
            model_class = apps.get_model(app_label, model_name)
        except (ValueError, LookupError):
            return lines

        queryset = model_class.objects.all()

        # Apply filters
        filters = section.get("filter", {})
        if filters:
            queryset = queryset.filter(**filters)

        # Apply ordering
        ordering = section.get("ordering", None)
        if ordering:
            if isinstance(ordering, str):
                ordering = [ordering]
            queryset = queryset.order_by(*ordering)

        # Apply limit
        limit = section.get("limit", None)
        if limit:
            queryset = queryset[:limit]

        name_field = section.get("name_field", "title")
        url_method = section.get("url_method", "get_absolute_url")
        description_field = section.get("description_field", "")
        full_text_field = section.get("full_text_field", "")
        site_url = self.config.get("SITE_URL", "").rstrip("/")

        for obj in queryset:
            name = getattr(obj, name_field, str(obj))

            # Get URL
            url = ""
            if hasattr(obj, url_method) and callable(getattr(obj, url_method)):
                url = getattr(obj, url_method)()
            elif hasattr(obj, url_method):
                url = getattr(obj, url_method)

            if url and site_url and not url.startswith("http"):
                url = f"{site_url}{url}"

            # Get description
            desc = ""
            if description_field:
                desc = getattr(obj, description_field, "")

            link_data = {"name": name, "url": url}
            if desc:
                link_data["description"] = desc

            lines.append(self._format_link(link_data))

            # Full text mode: include body content
            if full and full_text_field:
                body = getattr(obj, full_text_field, "")
                if body:
                    lines.append("")
                    lines.append(str(body))
                    lines.append("")

        if lines:
            lines.append("")
        return lines

    def _format_link(self, link):
        """Format a single link entry per the llms.txt spec."""
        name = link.get("name", "")
        url = link.get("url", "")
        description = link.get("description", "")

        site_url = self.config.get("SITE_URL", "").rstrip("/")
        if url and site_url and not url.startswith("http"):
            url = f"{site_url}{url}"

        if description:
            return f"- [{name}]({url}): {description}"
        return f"- [{name}]({url})"
