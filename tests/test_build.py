"""Content-to-page smoke tests, without adding demo entries to the repository."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import build


class SiteTest(unittest.TestCase):
    def test_initial_site(self):
        page = build.render()
        for anchor in ("main", "home", "research", "works", "people", "news", "join"):
            self.assertIn(f'id="{anchor}"', page)
        site = build.load(build.BASE / "content" / "site.json")
        self.assertIn(build.esc(site["name"]), page)
        self.assertIn(build.esc(site["headline"]), page)
        self.assertIn(f'<p class="section-intro">{build.esc(site["works"])}</p>', page)
        for work in build.collection("works"):
            self.assertIn(build.esc(work["title"]), page)
        self.assertLess(page.index('id="research"'), page.index('id="people"'))
        self.assertLess(page.index('id="people"'), page.index('id="works"'))
        self.assertLess(page.index('href="#people"'), page.index('href="#works"'))
        header = page.split('<header class="top">', 1)[1].split("</header>", 1)[0]
        self.assertIn(f'<p class="affiliation">{build.esc(site["affiliation"])}</p>', header)
        self.assertEqual(page.count('class="affiliation"'), 1)
        self.assertIn('<a href="#works">Works</a>', header)
        self.assertIn("Selective attention", page)
        self.assertIn("rotate(-45deg)", page)
        self.assertIn("font-size:2.7rem", page)
        self.assertIn(".hero .wrap > div > .kicker{font-size:1.2rem", page)
        self.assertIn(f'mailto:{build.esc(site["email"])}', page)
        self.assertIn('Email the lab', page)


    def test_editor_changes_reach_site(self):
        data = {
            "works": [{"title": "Test Paper", "authors": "Test Authors", "year": 2026, "venue": "Test Journal", "summary": "Example.", "link": "https://example.org/paper", "resource_url": "https://example.org/data"}],
            "people": [{"name": "Test Member", "role": "RA", "group": "Graduate Students", "bio": "Example <tag>."}],
            "projects": [{"title": "Test Project", "area": "Methods", "summary": "Example."}],
            "news": [
                {"title": "Older test", "date": "2026-01-01", "summary": "Example."},
                {"title": "Latest test", "date": "2026-03-01", "summary": "Example."}
            ]
        }
        with patch.object(build, "collection", side_effect=lambda name: data[name]):
            page = build.render()
        self.assertIn("Test Member", page)
        self.assertIn("Test Paper", page)
        self.assertIn('href="https://example.org/data"', page)
        self.assertIn("<details><summary>", page)
        self.assertIn("Example &lt;tag&gt;.", page)
        self.assertIn("Test Project", page)
        self.assertLess(page.index("Latest test"), page.index("Older test"))
        self.assertIn('datetime="2026-03-01"', page)

    def test_empty_opportunity_is_hidden(self):
        original_load = build.load
        def edited_site(path):
            item = original_load(path)
            if path.name == "site.json":
                item.update(opportunity="", opportunity_url="")
            return item
        with patch.object(build, "load", side_effect=edited_site):
            page = build.render()
        self.assertNotIn('<aside class="opportunity">', page)

    def test_opportunity_only_appears_when_set(self):
        original_load = build.load
        def edited_site(path):
            item = original_load(path)
            if path.name == "site.json":
                item.update(opportunity="Sample opportunity", opportunity_url="https://example.org/info")
            return item
        with patch.object(build, "load", side_effect=edited_site):
            page = build.render()
        self.assertIn("Sample opportunity", page)
        self.assertIn('href="https://example.org/info"', page)

    def test_media_path_works_under_project_subpath(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / "media").mkdir()
            (path / "media" / "lab image.jpg").touch()
            with patch.object(build, "BASE", path):
                mark = build.portrait({"name": "Test Person", "photo": "/media/lab image.jpg"})
            self.assertIn('src="media/lab%20image.jpg"', mark)

    def test_link_requires_https(self):
        with self.assertRaisesRegex(ValueError, "HTTPS"):
            build.public_url("file:///some-local-path")
