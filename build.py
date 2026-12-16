"""Render the public site from Pages CMS content. Python standard library only."""
import argparse
import base64
import datetime as dt
import html
import json
import re
import shutil
from pathlib import Path
from string import Template
from urllib.parse import quote, unquote, urlsplit

BASE = Path(__file__).resolve().parent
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
    return [load(p) for p in sorted((BASE / "content" / name).glob("*.json"))]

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

def portrait(p):
    if p.get("photo"):
        path = unquote(str(p["photo"])).lstrip("/")
        parts = path.split("/")
        if len(parts) != 2 or parts[0] != "media" or parts[1] in (".", "..") or Path(path).suffix.lower() not in IMAGE_TYPES:
            raise ValueError("Upload photos to the media folder as JPG, PNG, WebP, GIF, or AVIF.")
        image = BASE / path
        if not image.is_file() or not image.resolve().is_relative_to(BASE / "media"):
            raise ValueError(f"Photo not found in media folder: {path}")
        return f'<img class="portrait" src="{quote(path, safe="/")}" alt="{esc(p.get("photo_alt") or "")}" loading="lazy">'
    initials = "".join(w[0].upper() for w in str(p["name"]).split()[:2] if w)
    return f'<span class="portrait initials" aria-hidden="true">{esc(initials)}</span>'

def render():
    site = load(BASE / "content" / "site.json")
    projects = sorted(collection("projects"), key=lambda x: (x.get("order") if x.get("order") is not None else 99, x["title"].casefold()))
    cards = "".join(f'<article class="card"><p class="kicker">{esc(p["area"])}</p><h3>{esc(p["title"])}</h3><p>{esc(p["summary"])}</p>{link(p)}</article>' for p in projects)
    grouped = {g: [] for g in GROUPS}
    for p in sorted(collection("people"), key=lambda x: x["name"].casefold()):
        group = p["group"]
        if group not in grouped:
            raise ValueError(f"Unknown group: {group}")
        grouped[group].append(f'<article class="person">{portrait(p)}<div><h4 class="person-name">{esc(p["name"])}</h4><p class="role">{esc(p["role"])}</p><p>{esc(p["bio"])}</p>{link(p, "Profile")}</div></article>')
    people = "".join(f'<div class="group"><h3 class="group-title">{esc(g)}</h3><div class="person-grid">{"".join(xs)}</div></div>' for g, xs in grouped.items() if xs)
    posts = sorted(collection("news"), key=lambda p: (dt.date.fromisoformat(p["date"]), p["title"]), reverse=True)
    items = []
    for n in posts:
        d = dt.date.fromisoformat(n["date"])
        date_label = f"{d:%b} {d.day}, {d.year}"
        items.append(f'<article class="news-item"><time datetime="{d.isoformat()}">{date_label}</time><div><h3>{esc(n["title"])}</h3><p>{esc(n["summary"])}</p>{link(n)}</div></article>')
    publications = []
    for pub in sorted(collection("publications"), key=lambda p: (-int(p["year"]), p["title"].casefold())):
        resource = public_url(pub.get("resource_url"))
        resource_link = f'<a href="{resource}">{esc(pub.get("resource_label") or "Research materials")}</a>' if resource else ""
        paper_url = public_url(pub["link"])
        title = esc(pub["title"])
        publications.append(
            f'<article class="publication"><div><h3><a href="{paper_url}">{title}</a></h3>'
            f'<p class="pub-meta">{esc(pub["authors"])} · {esc(pub["year"])} · <cite>{esc(pub["venue"])}</cite></p>'
            f'<p>{esc(pub["summary"])}</p>{resource_link}</div></article>'
        )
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
        "logo": "data:image/png;base64," + base64.b64encode((BASE / "hand-logo.png").read_bytes()).decode("ascii"),
        "css": (BASE / "styles.css").read_text(encoding="utf-8"),
        "publications": "".join(publications) or '<p class="empty">No publications are listed yet.</p>',
        "opportunity": opportunity,
        "faq": faq,
        "projects": cards or '<p>No projects are listed yet.</p>',
        "people": people or '<p>No lab profiles are listed yet.</p>',
        "news": "".join(items) or '<p class="empty">No lab updates have been posted yet.</p>'
    })
    return Template((BASE / "page.html").read_text(encoding="utf-8")).substitute(data)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=BASE / "dist", help="Output directory (default: dist)")
    output = parser.parse_args().output
    page = render()
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(page, encoding="utf-8")
    for source in (BASE / "media").iterdir():
        if source.is_file() and not source.is_symlink() and source.suffix.lower() in IMAGE_TYPES:
            (output / "media").mkdir(exist_ok=True)
            shutil.copy2(source, output / "media" / source.name)
    print(f"Built {output / 'index.html'}")

if __name__ == "__main__":
    main()
