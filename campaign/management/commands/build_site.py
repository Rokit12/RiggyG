"""Render the site to plain static files for GitHub Pages (or any static host).

    python manage.py build_site            # writes ./docs
    python manage.py build_site --out site # writes ./site
"""
import shutil
from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles import finders
from django.core.management.base import BaseCommand
from django.test import RequestFactory

from campaign.views import home

ASSETS = [
    "campaign/css/site.css",
    "campaign/js/countdown.js",
    "campaign/img/gachagua.jpg",
]


class Command(BaseCommand):
    help = "Build a static copy of the site (index.html + static/) for GitHub Pages."

    def add_arguments(self, parser):
        parser.add_argument("--out", default="docs", help="Output folder (default: docs)")

    def handle(self, *args, **opts):
        out = Path(settings.BASE_DIR) / opts["out"]
        if out.exists():
            shutil.rmtree(out)
        (out / "static").mkdir(parents=True)

        request = RequestFactory().get("/")
        html = home(request).content.decode("utf-8")

        # Make asset links relative so the site works at username.github.io/repo-name/
        prefix = settings.STATIC_URL if settings.STATIC_URL.startswith("/") else "/" + settings.STATIC_URL
        html = html.replace(f'"{prefix}', '"static/').replace(f"'{prefix}", "'static/")
        (out / "index.html").write_text(html, encoding="utf-8")

        for rel in ASSETS:
            src = finders.find(rel)
            if not src:
                self.stderr.write(self.style.ERROR(f"Missing static file: {rel}"))
                continue
            dest = out / "static" / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)

        # Tell GitHub Pages not to run Jekyll over the output
        (out / ".nojekyll").write_text("")
        # Friendly 404 that sends visitors home
        (out / "404.html").write_text(
            '<!DOCTYPE html><meta charset="utf-8"><title>Page not found</title>'
            '<meta http-equiv="refresh" content="0; url=./">'
            '<p>Page not found. <a href="./">Go to the home page</a>.</p>',
            encoding="utf-8",
        )
        self.stdout.write(self.style.SUCCESS(f"Static site written to {out}"))
