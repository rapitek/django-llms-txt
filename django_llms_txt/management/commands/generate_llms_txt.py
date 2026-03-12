import os

from django.core.management.base import BaseCommand

from django_llms_txt.builders import LLMSBuilder
from django_llms_txt.settings import get_config


class Command(BaseCommand):
    help = "Generate llms.txt (and optionally llms-full.txt) static files."

    def add_arguments(self, parser):
        parser.add_argument(
            "--output",
            default=".",
            help="Output directory for generated files (default: current directory)",
        )

    def handle(self, *args, **options):
        output_dir = options["output"]
        os.makedirs(output_dir, exist_ok=True)

        config = get_config()
        builder = LLMSBuilder(config)

        # Generate llms.txt
        llms_path = os.path.join(output_dir, "llms.txt")
        content = builder.build()
        with open(llms_path, "w", encoding="utf-8") as f:
            f.write(content)
        self.stdout.write(self.style.SUCCESS(f"Generated {llms_path}"))

        # Generate llms-full.txt if enabled
        if config.get("FULL_TEXT"):
            full_path = os.path.join(output_dir, "llms-full.txt")
            full_content = builder.build_full()
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(full_content)
            self.stdout.write(self.style.SUCCESS(f"Generated {full_path}"))
