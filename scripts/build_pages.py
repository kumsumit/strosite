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
from pages_data import FEATURES, PAGES  # noqa: E402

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
         'inLanguage': 'en-IN', 'isPartOf': {'@id': f'{ORIGIN}/#website'}, 'about': {'@id': f'{ORIGIN}/#software'}},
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


def landing_page(page: dict, posts, base: str = 'for') -> str:
    path = f'/{base}/{page["slug"]}/'
    hub = {'for': ('Who it’s for', '/for/'), 'features': ('Features', '/features/')}[base]
    crumbs = [('Home', '/'), hub, (page['name'], path)]
    by_slug = {p.slug: p for p in posts}
    guides = [by_slug[s] for s in page['guides'] if s in by_slug]
    faq = page['faq']
    schema = [
        {'@type': 'WebPage', '@id': ORIGIN + path + '#page', 'url': ORIGIN + path, 'name': page['title'], 'description': page['description'],
         'inLanguage': 'en-IN', 'isPartOf': {'@id': f'{ORIGIN}/#website'}, 'about': {'@id': f'{ORIGIN}/#software'},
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
    siblings = PAGES if base == 'for' else FEATURES
    others = ''.join(f'<a href="/{base}/{p["slug"]}/">{e(p["name"])}</a>' for p in siblings if p['slug'] != page['slug'])
    table = ''
    if page.get('table'):
        cap, heads, rows = page['table']
        table = ('<section class="lp-section lp-alt"><div class="wrap"><div class="table-wrap"><table><caption>' + e(cap) + '</caption><thead><tr>' + ''.join(f'<th scope="col">{e(h)}</th>' for h in heads)
                 + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div></div></section>')
    body = f'''<main id="main"><section class="lp-hero"><div class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="{hub[1]}">{hub[0]}</a></nav>
<span class="eyebrow">{e(page['name'])} · Launching {LAUNCH}</span>
<h1>{e(page['h1'])}</h1>
<p class="lp-answer">{e(page['answer'])}</p>
<p><a class="btn green" href="{cta_href(page['slug'])}" data-track="{page['slug']}-hero">Notify me at launch <span aria-hidden="true">→</span></a></p>
<p class="fine">Registration is not open yet and pricing is unannounced.</p></div></section>
<section class="lp-section"><div class="wrap"><h2>{e(page['problems_h'])}</h2><div class="lp-grid">{problems}</div></div></section>
{table}
<section class="lp-section lp-alt"><div class="wrap lp-split"><div><h2>{e(page['design_h'])}</h2><p>What Stromule does for this kind of business.</p></div><ul class="lp-list">{design}</ul></div></section>
<section class="lp-section"><div class="wrap lp-split"><div><h2>{e(page['steps_h'])}</h2><p>These steps work with a notebook or a spreadsheet, whether or not you ever use Stromule.</p></div><ol class="lp-list lp-steps">{steps}</ol></div></section>
{guide_html}
<section class="lp-section"><div class="wrap"><h2>Questions {e(page['name'].lower())} ask</h2><div class="faq">{faq_html}</div></div></section>
<section class="lp-section"><div class="wrap"><div class="blog-product-card"><div><span class="eyebrow">Launching {LAUNCH}</span><h2>Be told when early access opens.</h2>
<p>Leave your email and we will tell you when Stromule launches. No payment, and you can withdraw at any time.</p></div>
<a class="btn green" href="{cta_href(page['slug'])}" data-track="{page['slug']}-footer">Notify me at launch <span aria-hidden="true">→</span></a></div>
<nav class="lp-others" aria-label="Related pages"><span>Also see:</span>{others}</nav></div></section></main>'''
    return head(page['title'], page['description'], path, schema=schema) + body + footer(posts)


def hub_page(base: str, posts) -> str:
    items = PAGES if base == 'for' else FEATURES
    path = f'/{base}/'
    if base == 'for':
        title, h1 = 'Business Software by Business Type | Stromule', 'Stromule for your kind of business'
        desc = 'Billing, stock and credit software for kirana stores, retail shops, wholesalers, distributors, service businesses and small manufacturers. Launches 14 Dec 2026.'
        lead = 'Different businesses keep different books. Choose yours to see how Stromule handles billing, stock and credit for it.'
        name = 'Who it’s for'
    else:
        title, h1 = 'Billing, Inventory and Credit Features | Stromule', 'What Stromule does'
        desc = 'Stromule features explained in plain language: inventory management, shop billing and customer credit with party ledgers. Launches 14 December 2026.'
        lead = 'Three jobs run every small business: billing, stock and credit. Each page explains the job, the common problems and how Stromule handles it.'
        name = 'Features'
    crumbs = [('Home', '/'), (name, path)]
    schema = [{'@type': 'CollectionPage', '@id': ORIGIN + path + '#page', 'url': ORIGIN + path, 'name': title, 'description': desc,
               'inLanguage': 'en-IN', 'isPartOf': {'@id': f'{ORIGIN}/#website'}}, breadcrumb_schema(crumbs)]
    cards = ''.join(f'<li class="post-card"><a class="post-card-link" href="/{base}/{p["slug"]}/"><span class="post-card-cat">{e(p["name"])}</span>'
                    f'<h2 class="h3">{e(p["h1"])}</h2><p>{e(p["description"])}</p></a></li>' for p in items)
    body = (f'<main id="main"><section class="lp-hero"><div class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a></nav>'
            f'<span class="eyebrow">Launching {LAUNCH}</span><h1>{e(h1)}</h1><p class="lp-answer">{e(lead)}</p></div></section>'
            f'<section class="lp-section"><div class="wrap"><ul class="post-grid">{cards}</ul></div></section>'
            f'<section class="lp-section"><div class="wrap"><div class="blog-product-card"><div><span class="eyebrow">Launching {LAUNCH}</span><h2>Be told when early access opens.</h2>'
            f'<p>Leave your email and we will tell you when Stromule launches. No payment, and you can withdraw at any time.</p></div>'
            f'<a class="btn green" href="{cta_href(base + "-hub")}" data-track="{base}-hub">Notify me at launch <span aria-hidden="true">→</span></a></div></div></section></main>')
    return head(title, desc, path, schema=schema) + body + footer(posts)


def about_page(posts) -> str:
    path = '/about/'
    title = 'About Stromule and Kumpali Private Limited'
    desc = 'Stromule is billing, inventory and business management software made by Kumpali Private Limited for small businesses in India and beyond. Launching 14 December 2026.'
    crumbs = [('Home', '/'), ('About', path)]
    schema = [
        {'@type': 'AboutPage', '@id': ORIGIN + path + '#page', 'url': ORIGIN + path, 'name': title, 'description': desc, 'inLanguage': 'en-IN',
         'isPartOf': {'@id': f'{ORIGIN}/#website'}, 'about': {'@id': f'{ORIGIN}/#organization'}, 'mainEntity': {'@id': f'{ORIGIN}/#organization'}},
        breadcrumb_schema(crumbs),
    ]
    body = f'''<main id="main"><section class="lp-hero"><div class="wrap"><nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a></nav>
<span class="eyebrow">About</span><h1>About Stromule and Kumpali Private Limited</h1>
<p class="lp-answer">Stromule is billing, inventory and business management software for small businesses. It is made by Kumpali Private Limited and launches on {LAUNCH}. India is its first market.</p></div></section>
<section class="lp-section"><div class="wrap lp-split"><div><h2>What Stromule is</h2></div><div class="post-body"><p>Stromule connects the daily work of a small business: bills, stock, purchases, customer and supplier accounts and staff records. A sale recorded once updates stock, the customer’s ledger and the day’s report, so the same numbers are not typed into a billing app, a stock sheet and an accounts book.</p>
<p>It is built for retail shops, kirana stores, wholesalers, distributors, small manufacturers and service businesses. See <a href="/features/">what Stromule does</a> and <a href="/for/">how it fits each kind of business</a>.</p></div></div></section>
<section class="lp-section lp-alt"><div class="wrap lp-split"><div><h2>Who makes it</h2></div><div class="post-body"><p><strong><a href="https://www.kumpali.com" rel="noopener">Kumpali Private Limited</a></strong> is the company behind Stromule. Its approach is summed up in one line: technology that feels useful in real life.</p>
<p>Kumpali also runs <strong>Pangeabuy</strong>, a connected commerce network for discovering products from local businesses. Stromule and Pangeabuy are separate products. A business’s records stay private to its Stromule account unless the business chooses to share them. Learn more at <a href="https://pangeabuy.com" rel="noopener">pangeabuy.com</a>.</p></div></div></section>
<section class="lp-section"><div class="wrap lp-split"><div><h2>How we write</h2></div><div class="post-body"><p>Our <a href="/blog/">guides</a> are practical and free of hype. They explain the work first and mention Stromule only where it is relevant. Guides marked AI-assisted are checked automatically before publishing.</p>
<p>We do not publish customer counts, ratings or testimonials that we cannot show. Pricing has not been announced.</p></div></div></section>
<section class="lp-section"><div class="wrap"><div class="blog-product-card"><div><span class="eyebrow">Questions or feedback</span><h2>Talk to us.</h2><p>Use the contact form, or ask to be told when early access opens.</p></div>
<a class="btn green" href="/contact/">Contact us <span aria-hidden="true">→</span></a></div></div></section></main>'''
    return head(title, desc, path, schema=schema) + body + footer(posts)


def contact_page(posts) -> str:
    path = '/contact/'
    title = 'Contact Stromule | Kumpali Private Limited'
    desc = 'Send a question or feedback to the Stromule team at Kumpali Private Limited using the contact form. For launch updates, use the early-access page instead.'
    crumbs = [('Home', '/'), ('Contact', path)]
    schema = [
        {'@type': 'ContactPage', '@id': ORIGIN + path + '#page', 'url': ORIGIN + path, 'name': title, 'description': desc, 'inLanguage': 'en-IN',
         'isPartOf': {'@id': f'{ORIGIN}/#website'}, 'about': {'@id': f'{ORIGIN}/#organization'}},
        breadcrumb_schema(crumbs),
    ]
    form = ('''<form class="ea-form" id="contact-form" novalidate><label>Name<input type="text" name="fi-sender-fullName" autocomplete="name" required maxlength="100"></label>
<label>Email<input type="email" name="fi-sender-email" autocomplete="email" required></label>
<label>Phone (optional)<input type="tel" name="fi-sender-phone" autocomplete="tel" maxlength="30"></label>
<label>Message<textarea name="fi-text-message" rows="5" required maxlength="5000"></textarea></label>
<p class="ea-status" id="contact-status" role="status" aria-live="polite"></p>
<button type="submit" class="btn green">Send message <span aria-hidden="true">↗</span></button>
<p class="fine">We use your details only to answer you. See the <a href="/privacy.html#early-access">privacy notice</a>.</p></form>''')
    body = f'''<main id="main"><section class="lp-hero"><div class="wrap lp-hero-grid"><div><nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a></nav>
<span class="eyebrow">Contact</span><h1>Contact the Stromule team</h1>
<p class="lp-answer">Questions, feedback or partnership ideas for Stromule and Kumpali Private Limited can be sent with this form. A public email address and phone number have not been published yet.</p>
<p class="fine">Want launch news instead? Use the <a href="/early-access/">early-access page</a>.</p></div><div class="ea-card">{form}</div></div></section></main>'''
    return head(title, desc, path, schema=schema) + body + footer(posts)


def build() -> None:
    posts = load_posts(datetime.now(timezone.utc))
    for folder in ('for', 'features', 'early-access', 'about', 'contact'):
        shutil.rmtree(ROOT / folder, ignore_errors=True)
    write('/early-access/', early_access_page(posts))
    write('/for/', hub_page('for', posts))
    write('/features/', hub_page('features', posts))
    for page in PAGES:
        write(f'/for/{page["slug"]}/', landing_page(page, posts))
    for page in FEATURES:
        write(f'/features/{page["slug"]}/', landing_page(page, posts, 'features'))
    write('/about/', about_page(posts))
    write('/contact/', contact_page(posts))
    missing = {g for p in PAGES + FEATURES for g in p['guides']} - {p.slug for p in posts}
    if missing:
        print(f'WARNING: landing pages link guides that are not published: {sorted(missing)}', file=sys.stderr)
    print(f'Pages: early-access, about, contact, 2 hubs, {len(PAGES)} audience and {len(FEATURES)} feature pages')


if __name__ == '__main__':
    build()
