"""Run from the repository root with python3 tests/test_site.py."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import sys

ROOT = Path.cwd()
PAGES = ("index.html", "services.html", "web-design.html", "website-redesign.html",
         "accessible-web-design.html", "web-development.html", "about.html",
         "contact.html", "thanks.html", "accessibility.html", "whisked-away.html",
         "alien-arboreal.html", "ez-tv.html", "work.html")

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.meta, self.tags = set(), [], {}, []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if "id" in a:
            self.ids.add(a["id"])
        for key in ("href", "src"):
            if key in a:
                self.links.append(a[key])
        if tag == "meta":
            self.meta[a.get("name", a.get("property", ""))] = a.get("content", "")

errors, count = [], 0
for prefix in ("", "v3/"):
    for name in PAGES:
        path = ROOT / (prefix + name)
        if not path.exists():
            errors.append(f"Missing {path}")
            continue
        page = Page(path)
        count += 1
        for tag in ("h1", "main"):
            if sum(t == tag for t, _ in page.tags) != 1:
                errors.append(f"{prefix}{name}: expected one {tag}")
        if prefix and "noindex" not in page.meta.get("robots", ""):
            errors.append(f"{prefix}{name}: preview must be noindex")
        if not prefix and name != "thanks.html" and "noindex" in page.meta.get("robots", ""):
            errors.append(f"{name}: production is noindex")
        for link in page.links:
            u = urlsplit(link)
            if u.scheme or u.netloc:
                continue
            dest = (path.parent / unquote(u.path)).resolve() if u.path else path
            if dest.is_dir():
                dest /= "index.html"
            if not dest.exists():
                errors.append(f"{prefix}{name}: missing {link}")
            elif u.fragment and dest.suffix == ".html" and "v2" not in dest.relative_to(ROOT).parts:
                if unquote(u.fragment) not in Page(dest).ids:
                    errors.append(f"{prefix}{name}: missing anchor {link}")
        if name == "contact.html":
            forms = [a for t, a in page.tags if t == "form"]
            if not forms or forms[0].get("action") != "https://formsubmit.co/projects@micadigital.ca":
                errors.append(f"{prefix}{name}: incorrect form destination")
        if any(tag == "iframe" for tag, _ in page.tags):
            errors.append(f"{prefix}{name}: unexpected embedded frame")
        if name == "index.html":
            assets = {path.resolve()}
            for tag, attrs in page.tags:
                resource = (attrs.get("src") if tag in ("img", "script") else
                            attrs.get("href") if tag == "link" and attrs.get("rel") in ("stylesheet", "icon") else None)
                if not resource:
                    continue
                url = urlsplit(resource)
                if url.scheme or url.netloc:
                    errors.append(f"{prefix}{name}: external homepage asset {resource}")
                elif url.path:
                    asset = (path.parent / unquote(url.path)).resolve()
                    if asset.is_file():
                        assets.add(asset)
            size = sum(asset.stat().st_size for asset in assets)
            if size > 60 * 1024:
                errors.append(f"{prefix}{name}: uncompressed asset budget exceeded ({size} bytes)")
            cards = [a for t, a in page.tags if t == "details" and "service" in a.get("class", "").split()]
            if len(cards) != 6:
                errors.append(f"{prefix}{name}: expected six services")
print(json.dumps({"pages_checked": count, "errors": errors}, indent=2))
sys.exit(bool(errors))
