"""Build only public website files; discover canonical HTML routes automatically."""
from pathlib import Path
from html.parser import HTMLParser
import json, os, re, shutil, subprocess, xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '_site'
ORIGIN = 'https://stromule.com'
class Metadata(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.canonical = []; self.noindex = False; self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical.append(a['href'])
        if tag == 'meta' and a.get('name') == 'robots': self.noindex |= 'noindex' in a.get('content', '')

def git_date(*paths):
    """Date of the newest commit touching any path (accurate lastmod); None when git history is unavailable."""
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', *map(str, paths)], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        return out or None
    except Exception:
        return None

def lastmod_for(route):
    if route.startswith('/blog/'): return git_date('content/blog', 'scripts/build_blog.py')
    if route.startswith(('/for/', '/features/', '/early-access/', '/about/', '/contact/')): return git_date('scripts/pages_data.py', 'scripts/build_pages.py', 'content/blog')
    return git_date(route.strip('/') + ('/index.html' if route.endswith('/') or route == '/' else '') or 'index.html') if route != '/' else git_date('index.html')

APP_PACKAGE = 'com.stromule.app'

FINGERPRINT = re.compile(r'([0-9A-F]{2}:){31}[0-9A-F]{2}')

def check_assetlinks(links):
    """Refuse a malformed or placeholder file: a wrong fingerprint silently breaks passkeys."""
    for link in links:
        for f in link['target']['sha256_cert_fingerprints']:
            if not FINGERPRINT.fullmatch(f): raise SystemExit(f'assetlinks.json: not a SHA-256 fingerprint: {f}')

def write_assetlinks():
    """Digital Asset Links: lets the Android app use passkeys for this domain (WebAuthn relying party) and open https://stromule.com/app/... links (App Links).

    The signing-certificate SHA-256 fingerprints come from ANDROID_SIGNING_SHA256 (comma separated,
    AA:BB:... form), never from the repository: the default Android *debug* key is shared by every
    developer, so listing it on the production domain would let anyone's debug build use these passkeys.
    Without the variable the committed .well-known/assetlinks.json (release certificate) is copied as is.
    """
    raw = os.environ.get('ANDROID_SIGNING_SHA256', '').strip()
    committed = ROOT / '.well-known' / 'assetlinks.json'
    if not raw:
        if committed.exists():
            check_assetlinks(json.loads(committed.read_text(encoding='utf-8')))
            dest = OUT / '.well-known'; dest.mkdir(exist_ok=True); shutil.copy2(committed, dest / 'assetlinks.json')
            print('Copied /.well-known/assetlinks.json')
        else:
            print('No .well-known/assetlinks.json and ANDROID_SIGNING_SHA256 not set: passkeys unavailable')
        return
    fingerprints = [f.strip().upper() for f in raw.split(',') if f.strip()]
    for f in fingerprints:
        if not re.fullmatch(r'([0-9A-F]{2}:){31}[0-9A-F]{2}', f): raise SystemExit(f'ANDROID_SIGNING_SHA256: not a SHA-256 fingerprint: {f}')
    target = {'namespace': 'android_app', 'package_name': APP_PACKAGE, 'sha256_cert_fingerprints': fingerprints}
    links = [{'relation': ['delegate_permission/common.get_login_creds', 'delegate_permission/common.handle_all_urls'], 'target': target}]
    dest = OUT / '.well-known'; dest.mkdir(exist_ok=True)
    (dest / 'assetlinks.json').write_text(json.dumps(links, indent=2) + '\n', encoding='utf-8')
    print(f'Wrote /.well-known/assetlinks.json for {APP_PACKAGE} ({len(fingerprints)} certificate(s))')

def build():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    urls = []
    for source in sorted(ROOT.rglob('*.html')):
        relative = source.relative_to(ROOT)
        if any(part.startswith('.') or part in ('_site', 'scripts', 'node_modules') for part in relative.parts): continue
        meta = Metadata(source.read_text(encoding='utf-8'))
        if source.name != '404.html' and not meta.noindex:
            route = '/' + relative.as_posix()
            if route.endswith('index.html'): route = route[:-10]
            expected = ORIGIN + route
            if meta.canonical != [expected]: raise ValueError(f'{relative}: expected canonical {expected}')
            urls.append(expected)
        dest = OUT / relative; dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(source, dest)
    # Public runtime assets only. Research documents and automation stay private to the repository.
    for pattern in ('*.css', '*.js'):
        for source in ROOT.glob(pattern): shutil.copy2(source, OUT / source.name)
    for name in ('assets',): shutil.copytree(ROOT / name, OUT / name)
    for name in ('CNAME', '.nojekyll', 'favicon.ico', 'robots.txt', 'llms.txt', 'indexnow-key.txt', 'BingSiteAuth.xml'):
        shutil.copy2(ROOT / name, OUT / name)
    write_assetlinks()
    # CMS at /admin/: page (copied above as HTML), config and the pinned Sveltia CMS bundle.
    cms = ROOT / 'node_modules' / '@sveltia' / 'cms' / 'dist' / 'sveltia-cms.js'
    if not cms.exists(): raise SystemExit('Sveltia CMS bundle missing: run npm ci first')
    shutil.copy2(cms, OUT / 'admin' / 'sveltia-cms.js'); shutil.copy2(ROOT / 'admin' / 'config.yml', OUT / 'admin' / 'config.yml')
    if (ROOT / 'blog' / 'feed.xml').exists():
        (OUT / 'blog').mkdir(exist_ok=True); shutil.copy2(ROOT / 'blog' / 'feed.xml', OUT / 'blog' / 'feed.xml')
    ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
    tree = ET.Element('{http://www.sitemaps.org/schemas/sitemap/0.9}urlset')
    for url in urls:
        entry = ET.SubElement(tree, 'url'); ET.SubElement(entry, 'loc').text = url
        mod = lastmod_for(url[len(ORIGIN):])
        if mod: ET.SubElement(entry, 'lastmod').text = mod
    ET.indent(tree)
    content = ET.tostring(tree, encoding='unicode', xml_declaration=True) + '\n'
    (OUT / 'sitemap.xml').write_text(content, encoding='utf-8')
    (ROOT / 'sitemap.xml').write_text(content, encoding='utf-8')
    print(f'Built {len(urls)} indexable pages and a noindex 404 into {OUT}')
if __name__ == '__main__': build()
