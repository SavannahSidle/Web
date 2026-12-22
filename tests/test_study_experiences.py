"""Verify each study page retains the original experience and local dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re

root = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

source = (root / 'v2/index.html').read_text()
slugs = re.findall(r'<article id="study-([^"]+)"', source)
errors = []
for slug in slugs:
    path = root / 'studies' / f'{slug}.html'
    doc = Page(path)
    text = path.read_text()
    if f'id="study-{slug}"' not in text or ' inert' in text:
        errors.append(f'{slug}: original experience missing or disabled')
    for tag, attrs in doc.tags:
        if tag not in ('link', 'script', 'img', 'a'):
            continue
        url = urlsplit(attrs.get('src', attrs.get('href', '')))
        if url.scheme or url.netloc or not url.path:
            continue
        target = (path.parent / url.path).resolve()
        if target.is_dir():
            target /= 'index.html'
        if not target.is_file():
            errors.append(f'{slug}: missing {url.path}')
dino = (root / 'studies/dinosaur.html').read_text()
for hook in ('data-dinosaur-select', 'data-raptor-view', 'data-raptor-action="reset"',
             'data-raptor-action="zoom-in"', 'data-raptor-action="zoom-out"',
             'load-dinosaur-viewer', 'study-dinosaur.js'):
    if hook not in dino:
        errors.append(f'dinosaur: missing {hook}')
if 'dinosaur-models.js' not in (root / 'study-dinosaur.js').read_text():
    errors.append('dinosaur: missing model loader')
print(f'Checked {len(slugs)} original study experiences.')
for error in errors:
    print(error)
raise SystemExit(bool(errors))
