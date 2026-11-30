# Stromule SEO, AEO and GEO strategy — 30 November 2026

Evidence base: `COMPETITOR_INTELLIGENCE.md` (12 competitors, official sites, fetched 2026-11-30) and the repository. **Search volume, keyword difficulty, CPC, rankings and traffic: unavailable** (no keyword-tool, Search Console or analytics access). Priorities below rest on relevance and intent, not on numbers.

## C. Keyword map (India)
Funnel: A = awareness, C = consideration, D = decision. "Coverage" = what the researched competitors visibly do (own-site titles/headings), not rankings.

| Primary keyword | Intent | Audience | Funnel | Target page | Secondary / related questions | Competitor coverage |
|---|---|---|---|---|---|---|
| billing and inventory software | commercial | small shops | C | `/` (home) | billing and stock in one system; Excel vs software | All; Vyapar/myBillBook lead with "GST billing" |
| inventory management software for small business | commercial | shops, wholesalers | C | `/features/inventory-management/` | what is inventory management; reorder level formula; multi-location | Zoho, Tally (`/inventory-management-software/…`), Odoo, GoFrugal |
| shop billing software | commercial | retail | C | `/features/billing/` | what a bill must show; quotation vs bill | Vyapar, myBillBook, Marg, BUSY |
| kirana shop management software | commercial | kirana | C | `/for/kirana-stores/` | udhaar management; kirana billing | Vyapar (grocery/kirana pages), Marg (grocery page) |
| customer credit / udhaar management | commercial + info | kirana, wholesale | A–C | `/features/customer-credit/` + blog | what is a party ledger; ageing report | Vyapar (khata in features); few dedicated pages |
| retail shop management software | commercial | retail | C | `/for/retail-shops/` | stock count routine; billing at the counter | GoFrugal (~91 retail pages), Vyapar |
| wholesale inventory management software | commercial | wholesalers | C | `/for/wholesalers/` | party ledger; godown stock | BUSY, Marg (distribution) |
| distributor software India | commercial | distributors | C | `/for/distributors/` | retailer credit; supplier orders | Marg, GoFrugal (distribution ~28) |
| inventory software for small manufacturers | commercial | manufacturers | C | `/for/manufacturers/` | reorder level for raw material | Tally, Odoo, ERPNext |
| business software for service businesses | commercial | service | C | `/for/service-businesses/` | advance payments; customer records | Few; mostly generic |
| how to track stock in a small shop | informational | owners | A | blog (exists) | weekly count; shrinkage | Generic |
| what a sales bill must show | informational | owners | A | blog (new) | bill number; credit bill | Vyapar/myBillBook format pages (formats, not guidance) |
| how to plan purchases / supplier orders | informational | owners | A | blog (new) | purchase order; reorder | Thin |
| customer dues ageing report | informational | wholesalers | A | blog (new) | receivables; credit limits | Thin |
| offline inventory management software | commercial | all | C | **not created** (offline claim needs product validation) | works without internet | Vyapar/GoFrugal mention offline; unverified |
| employee attendance software | commercial | service | C | **not created** (not a launch focus; low differentiation) | attendance and leave | Many |
| GST billing software, GST invoice format | commercial | all | C–D | **not created** (see below) | e-invoice, HSN | Dominant at Vyapar, myBillBook, Tally, BUSY |

**Deliberately not targeted yet**: GST/HSN/e-invoice/e-way-bill content. It is the largest cluster at Tally (~576 URLs) and myBillBook (~100+), but it needs accurate, maintained tax content and a confirmed GST feature set. Neither exists in the repository. Tax content that goes stale is worse than none.

## D. Architecture (implemented)
```
/                         home: billing + inventory + business software (broad intent)
/features/                hub
  /features/inventory-management/
  /features/billing/
  /features/customer-credit/
/for/                     hub
  /for/kirana-stores/  /for/retail-shops/  /for/wholesalers/
  /for/distributors/   /for/service-businesses/  /for/manufacturers/
/blog/  (+ /blog/category/<slug>/, 7 guides)   topical cluster: billing, inventory, purchases, credit, operations
/early-access/            conversion page (one CTA target for every page)
/about/  /contact/        company and trust (Kumpali ↔ Stromule ↔ Pangeabuy stated plainly)
/privacy.html  /terms.html
```
Rules applied: one primary intent per page; hubs link down, pages link up (breadcrumbs) and sideways ("Also see"); every page links to its guides and to `/early-access/`; footers link features, audiences, about and contact on every page; `check_seo.py` fails on orphan pages.

**Pages not created, on purpose**: comparison / "alternatives" pages (see below), pharmacy/garment/hardware verticals, Hindi pages, pricing page, city pages. Each would be thin, unverified or doorway-like today.

## Comparison and alternatives pages — not published
The brief allows them only with enough real product information for an honest comparison. The repository has no product documentation, feature list or screenshots, and `FEATURE_STATUS` for Stromule is unverified (below). Competitor details are verified only at the level in `COMPETITOR_INTELLIGENCE.md` (their own claims). Publishing "Stromule vs Vyapar/Tally/Zoho" now would mean asserting features Stromule may not have. **Open gap worth taking later**: Vyapar, GoFrugal, Ginesys and Zoho India have no comparison pages; myBillBook has many (some messy); Tally's "alternatives" page is self-promotional. A dated, disclosed, fair comparison published by Stromule/Kumpali would be unusual in this market. Prerequisite: a signed-off feature ledger.

## AEO and GEO — what is implemented
- Answer-first opening on every landing, feature and guide page (one or two sentences that define the topic and state what Stromule does), question-style headings and FAQs, tables for definitions and ageing, numbered steps.
- JSON-LD: Organization (with description, areaServed India, slogan, knowsAbout), WebSite, WebPage + SoftwareApplication (no price, rating or review), BreadcrumbList on every non-home page, FAQPage on landing/feature pages and guides, BlogPosting, AboutPage, ContactPage, CollectionPage. No rating, review, price or customer-count markup anywhere.
- `llms.txt` kept and updated: short, factual, lists all key pages. It is a convenience for AI crawlers, not a ranking lever, and is not a substitute for crawlable HTML (all content is in static HTML).
- `robots.txt` allows all crawlers, including search and AI agents. No hidden text, no fabricated citations.
- Relationship stated consistently on `/about/`, homepage FAQ and schema: Kumpali Private Limited makes Stromule and also runs Pangeabuy; the two are separate products.

## Content strategy
Existing: 3 starter guides (stock, credit, spreadsheets). Added: 4 (bill checklist, purchase planning, dues ageing, daily closing). Clusters: billing, inventory, purchases, customer dues, operations. **Gaps and next topics** (each needs an original example or template, not generic copy): kirana-specific stock routine and festival-season buying; GST-free "bill format" generator (interactive, no phone gate; Vyapar gates formats behind app prompts); reorder-level calculator (link asset); wholesale credit-limit policy template; Excel-to-CSV inventory import guide; Hindi versions only after product support. Every post needs a named author or reviewer, a date, and a real example from a real shop where possible. The four new posts are marked AI-assisted and machine-checked; have a shopkeeper or accountant review them and add first-hand detail.

## H. Remaining work — needs you
| Item | Needs |
|---|---|
| **Feature ledger (blocking)**: confirm which of billing, quotations, returns, multi-location inventory, CSV import, purchase orders, party ledgers, attendance/leave, offline-first, Copilot exist on 14 Dec 2026 | Product information not in the repo. The site now describes these as the product (per your instruction to drop "in development"); anything not shipping at launch must be corrected before launch |
| Search Console + Bing Webmaster verification, submit sitemap, monitor queries | Account access |
| Analytics (Plausible on, or GA4) and goals | Account + privacy-policy update; see `MEASUREMENT.md` |
| Real keyword volumes/difficulty | Paid tool (Ahrefs/Semrush/Keyword Planner) |
| `www.stromule.com` returns a TLS error (certificate does not cover www) | DNS/GitHub Pages: add a `www` CNAME to the Pages host so GitHub issues a cert and redirects to the apex |
| Verified contact email/phone, registered address, CIN, support hours | Company information; then add `ContactPoint` and address to Organization schema |
| Real screenshots/demo video, named beta testimonials | Product + consent |
| Pricing page with Offer markup | Pricing decision |
| Legal pages still say "in development / conceptual" | Legal review (left unchanged deliberately) |
| Authority building: Kumpali/Stromule on startup and software directories (e.g. relevant Indian SaaS directories), founder profile, honest press about the launch, guest guides for trade bodies | Outreach and approval; no purchased links |
| Deployment, IndexNow submission, external form tests | Your approval (nothing deployed or submitted) |
| Forminit: confirm custom fields (`src`, `utm_*`, `consent`) are accepted; ideally a separate early-access form | Forminit dashboard |

## I. 90-day roadmap
**Days 1–14 (launch readiness):** resolve the feature ledger and correct any copy; deploy; verify Search Console and Bing; submit sitemap; fix `www` DNS; set up analytics goals; run PageSpeed Insights and Rich Results Test on the live URLs; confirm form fields in Forminit.
**Days 15–45 (foundation):** publish pricing page once decided; add contact details and address to schema; add screenshots/demo; add 2 guides per week with real examples (kirana festival buying, wholesale credit policy, Excel-to-CSV import); ship one free tool (reorder-level calculator); first outreach to 5 directories.
**Days 46–90 (expand):** review Search Console queries and expand only pages with impressions (candidates: pharmacy, garments, hardware, mobile shop verticals, each with unique content); publish first fair comparison (the competitor with the most visible overlap) once the feature ledger is signed off; Hindi pages if the product supports it; refresh guides with updated dates; review sign-up rate per `src` and fix weak pages.
Success measures: impressions and clicks per landing page (Search Console); early-access sign-ups per `src` (Forminit); crawl/index coverage; AI-citation checks done manually by asking the main assistants about "Stromule" monthly. **No ranking, indexing or citation improvement should be claimed until observed.**
