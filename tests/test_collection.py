"""Check the production study collection and focused service pages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

root = Path(__file__).resolve().parents[1]

class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags, self.ids = [], set()
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if 'id' in attrs:
            self.ids.add(attrs['id'])

pages = [root / x for x in ('interface-studies.html', 'prototyping.html',
    'usability-testing.html', 'human-factors.html', 'technical-illustration.html')]
pages += sorted((root / 'studies').glob('*.html'))
errors = []
for path in pages:
    doc = Document(path)
    for tag in ('h1', 'main'):
        if sum(t == tag for t, _ in doc.tags) != 1:
            errors.append(f'{path.name}: expected one {tag}')
    for tag, attrs in doc.tags:
        for key in ('href', 'src'):
            if key not in attrs:
                continue
            url = urlsplit(attrs[key])
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target /= 'index.html'
            if not target.is_file():
                errors.append(f'{path.relative_to(root)}: missing {attrs[key]}')
            elif url.fragment and target.suffix == '.html' and unquote(url.fragment) not in Document(target).ids:
                errors.append(f'{path.relative_to(root)}: missing fragment {attrs[key]}')
archive = Document(root / 'interface-studies.html')
cards = [a for t, a in archive.tags if t == 'article' and 'collection-card' in a.get('class', '')]
if len(cards) != 26:
    errors.append(f'Expected 26 preserved studies, found {len(cards)}')
print(f'Checked {len(pages)} pages and {len(cards)} studies.')
for error in errors:
    print(error)
raise SystemExit(bool(errors))
