"""Render the public site from Pages CMS content. Render safe Markdown for full post descriptions."""
import argparse
import datetime as dt
import html
import hashlib
import json
import re
import shutil
import textwrap
from html.parser import HTMLParser
from pathlib import Path
from string import Template
from urllib.parse import quote, unquote, urlsplit
from markdown_it import MarkdownIt

BASE = Path(__file__).resolve().parent
SITE_URL = "https://psychand.github.io/"
SHARE_IMAGE = "hand-lab-share.png"
SITE_ASSETS = ("hand-logo-web.png", SHARE_IMAGE, "favicon.ico", "favicon-192.png", "apple-touch-icon.png")
GROUPS = ("Director", "Graduate Students", "Undergraduate Researchers", "Collaborators", "Alumni")
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif"}

def esc(value):
    return html.escape(str(value), quote=True)

def load(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object: {path.name}")
    return value

def collection(name):
    return [dict(load(p), _stem=p.stem) for p in sorted((BASE / "content" / name).glob("*.json"))]

def public_url(value):
    if not value:
        return ""
    value = str(value).strip()
    url = urlsplit(value)
    if url.scheme != "https" or not url.hostname or url.username or url.password or any(c.isspace() for c in value):
        raise ValueError(f"Use a complete HTTPS URL: {value}")
    return esc(value)

def link(entry, fallback="Read more"):
    url = public_url(entry.get("link"))
    return f'<a href="{url}">{esc(entry.get("link_label") or fallback)}</a>' if url else ""

def media_src(value):
    path = unquote(str(value)).lstrip("/")
    parts = path.split("/")
    if len(parts) < 2 or parts[0] != "media" or any(part in ("", ".", "..") for part in parts) or Path(path).suffix.lower() not in IMAGE_TYPES:
        raise ValueError("Upload photos to the media folder as JPG, PNG, WebP, GIF, or AVIF.")
    image = BASE / path
    if not image.is_file() or not image.resolve().is_relative_to(BASE / "media") or any((BASE.joinpath(*parts[:i])).is_symlink() for i in range(1, len(parts) + 1)):
        raise ValueError(f"Photo not found in media folder: {path}")
    return quote(path, safe="/")


def portrait(p):
    if p.get("photo"):
        return f'<img class="portrait" src="{media_src(p["photo"])}" alt="{esc(p.get("photo_alt") or "")}" loading="lazy">'
    initials = "".join(w[0].upper() for w in str(p["name"]).split()[:2] if w)
    return f'<span class="portrait initials" aria-hidden="true">{esc(initials)}</span>'


ARCHIVES = {
    "projects": ("research.html", "Research projects", "cards"),
    "works": ("works.html", "All works", "works-list"),
    "news": ("news.html", "Lab news", "news-list"),
}


def detail_name(kind, entry):
    # Derive a stable URL from the content filename, not the editable title.
    stem = entry.get("_stem", entry["title"])
    slug = re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")[:80] or "post"
    digest = hashlib.sha256(stem.encode()).hexdigest()[:10]
    return f"{kind}-{slug}-{digest}.html"


def featured(entries):
    """Checked posts take precedence; preserve the first three if none are selected."""
    selected = [entry for entry in entries if entry.get("featured") is True]
    return (selected or entries)[:3]


def photos(entry):
    valid = []
    for photo in entry.get("photos") or []:
        if not photo.get("image"):
            continue
        src = media_src(photo["image"])
        alt = esc(photo.get("alt") or entry["title"])
        caption = esc(photo.get("caption") or "")
        # Keep research figures legible by default; editors can opt into a crop.
        fit = photo.get("thumbnail_fit") or "contain"
        if fit not in ("contain", "cover"):
            fit = "contain"
        valid.append((photo.get("featured") is True, src, alt, caption, fit))
    # The first marked photo wins if several are marked. Otherwise use the first.
    for i, photo in enumerate(valid):
        if photo[0]:
            valid.insert(0, valid.pop(i))
            break
    return valid


def action_label(action, entry):
    """Keep the visible action first and identify its destination in a list of links."""
    return esc(f'{action} for {entry["title"]}')


def photo_figure(photo, class_name="", *, thumbnail_label="", detail_url=""):
    _, src, alt, caption, fit = photo
    img = f'<img src="{src}" alt="{alt}" loading="lazy" decoding="async">'
    if thumbnail_label:
        img = f'<a href="{detail_url}" aria-label="{thumbnail_label}">{img}</a>'
        return f'<figure class="post-photo featured-photo fit-{fit}">{img}</figure>'
    label = f'<figcaption>{caption}</figcaption>' if caption else ""
    return f'<figure class="post-photo {class_name}">{img}{label}</figure>'


def images(entry, full=False, detail_url=""):
    gallery = photos(entry)
    if not gallery:
        return ""
    if not full:
        return photo_figure(gallery[0], thumbnail_label=action_label("View details", entry),
                            detail_url=detail_url)
    if len(gallery) == 1:
        return photo_figure(gallery[0])
    # All images remain visible if scripts are unavailable; enhancement adds manual slides.
    slides = "".join(photo_figure(photo, "slide") for photo in gallery)
    return (
        '<div class="photo-gallery" aria-label="Photo gallery">'
        f'{slides}<div class="slide-controls" hidden>'
        '<button type="button" data-prev aria-label="Previous photo">← Previous</button>'
        '<span class="slide-count" aria-live="polite"></span>'
        '<button type="button" data-next aria-label="Next photo">Next →</button></div></div>'
    )


def supporting_links(entry):
    links = []
    for item in entry.get("additional_links") or []:
        url = public_url(item.get("url"))
        if url:
            label = esc(item.get("label") or "Supporting resource")
            links.append(f'<a href="{url}">{label}</a>')
    return links


def post_links(kind, entry, full=False):
    links = []
    # Homepage and archive cards show no external links except a work's main URL.
    if kind == "works":
        url = public_url(entry["link"])
        if url:
            label = action_label("Open work", entry)
            links.append(f'<a href="{url}" aria-label="{label}">Open work</a>')
        if full:
            url = public_url(entry.get("resource_url"))
            if url:
                links.append(f'<a href="{url}">{esc(entry.get("resource_label") or "Research materials")}</a>')
    elif full:
        primary = link(entry)
        if primary:
            links.append(primary)
    if full:
        links.extend(supporting_links(entry))
    elif kind != "news":
        label = action_label("View details", entry)
        links.append(f'<a class="details-link" href="{detail_name(kind, entry)}" aria-label="{label}">'
                     'View details <span aria-hidden="true">→</span></a>')
    return f'<div class="post-links">{"".join(links)}</div>' if links else ""


class SafeMarkdown(MarkdownIt):
    """Keep raw HTML disabled and allow only the site's normal HTTPS links."""
    def validateLink(self, url):
        try:
            parsed = urlsplit(url)
            return (super().validateLink(url) and parsed.scheme == "https"
                    and bool(parsed.hostname) and not parsed.username and not parsed.password)
        except ValueError:
            return False


MARKDOWN = SafeMarkdown("commonmark", {"html": False, "breaks": True}).enable(["table", "strikethrough"])


def image_as_text(renderer, tokens, index, options, env):
    # Photos belong in the CMS's dedicated gallery fields, not embedded images.
    return esc(tokens[index].content)


MARKDOWN.add_render_rule("image", image_as_text)


class PlainText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def handle_starttag(self, tag, attrs):
        if tag in ("br", "hr", "p", "li", "blockquote", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6"):
            self.parts.append(" ")


def description_html(entry):
    return MARKDOWN.render(str(entry.get("summary") or ""))


def brief_summary(entry):
    # A supplied plain-text teaser wins; otherwise derive text from the full Markdown.
    text = str(entry.get("brief_summary") or "").strip()
    if not text:
        parser = PlainText()
        parser.feed(description_html(entry))
        text = "".join(parser.parts)
    return textwrap.shorten(text, width=205, placeholder="…")


def meta_description(text, fallback):
    """Prefer a complete sentence when shortening a long introduction or excerpt."""
    text = " ".join(text.split())
    if len(text) > 190:
        sentence = re.match(r".{60,189}[.!?](?=\s)", text)
        text = sentence.group() if sentence else textwrap.shorten(text, width=190, placeholder="…")
    if not text or text == "…":
        text = " ".join(fallback.split())[:190]
    return esc(text)


def post_meta(kind, entry):
    if kind == "projects":
        return f'<p class="kicker">{esc(entry["area"])}</p>'
    if kind == "works":
        return f'<p class="work-meta">{esc(entry["authors"])} · {esc(entry["year"])} · <cite>{esc(entry["venue"])}</cite></p>'
    d = dt.date.fromisoformat(entry["date"])
    return f'<time datetime="{d.isoformat()}">{d:%b} {d.day}, {d.year}</time>'


def post_card(kind, entry, archive=False):
    url = detail_name(kind, entry)
    title = f'<h3><a href="{url}">{esc(entry["title"])}</a></h3>'
    if kind == "projects":
        meta = post_meta(kind, entry) if archive else ""
        body = f'{title}<p class="teaser">{esc(brief_summary(entry))}</p>{post_links(kind, entry)}'
        return f'<article class="card">{meta}<div class="card-copy">{body}</div>{images(entry, detail_url=url)}</article>'
    if kind == "news":
        meta = post_meta(kind, entry)
        return f'<article class="news-item">{meta}<div>{title}<p class="teaser">{esc(brief_summary(entry))}</p></div></article>'
    return f'<article class="work"><div><div class="work-copy">{title}<p class="teaser">{esc(brief_summary(entry))}</p></div>{post_links(kind, entry)}</div></article>'


def post_list(kind, entries, archive=False):
    empty = {"projects": "No projects are listed yet.", "works": "No works are listed yet.", "news": "No lab updates have been posted yet."}
    return "".join(post_card(kind, item, archive=archive) for item in entries) or f'<p class="empty">{empty[kind]}</p>'

def render_pages():
    site = load(BASE / "content" / "site.json")
    projects = sorted(collection("projects"), key=lambda x: (x.get("order") if x.get("order") is not None else 99, x["title"].casefold()))
    posts = sorted(collection("news"), key=lambda p: (dt.date.fromisoformat(p["date"]), p["title"]), reverse=True)
    works = sorted(collection("works"), key=lambda p: (-int(p["year"]), p["title"].casefold()))
    collections = {"projects": projects, "news": posts, "works": works}
    grouped = {g: [] for g in GROUPS}
    for p in sorted(collection("people"), key=lambda x: x["name"].casefold()):
        group = p["group"]
        if group not in grouped:
            raise ValueError(f"Unknown group: {group}")
        grouped[group].append(f'<article class="person">{portrait(p)}<div><h4 class="person-name">{esc(p["name"])}</h4><p class="role">{esc(p["role"])}</p><p>{esc(p["bio"])}</p>{link(p, "Profile")}</div></article>')
    people = "".join(f'<div class="group"><h3 class="group-title">{esc(g)}</h3><div class="person-grid">{"".join(xs)}</div></div>' for g, xs in grouped.items() if xs)
    faq_items = json.loads((BASE / "content" / "faq.json").read_text(encoding="utf-8"))
    entries = "".join(f'<details><summary>{esc(item["question"])}</summary><p>{esc(item["answer"])}</p></details>'
                      for item in faq_items if item.get("question") and item.get("answer"))
    faq = f'<div class="faq"><h3>For prospective students</h3>{entries}</div>' if entries else ""
    opportunity_text = str(site.get("opportunity") or "").strip()
    opportunity = ""
    if opportunity_text:
        opportunity_url = public_url(site.get("opportunity_url"))
        more = f' <a href="{opportunity_url}">Learn about this opportunity</a>' if opportunity_url else ""
        opportunity = f'<aside class="opportunity"><h3>Current opportunity</h3><p>{esc(opportunity_text)}{more}</p></aside>'
    data = {f"s_{k}": esc(v) for k, v in site.items()}
    data["s_faculty_url"] = public_url(site["faculty_url"])
    if not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", site["email"]):
        raise ValueError("Contact email must be a single valid email address.")
    data.update({
        "page_title": f'{data["s_name"]} | {data["s_full_name"]}',
        "page_description": meta_description(site["intro"], site["full_name"]),
        "page_url": SITE_URL,
        "share_image": SITE_URL + SHARE_IMAGE,
        "css": (BASE / "styles.css").read_text(encoding="utf-8"),
        "works": post_list("works", featured(works)),
        "opportunity": opportunity,
        "faq": faq,
        "projects": post_list("projects", featured(projects)),
        "people": people or '<p>No lab profiles are listed yet.</p>',
        "news": post_list("news", posts[:3])
    })
    template = (BASE / "page.html").read_text(encoding="utf-8")
    pages = {"index.html": Template(template).substitute(data)}
    # Reuse the site's header/footer and styles on each archive and detail page.
    head, rest = template.split('<main id="main" tabindex="-1">', 1)
    _, foot = rest.split("</main>", 1)
    # Main navigation links return to the matching homepage section.
    head = re.sub(r'href="#(home|research|people|works|news|join)"', r'href="index.html#\1"', head)
    script = """<script>
document.querySelectorAll('.photo-gallery').forEach(gallery => {
  const slides = [...gallery.querySelectorAll('.slide')];
  const controls = gallery.querySelector('.slide-controls');
  let current = 0;
  const show = index => {
    current = (index + slides.length) % slides.length;
    slides.forEach((slide, i) => { slide.hidden = i !== current; });
    gallery.querySelector('.slide-count').textContent = (current + 1) + ' / ' + slides.length;
  };
  gallery.querySelector('[data-prev]').addEventListener('click', () => show(current - 1));
  gallery.querySelector('[data-next]').addEventListener('click', () => show(current + 1));
  show(0);
  controls.hidden = false;
});
</script>"""

    def subpage(filename, title, body, description):
        shell = head + '<main id="main" tabindex="-1">$page_body</main>' + foot
        return Template(shell).substitute(data, page_title=f'{esc(title)} | {data["s_name"]}',
                                          page_url=SITE_URL + filename, page_body=body,
                                          page_description=meta_description(description, title))

    archive_descriptions = {
        "projects": site["approach"],
        "works": (f'Explore papers and other work from {site["name"]} on cognitive measurement, '
                  'working memory and individual differences, with research materials where available.'),
        "news": f'Read news from {site["name"]}, including conference presentations, research updates and lab activities.',
    }

    for kind, entries in collections.items():
        archive, label, grid = ARCHIVES[kind]
        home_anchor = "research" if kind == "projects" else kind
        back_home = f'<a href="index.html#{home_anchor}">← Back to homepage</a>'
        body = (
            f'<section class="section archive"><div class="wrap"><p class="back-link">{back_home}</p>'
            f'<h1>{label}</h1><div class="{grid}">{post_list(kind, entries, archive=True)}</div></div></section>'
        )
        pages[archive] = subpage(archive, label, body, archive_descriptions[kind])
        for entry in entries:
            back = f'<a href="{archive}">← {label}</a>'
            body = (
                f'<section class="section"><div class="wrap post-detail"><p class="back-link">{back}</p>'
                f'<h1>{esc(entry["title"])}</h1>{post_meta(kind, entry)}'
                f'<div class="post-summary">{description_html(entry)}</div>{post_links(kind, entry, full=True)}'
                f'{images(entry, full=True)}</div></section>'
            )
            filename = detail_name(kind, entry)
            markup = subpage(filename, entry["title"], body, brief_summary(entry))
            pages[filename] = markup.replace("</body>", script + "</body>")
    return pages


def render():
    return render_pages()["index.html"]

def copy_media(output):
    # Preserve the CMS's media folder hierarchy in the published site.
    media = BASE / "media"
    for source in media.rglob("*"):
        if source.is_file() and source.suffix.lower() in IMAGE_TYPES:
            relative = source.relative_to(BASE)
            if any(BASE.joinpath(*relative.parts[:i]).is_symlink()
                   for i in range(1, len(relative.parts) + 1)):
                continue
            destination = output / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=BASE / "dist", help="Output directory (default: dist)")
    output = parser.parse_args().output
    pages = render_pages()
    output.mkdir(parents=True, exist_ok=True)
    for filename, page in pages.items():
        (output / filename).write_text(page, encoding="utf-8")
    for asset in SITE_ASSETS:
        shutil.copy2(BASE / asset, output)
    copy_media(output)
    print(f"Built {output / 'index.html'}")

if __name__ == "__main__":
    main()
