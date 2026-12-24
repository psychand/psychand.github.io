"""Content-to-page smoke tests, without adding demo entries to the repository."""
import html
import re
import struct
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
        archive = build.render_pages()["works.html"]
        for work in build.collection("works"):
            self.assertIn(build.esc(work["title"]), archive)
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

    def test_page_descriptions(self):
        entries = {
            "projects": [{"title": "Project", "area": "Methods",
                          "brief_summary": 'A "test" & a $5 reward < $10.', "summary": "Long description."}],
            "news": [{"title": "Conference", "date": "2026-01-01", "brief_summary": "  ",
                      "summary": "Read **our** [poster](https://example.org).\n\nMore news."}],
            "works": [{"title": "Methods & measures", "year": 2026,
                       "authors": "Author", "venue": "Journal", "link": "https://example.org"}],
            "people": [],
        }
        with patch.object(build, "collection", side_effect=entries.__getitem__):
            pages = build.render_pages()
        descriptions = {}
        for name, page in pages.items():
            with self.subTest(name=name):
                tags = re.findall(r'<meta name="description" content="([^"]*)">', page)
                self.assertEqual(len(tags), 1)
                descriptions[name] = html.unescape(tags[0])
                self.assertTrue(descriptions[name].strip())
                self.assertLessEqual(len(descriptions[name]), 190)
        self.assertEqual(len(set(descriptions.values())), len(pages))
        for kind, expected in (
            ("projects", 'A "test" & a $5 reward < $10.'),
            ("news", "Read our poster. More news."),
            ("works", "Methods & measures"),
        ):
            filename = build.detail_name(kind, entries[kind][0])
            self.assertEqual(descriptions[filename], expected)
        site = build.load(build.BASE / "content" / "site.json")
        self.assertIn(f'<p class="lede">{build.esc(site["intro"])}</p>', pages["index.html"])

    def test_description_shortening_and_escaping(self):
        sentence = "Several processes can influence how people perform on a single task."
        self.assertEqual(build.meta_description(sentence + " More" * 60, "Title"), sentence)
        short = build.meta_description("task " * 90, "Title")
        self.assertLessEqual(len(short), 190)
        self.assertTrue(short.endswith("task…"))
        self.assertEqual(build.meta_description('"><img src=x>', "Title"), "&quot;&gt;&lt;img src=x&gt;")
        self.assertEqual(build.meta_description("x" * 300, "A & B"), "A &amp; B")

    def test_sharing_metadata_in_built_pages(self):
        root = "https://psychand.github.io/"
        with tempfile.TemporaryDirectory() as tmp:
            with patch("sys.argv", ["build.py", "--output", tmp]):
                build.main()
            output = Path(tmp)
            image = output / "hand-lab-share.png"
            png = image.read_bytes()
            self.assertEqual(png, (build.BASE / image.name).read_bytes())
            self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack(">II", png[16:24]), (1200, 630))
            for page in output.glob("*.html"):
                with self.subTest(page=page.name):
                    head = page.read_text(encoding="utf-8").split("</head>", 1)[0]
                    tags = re.findall(r'<meta property="og:([^"]+)" content="([^"]*)">', head)
                    og = dict(tags)
                    self.assertEqual(len(tags), len(og))
                    self.assertEqual(og["url"], root if page.name == "index.html" else root + page.name)
                    self.assertEqual(og["title"], re.search(r"<title>(.*?)</title>", head, re.S)[1])
                    self.assertEqual(og["description"], re.search(r'<meta name="description" content="([^"]*)">', head)[1])
                    self.assertEqual(og["type"], "website")
                    self.assertEqual(og["image"], root + image.name)
                    self.assertEqual(og["image:type"], "image/png")
                    self.assertEqual((og["image:width"], og["image:height"]), ("1200", "630"))
                    self.assertIn("HAND Lab", og["image:alt"])
                    self.assertIn('<meta name="twitter:card" content="summary_large_image">', head)

    def test_sharing_follows_new_and_edited_posts(self):
        post = {"_stem": "Spring update", "date": "2027-01-01", "title": 'A & B "study"',
                "summary": "Our **first** update."}
        data = {"projects": [], "works": [], "people": [], "news": [post]}
        filename = build.detail_name("news", post)
        with patch.object(build, "collection", side_effect=data.__getitem__):
            original = build.render_pages()[filename]
            post.update(title="New <results>", brief_summary='A "second" update & more.')
            revised = build.render_pages()[filename]
        for page in (original, revised):
            self.assertIn(f'<meta property="og:url" content="https://psychand.github.io/{filename}">', page)
        self.assertIn('property="og:title" content="A &amp; B &quot;study&quot; | ', original)
        self.assertIn('property="og:description" content="Our first update."', original)
        self.assertIn('property="og:title" content="New &lt;results&gt; | ', revised)
        self.assertIn('property="og:description" content="A &quot;second&quot; update &amp; more."', revised)

    def test_tab_and_bookmark_icons(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("sys.argv", ["build.py", "--output", tmp]):
                build.main()
            output = Path(tmp)
            ico = (output / "favicon.ico").read_bytes()
            self.assertEqual(ico, (build.BASE / "favicon.ico").read_bytes())
            # The ICO directory has a six-byte header and one 16-byte entry per size.
            self.assertEqual(struct.unpack_from("<HHH", ico), (0, 1, 3))
            for index, size in enumerate((16, 32, 48)):
                width, height, length, offset = struct.unpack_from("<BB6xII", ico, 6 + index * 16)
                self.assertEqual((width, height), (size, size))
                self.assertGreater(length, 0)
                self.assertLessEqual(offset + length, len(ico))
            for name, size in (("favicon-192.png", 192), ("apple-touch-icon.png", 180)):
                png = (output / name).read_bytes()
                self.assertEqual(png, (build.BASE / name).read_bytes())
                self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(struct.unpack_from(">II", png, 16), (size, size))
            for page in output.glob("*.html"):
                with self.subTest(page=page.name):
                    head = page.read_text(encoding="utf-8").split("</head>", 1)[0]
                    self.assertIn('<link rel="icon" href="favicon.ico" sizes="16x16 32x32 48x48">', head)
                    self.assertIn('<link rel="icon" href="favicon-192.png" type="image/png" sizes="192x192">', head)
                    self.assertIn('<link rel="apple-touch-icon" href="apple-touch-icon.png" sizes="180x180">', head)

    def test_shared_header_logo_in_preview(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("sys.argv", ["build.py", "--output", tmp]):
                build.main()
            output = Path(tmp)
            logo = output / "hand-logo-web.png"
            self.assertEqual(logo.read_bytes(), (build.BASE / logo.name).read_bytes())
            self.assertLess(logo.stat().st_size, (build.BASE / "hand-logo.png").stat().st_size)
            self.assertFalse((output / "hand-logo.png").exists())
            self.assertTrue((output / "index.html").is_file())
            for page in output.glob("*.html"):
                with self.subTest(page=page.name):
                    markup = page.read_text(encoding="utf-8")
                    self.assertIn(f'class="mark" src="{logo.name}"', markup)
                    self.assertNotIn("data:image/png;base64,", markup)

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
            pages = build.render_pages()
        page = pages["index.html"]
        self.assertIn("Test Member", page)
        self.assertIn("Test Paper", page)
        self.assertNotIn('href="https://example.org/data"', page)
        self.assertIn('href="https://example.org/data"', pages[build.detail_name("works", data["works"][0])])
        self.assertIn("<details><summary>", page)
        self.assertIn("Example &lt;tag&gt;.", page)
        self.assertIn("Test Project", page)
        self.assertLess(page.index("Latest test"), page.index("Older test"))
        self.assertIn('datetime="2026-03-01"', page)
        self.assertIn('datetime="2026-03-01"', pages["news.html"])

    def test_featured_posts_and_archives(self):
        projects = [
            {"title": f"Project {i}", "area": "Methods", "summary": "Summary",
             "order": i, "featured": i in (1, 3, 5)}
            for i in range(6)
        ]
        news = [
            {"title": f"News {i}", "date": f"2026-01-{i+1:02}", "summary": "Update"}
            for i in range(5)
        ]
        works = [
            {"title": f"Work {i}", "authors": "Author", "year": 2020+i, "venue": "Venue",
             "summary": "Summary", "link": "https://example.org", "featured": i in (0, 2, 4)}
            for i in range(5)
        ]
        data = {"projects": projects, "news": news, "works": works, "people": []}
        with patch.object(build, "collection", side_effect=lambda name: data[name]):
            pages = build.render_pages()
        for kind, records, shown, archive in (
            ("projects", projects, {1, 3, 5}, "research.html"),
            ("news", news, {2, 3, 4}, "news.html"),
            ("works", works, {0, 2, 4}, "works.html"),
        ):
            for i, record in enumerate(records):
                filename = build.detail_name(kind, record)
                self.assertIn(filename, pages)
                self.assertIn(filename, pages[archive])
                self.assertEqual(filename in pages["index.html"], i in shown)
                self.assertIn("index.html#home", pages[filename])
            self.assertIn(f'href="{archive}"', pages["index.html"])
        self.assertEqual(build.featured([{"title": str(i)} for i in range(4)]),
                         [{"title": str(i)} for i in range(3)])

    def test_post_action_names_follow_title_edits(self):
        project = {"title": "Project", "_stem": "project", "area": "Methods",
                   "summary": "A task.", "photos": [{"image": "/media/task.png", "alt": "Task diagram"}]}
        work = {"title": "Paper", "_stem": "paper", "authors": "Author", "year": 2026,
                "venue": "Journal", "summary": "A study.", "link": "https://example.org/paper"}
        data = {"projects": [project], "works": [work], "people": [], "news": []}
        project_page = build.detail_name("projects", project)
        work_page = build.detail_name("works", work)
        with patch.object(build, "collection", side_effect=data.__getitem__), \
                patch.object(build, "media_src", return_value="media/task.png"):
            for suffix in ("", ' "A & B" <revised>'):
                project["title"] = "Project" + suffix
                work["title"] = "Paper" + suffix
                pages = build.render_pages()
                for entry, target, archive in ((project, project_page, "research.html"),
                                               (work, work_page, "works.html")):
                    title = html.escape(entry["title"])
                    details = f'href="{target}" aria-label="View details for {title}"'
                    for name in ("index.html", archive):
                        with self.subTest(page=name, title=title):
                            self.assertIn(f'{details}>View details <span aria-hidden="true">→</span>', pages[name])
                            if entry is project:
                                self.assertIn(f'{details}><img src="media/task.png" alt="Task diagram"', pages[name])
                for name in ("index.html", "works.html", work_page):
                    self.assertIn(f'href="https://example.org/paper" aria-label="Open work for '
                                  f'{html.escape(work["title"])}">Open work</a>', pages[name])
                self.assertNotIn("View details for", pages[project_page])

    def test_optional_photos_and_additional_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "media").mkdir()
            for name in ("first.jpg", "chosen photo.png", "third.gif"):
                (base / "media" / name).touch()
            entry = {
                "title": "Example", "area": "Methods", "summary": "Post text",
                "link": "https://example.org/main", "link_label": "Main link",
                "additional_links": [{"label": "Extra <link>", "url": "https://example.org/extra"}],
                "photos": [
                    {"image": "/media/first.jpg", "alt": "First"},
                    {"image": "/media/chosen photo.png", "alt": "Chosen <photo>", "featured": True,
                     "caption": "Caption & detail"},
                    {"image": "/media/third.gif", "alt": "Third"},
                ]
            }
            with patch.object(build, "BASE", base):
                card = build.post_card("projects", entry)
                detail = build.post_links("projects", entry, full=True) + build.images(entry, full=True)
                self.assertNotIn("example.org/extra", card)
                self.assertIn("example.org/extra", detail)
                self.assertIn("Extra &lt;link&gt;", detail)
                self.assertIn("media/chosen%20photo.png", card)
                self.assertNotIn("first.jpg", card)
                self.assertNotIn("Main link", card)
                self.assertIn("Main link", detail)
                self.assertLess(card.index("Post text"), card.index("View details"))
                self.assertLess(card.index("View details"), card.index("chosen%20photo.png"))
                self.assertNotIn("Caption &amp; detail", card)
                self.assertIn("fit-contain", card)
                news = dict(entry, date="2026-03-01")
                work = dict(entry, authors="Authors", year=2026, venue="Venue")
                self.assertNotIn("<img", build.post_card("news", news))
                self.assertNotIn("<img", build.post_card("works", work))
                cropped = dict(entry, photos=[dict(entry["photos"][1], thumbnail_fit="cover")])
                self.assertIn("fit-cover", build.post_card("projects", cropped))
                self.assertIn("Chosen &lt;photo&gt;", detail)
                self.assertIn("Caption &amp; detail", detail)
                self.assertEqual(detail.count('class="post-photo slide"'), 3)
                self.assertLess(detail.index("example.org/extra"), detail.index("chosen%20photo.png"))
                self.assertLess(detail.index("chosen%20photo.png"), detail.index("first.jpg"))
                self.assertEqual(build.images({"title": "No photo"}), "")
                self.assertNotIn("slide-controls", build.images(dict(entry, photos=entry["photos"][:1]), full=True))
                self.assertIn("first.jpg", build.images(dict(entry, photos=entry["photos"][:1])))
                self.assertIn("first.jpg", build.images(dict(entry, photos=[dict(p, featured=False) for p in entry["photos"]])))
                with self.assertRaisesRegex(ValueError, "media folder"):
                    build.media_src("/media/../first.jpg")

    def test_compact_homepage_keeps_full_details(self):
        news = {"title": "News headline", "date": "2026-03-01",
                "brief_summary": "Short announcement.", "summary": "Complete **announcement** stays here.",
                "link": "https://example.org/news", "photos": []}
        project = {"title": "Project heading", "area": "Methods", "summary": "Full project discussion.",
                   "brief_summary": "Short project description.", "link": "https://example.org/project"}
        work = {"title": "Work heading", "authors": "Example Author", "year": 2026,
                "venue": "Example Journal", "summary": "Full work discussion.",
                "brief_summary": "Short work description.",
                "link": "https://example.org/work", "resource_url": "https://example.org/resource"}
        data = {"projects": [project], "works": [work], "news": [news], "people": []}
        with patch.object(build, "collection", side_effect=lambda name: data[name]):
            pages = build.render_pages()
        home = pages["index.html"]
        self.assertIn("Short announcement.", home)
        self.assertIn("Short project description.", home)
        self.assertIn("Short work description.", home)
        for hidden in ("Complete <strong>announcement</strong>", "Full project discussion",
                       "Full work discussion", "Example Author", "Example Journal",
                       "https://example.org/news", "https://example.org/project",
                       "https://example.org/resource"):
            self.assertNotIn(hidden, home)
        self.assertIn("https://example.org/work", home)
        n = pages[build.detail_name("news", news)]
        self.assertIn("Complete <strong>announcement</strong>", n)
        self.assertIn("https://example.org/news", n)
        p = pages[build.detail_name("projects", project)]
        self.assertIn("Full project discussion", p)
        self.assertIn("https://example.org/project", p)
        w = pages[build.detail_name("works", work)]
        self.assertIn("Full work discussion", w)
        self.assertIn("Example Author", w)
        self.assertIn("https://example.org/resource", w)
        self.assertLessEqual(len(build.brief_summary({"summary": "long text " * 100})), 205)
        self.assertEqual(build.brief_summary({"summary": "Short **bold** text"}), "Short bold text")

    def test_rich_description_safely_renders_markdown(self):
        entry = {"summary": "**Bold** and *italic* with [paper](https://example.org/paper).\n\n- First\n- Second\n\n1. Step one\n2. Step two\n\n<script>alert(1)</script>\n\n[bad](javascript:alert(1))\n\n![Photo](https://example.org/image.png)"}
        markup = build.description_html(entry)
        for tag in ("<strong>Bold</strong>", "<em>italic</em>", '<a href="https://example.org/paper">paper</a>', "<ul>", "<ol>", "<li>First</li>"):
            self.assertIn(tag, markup)
        self.assertNotIn("<script>", markup)
        self.assertNotIn('href="javascript:', markup)
        self.assertNotIn("<img", markup)
        self.assertNotIn('href="http:', build.description_html({"summary": "[unsafe](http://example.org)"}))
        self.assertEqual(build.brief_summary({"summary": "**Bold** and *italic* with [paper](https://example.org/paper)."}), "Bold and italic with paper.")
        self.assertEqual(build.brief_summary({"brief_summary": "Custom short summary", "summary": "**long**"}), "Custom short summary")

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

    def test_nested_media_paths_and_build_copy(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            nested = base / "media" / "Profiles and News" / "Conference"
            nested.mkdir(parents=True)
            image = nested / "Photo 1.jpg"
            image.write_bytes(b"fixture")
            (nested / ".gitkeep").touch()
            with patch.object(build, "BASE", base):
                self.assertEqual(build.media_src("/media/Profiles and News/Conference/Photo 1.jpg"),
                                 "media/Profiles%20and%20News/Conference/Photo%201.jpg")
                self.assertEqual(build.media_src("/media/Profiles%20and%20News/Conference/Photo%201.jpg"),
                                 "media/Profiles%20and%20News/Conference/Photo%201.jpg")
                with self.assertRaisesRegex(ValueError, "media folder"):
                    build.media_src("/media/Profiles and News/../Conference/Photo 1.jpg")
                output = base / "dist"
                build.copy_media(output)
                self.assertEqual((output / image.relative_to(base)).read_bytes(), b"fixture")
                self.assertFalse((output / nested.relative_to(base) / ".gitkeep").exists())

    def test_link_requires_https(self):
        with self.assertRaisesRegex(ValueError, "HTTPS"):
            build.public_url("file:///some-local-path")
