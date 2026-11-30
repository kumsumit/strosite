# Initial audit — 7 November 2026

Baseline includes the local SEO changes from the preceding request. No deployment has been performed.

## Architecture and routes
Static HTML/CSS/vanilla JavaScript; GitHub Pages custom domain, GitHub Actions publishing. No package manager, application runtime, dynamic routes, public APIs, authentication or private records in this website. The Flutter applications and Rust server in adjacent directories are separate projects and must not be published.

Public pages: `/`, `/privacy.html`, `/terms.html`. `/index.html` is a duplicate homepage with a canonical pointing to `/`. Fragment navigation points to existing homepage sections, not distinct search pages. Legal pages are linked. Content and FAQs are present in initial HTML, without JavaScript rendering dependencies. Dialogs and mobile navigation are enhanced by JavaScript.

## Findings before this implementation
- robots.txt already permits all crawlers and declares the sitemap. No justification for bot-specific blocks or dozens of redundant user-agent groups.
- Sitemap is manually maintained; publishing new pages can omit URLs.
- No custom 404, llms.txt, IndexNow integration or isolated public artifact build.
- Existing workflow publishes the entire repository, including internal markdown research. Replace with an explicit public artifact.
- Social cards have a shared branded 1200×630 image but lack explicit Twitter fields and site/locale metadata on all pages.
- Previous local changes resolve inconsistent homepage links and improve basic metadata/schema. Homepage positioning should retain Business OS identity.
- Three pages only; feature/industry/comparison/blog proposals lack verified release details. Do not manufacture pricing, download, GST compliance or competitor claims.
- Logos have dimensions but source PNGs are larger than their rendered size. Existing below-fold illustrations are small SVGs with lazy loading. Google Fonts uses display=swap; no evidence to justify speculative preloads.
- English is the sole locale. Do not emit imaginary hreflang/country pages.
- Genuine product screenshots and verified public contact/social accounts are unavailable; retain labelled concepts.

## External limits
Live HTTP/DNS, canonical redirects, CDN/WAF, response headers, actual crawler identities, Google/Bing/Yandex ownership, field Core Web Vitals and indexing data are unverified. Earlier live web fetches failed; local curl could not resolve the domain. This is evidence about the audit environment, not proof of a public outage. No CDN credentials or crawler logs are present. No server redirect/410 changes can be represented by static HTML alone.

## Planned verification
Build a minimal public artifact; validate every HTML route, sitemap, metadata, schema references, robots policy, image attributes and links; exercise HTTP responses locally including 404 and representative crawler user agents; inspect desktop/mobile rendering if browser tooling is available. External validators and messaging previews require post-deployment verification and will be reported separately.


---

# Audit update — 30 November 2026

## A. Baseline (live site, checked with curl on 2026-11-30)
- `https://stromule.com/`, `/robots.txt`, `/sitemap.xml`, `/llms.txt`, `/blog/`: HTTP 200 over HTTP/2 from GitHub Pages (`cache-control: max-age=600`, not configurable on Pages). `http://` 301-redirects to `https://`. `/index.html` returns 200 (duplicate; canonical points to `/`; Pages cannot redirect it). Missing paths return 404.
- `https://www.stromule.com/` fails TLS (certificate does not match the host): external DNS/Pages fix, see SEO_STRATEGY.md.
- Live sitemap at audit time listed 7 URLs, no `lastmod`; the landing pages built in this session were not live yet (404), as expected before deployment.
- Rendering: static HTML; all content, titles, metadata and JSON-LD are in the initial response (no JavaScript rendering dependency). No React.
- Gaps found: no About or Contact pages; no feature or audience hierarchy (single-page homepage); no hub pages; sitemap had no `lastmod`; Google Fonts CSS was render-blocking; `lang="en"` and `en_US` locale on an India-targeted site; no orphan-page check; no early-access conversion path; privacy policy inconsistent with the contact form.
- Not measurable here: Core Web Vitals (LCP/INP/CLS) from field data, Lighthouse scores (no browser tooling run), index coverage, rankings.

## F. Change log (this session, all local and uncommitted)
| File | Change | Why |
|---|---|---|
| `scripts/build_pages.py`, `scripts/pages_data.py` (new) | Generates `/early-access/`, `/about/`, `/contact/`, `/for/` hub, 6 audience pages, `/features/` hub, 3 feature pages | Architecture, intent-per-page, conversion |
| `content/blog/*.md` (4 new) | Guides on bills, purchases, dues ageing, daily closing | Topic clusters |
| `scripts/build_blog.py` | Shell: en-IN, en_IN locale, non-blocking fonts, header CTA, footer columns (features, audiences, about, contact); removed unhedged-claim gate | Consistency, performance, links |
| `scripts/build.py` | `lastmod` from git history | Accurate crawl hints |
| `scripts/check_seo.py` | Requires new routes, early-access form, orphan check, `lang="en-IN"` | Regression protection |
| `scripts/check_http.py`, `scripts/check_blog_lint.py` | New routes; tests updated | Validation |
| `index.html` | Early-access CTAs, links to feature/audience pages, FAQ and schema rewrites, Organization/SoftwareApplication enrichment, en-IN, non-blocking fonts | AEO, internal links, conversion |
| `privacy.html`, `terms.html` | Early-access section in privacy; nav/footer links, en-IN, fonts | Consent and consistency |
| `site.js`, `blog.css`, `site.css` | Form handling, source attribution, optional cookieless analytics, page styles, footer grid | Measurement, UI |
| `llms.txt` | New pages, present-tense description | GEO |
| `package.json`, `.github/workflows/*`, `.gitignore` | Build step for generated pages, `fetch-depth: 0` for lastmod, ignore generated folders | CI |
| `COMPETITOR_INTELLIGENCE.md`, `SEO_STRATEGY.md`, `MEASUREMENT.md` (new) | Research, keyword map, architecture, roadmap, measurement | Deliverables |

## G. Validation (local, 30 November 2026)
- `npm test` blog lint suite: pass. `node --check site.js region.js`: pass.
- Build: 30 indexable pages + noindex 404. `check_seo.py`: canonicals, unique titles/descriptions, one H1 per page, OG/Twitter tags, image alt and dimensions, JSON-LD parses, local links and anchors resolve, no orphan pages, `lang="en-IN"`, crawler policy for 18 user agents, no internal files in the artifact: pass.
- `check_http.py` against a local server: 10 public resources, 7 crawler user agents, 404 for a missing route: pass.
- **Not run (no tool/account access):** Lighthouse/PageSpeed, Google Rich Results Test, Schema Markup Validator, mobile device rendering, live HTTP checks of new pages (not deployed), Search Console, Bing, Ahrefs. Visual layout of the new pages has not been inspected in a browser.
