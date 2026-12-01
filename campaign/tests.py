from django.test import TestCase
from django.urls import reverse

from .models import Pledge


class HomePageTests(TestCase):
    def test_home_renders_seeded_content(self):
        resp = self.client.get(reverse("campaign:home"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Rigathi Gachagua")
        self.assertContains(resp, "Scrap the Housing Levy")
        self.assertContains(resp, "independent supporters’ site")
        self.assertContains(resp, "gachagua.jpg")

    def test_build_site_writes_relative_static_files(self):
        import io
        import tempfile
        from pathlib import Path
        from django.core.management import call_command
        from django.test import override_settings

        with tempfile.TemporaryDirectory() as tmp, override_settings(BASE_DIR=Path(tmp)):
            call_command("build_site", out="out", stdout=io.StringIO())
            html = (Path(tmp) / "out" / "index.html").read_text(encoding="utf-8")
            self.assertIn('src="static/campaign/img/gachagua.jpg"', html)
            self.assertNotIn('"/static/', html)
            self.assertTrue((Path(tmp) / "out" / "static/campaign/css/site.css").exists())
            self.assertTrue((Path(tmp) / "out" / ".nojekyll").exists())

    def test_unpublished_pledge_hidden(self):
        Pledge.objects.filter(icon="farm").update(published=False)
        resp = self.client.get(reverse("campaign:home"))
        self.assertNotContains(resp, "Back farmers")
