"""Build the audience landing pages (/for/<slug>/) and the early-access page (/early-access/).

Generated into for/ and early-access/ (gitignored, like blog/); build.py then publishes them.
Reuses the blog's page shell so header, footer, metadata and structured data stay consistent.
Run after build_blog.py:  python scripts/build_pages.py
"""
from __future__ import annotations

import html
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_blog import ORIGIN, ROOT, breadcrumb_schema, footer, head, load_posts  # noqa: E402
from pages_data import PAGES  # noqa: E402

e = html.escape
LAUNCH = '14 December 2026'


def write(path: str, content: str) -> None:
    dest = ROOT / path.strip('/') / 'index.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding='utf-8')


def cta_href(source: str) -> str:
    return f'/early-access/?src={source}'


def form_html(source: str = '') -> str:
    return f'''<form class="ea-form" id="ea-form" novalidate data-source="{e(source)}">
<label>Your name<input type="text" name="fi-sender-fullName" autocomplete="name" required maxlength="100"></label>
<label>Email<input type="email" name="fi-sender-email" autocomplete="email" required></label>
<label>What kind of business do you run?<select name="fi-text-business_type" required>
<option value="">Choose one</option><option>Retail shop</option><option>Wholesaler</option><option>Distributor</option>
<option>Small manufacturer</option><option>Service business</option><option>Other</option></select></label>
<label class="ea-check"><input type="checkbox" name="consent" value="yes" required>
<span>I agree that Kumpali Private Limited may email me about the Stromule launch and early access, using the details above. I can withdraw at any time. See the <a href="/privacy.html#early-access">privacy notice</a>.</span></label>
<p class="ea-status" id="ea-status" role="status" aria-live="polite"></p>
<button type="submit" class="btn green">Notify me at launch <span aria-hidden="true">↗</span></button>
<p class="fine">Stromule launches on {LAUNCH}. Registration is not open yet and pricing is unannounced. This form does not take payment and is not a registration or a guarantee of access.</p>
</form>'''


def early_access_page(posts) -> str:
    path = '/early-access/'
    title = 'Get Stromule Early Access and Launch Updates'
    desc = 'Ask to be told when Stromule opens: billing, inventory and business software launching 14 December 2026. No payment, no registration, consent-based.'
    crumbs = [('Home', '/'), ('Early access', path)]
    schema = [
        {'@type': 'WebPage', '@id': ORIGIN + path + '#page', 'url': ORIGIN + path, 'name': title, 'description': desc,
         'inLanguage': 'en', 'isPartOf': {'@id': f'{ORIGIN}/#website'}, 'about': {'@id': f'{ORIGIN}/#software'}},
        breadcrumb_schema(crumbs),
    ]
    body = f'''<main id="main"><section class="lp-hero"><div class="wrap lp-hero-grid"><div>
<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a></nav>
<span class="eyebrow">Early access · Launching {LAUNCH}</span>
<h1>Get launch and early-access updates</h1>
<p class="lp-answer">Stromule is billing, inventory and business management software from Kumpali Private Limited. It launches on {LAUNCH}. Leave your details and we will email you when early access opens.</p>
<ul class="lp-list"><li>One launch email, and early-access news until you withdraw.</li><li>No payment, no card, no obligation.</li><li>Your details are used only for Stromule updates and are not sold.</li></ul>
<p class="fine">Prefer to read first? See the guides for <a href="/for/retail-shops/">retail shops</a>, <a href="/for/wholesalers/">wholesalers</a>, <a href="/for/distributors/">distributors</a> and <a href="/for/service-businesses/">service businesses</a>.</p></div>
<div class="ea-card">{form_html()}</div></div></section></main>'''
    return head(title, desc, path, schema=schema) + body + footer(posts)


def landing_page(page: dict, posts) -> str:
    path = f'/for/{page["slug"]}/'
    crumbs = [('Home', '/'), (page['name'], path)]
    by_slug = {p.slug: p for p in posts}
    guides = [by_slug[s] for s in page['guides'] if s in by_slug]
    faq = page['faq']
    schema = [
        {'@type': 'WebPage', '@id': ORIGIN + path + '#page', 'url': ORIGIN + path, 'name': page['title'], 'description': page['description'],
         'inLanguage': 'en', 'isPartOf': {'@id': f'{ORIGIN}/#website'}, 'about': {'@id': f'{ORIGIN}/#software'},
         'audience': {'@type': 'BusinessAudience', 'name': page['name']}, 'dateModified': datetime.now(timezone.utc).date().isoformat()},
        breadcrumb_schema(crumbs),
        {'@type': 'FAQPage', '@id': ORIGIN + path + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
    ]
    problems = ''.join(f'<article class="lp-card"><h3>{e(t)}</h3><p>{e(b)}</p></article>' for t, b in page['problems'])
    design = ''.join(f'<li>{e(i)}</li>' for i in page['design'])
    steps = ''.join(f'<li>{e(i)}</li>' for i in page['steps'])
    faq_html = ''.join(f'<details><summary>{e(q)}<span aria-hidden="true">+</span></summary><div><p>{e(a)}</p></div></details>' for q, a in faq)
    guide_html = ''
    if guides:
        guide_html = ('<section class="lp-section"><div class="wrap"><h2>Practical guides</h2><ul class="post-grid">'
                      + ''.join(f'<li class="post-card"><a class="post-card-link" href="{g.url}"><span class="post-card-cat">{e(g.category)}</span>'
                                f'<h3>{e(g.title)}</h3><p>{e(g.description)}</p></a></li>' for g in guides) + '</ul></div></section>')
    others = ''.join(f'<a href="/for/{p["slug"]}/">{e(p["name"])}</a>' for p in PAGES if p['slug'] != page['slug'])
    body = f'''<main id="main"><section class="lp-hero"><div class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a></nav>
<span class="eyebrow">{e(page['name'])} · Launching {LAUNCH}</span>
<h1>{e(page['h1'])}</h1>
<p class="lp-answer">{e(page['answer'])}</p>
<p><a class="btn green" href="{cta_href(page['slug'])}" data-track="{page['slug']}-hero">Notify me at launch <span aria-hidden="true">→</span></a></p>
<p class="fine">Registration is not open yet and pricing is unannounced.</p></div></section>
<section class="lp-section"><div class="wrap"><h2>{e(page['problems_h'])}</h2><div class="lp-grid">{problems}</div></div></section>
<section class="lp-section lp-alt"><div class="wrap lp-split"><div><h2>{e(page['design_h'])}</h2><p>What Stromule does for this kind of business.</p></div><ul class="lp-list">{design}</ul></div></section>
<section class="lp-section"><div class="wrap lp-split"><div><h2>{e(page['steps_h'])}</h2><p>These steps work with a notebook or a spreadsheet, whether or not you ever use Stromule.</p></div><ol class="lp-list lp-steps">{steps}</ol></div></section>
{guide_html}
<section class="lp-section"><div class="wrap"><h2>Questions {e(page['name'].lower())} ask</h2><div class="faq">{faq_html}</div></div></section>
<section class="lp-section"><div class="wrap"><div class="blog-product-card"><div><span class="eyebrow">Launching {LAUNCH}</span><h2>Be told when early access opens.</h2>
<p>Leave your email and we will tell you when Stromule launches. No payment, and you can withdraw at any time.</p></div>
<a class="btn green" href="{cta_href(page['slug'])}" data-track="{page['slug']}-footer">Notify me at launch <span aria-hidden="true">→</span></a></div>
<nav class="lp-others" aria-label="Other business types"><span>Also for:</span>{others}</nav></div></section></main>'''
    return head(page['title'], page['description'], path, schema=schema) + body + footer(posts)


def build() -> None:
    posts = load_posts(datetime.now(timezone.utc))
    for folder in ('for', 'early-access'):
        shutil.rmtree(ROOT / folder, ignore_errors=True)
    write('/early-access/', early_access_page(posts))
    for page in PAGES:
        write(f'/for/{page["slug"]}/', landing_page(page, posts))
    missing = {g for p in PAGES for g in p['guides']} - {p.slug for p in posts}
    if missing:
        print(f'WARNING: landing pages link guides that are not published: {sorted(missing)}', file=sys.stderr)
    print(f'Pages: early-access + {len(PAGES)} landing pages -> for/, early-access/')


if __name__ == '__main__':
    build()
