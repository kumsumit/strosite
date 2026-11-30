# Competitor intelligence — fetched 30 November 2026

Sources: each competitor's official website, fetched with curl/WebFetch on 2026-11-30. Titles, meta descriptions, headings, sitemap counts and JSON-LD types come from the fetched HTML and sitemaps. User counts, ratings and "#1" statements are the **competitors' own claims, not verified**. No traffic, ranking, search-volume or keyword-difficulty data was collected (no tool access): all such metrics are **unavailable**. Sitemap counts by a summariser (GoFrugal, Ginesys, ERPNext) are approximate. Nothing here is to be copied; it is used to find gaps.

## Synthesis for Stromule

| Pattern seen | Who | What it means for Stromule |
|---|---|---|
| Templated vertical pages at scale (retail types, kirana, pharmacy, etc.) | Vyapar (~49 retail verticals), myBillBook (49 + wide verticals), Tally (97 commercial URLs), BUSY (20+), Marg (~40), GoFrugal (~91 retail), Odoo (~60) | Vertical long-tail is how this market is won. Stromule has 6 audience pages: expand only where each page can be genuinely different (see keyword map). |
| GST / compliance / formats libraries drive traffic | Tally (~576 GST URLs), myBillBook (104 + e-way bill + e-invoice), Vyapar (invoice/quotation formats), BUSY (HSN/SAC) | Cannot compete on breadth. Do not publish tax content until it can be accurate and maintained. Free tools (bill format, reorder calculator) are the realistic link assets. |
| Comparison / alternative pages | myBillBook (many), Odoo (36), Unicommerce (3), EasyEcom (2), ERPNext (6); none at Vyapar, GoFrugal, Ginesys, Zoho India | Open space only for an honest, dated, disclosed comparison, and only once Stromule's real feature set is documented. |
| Schema is uneven | BUSY/EasyEcom rich; Tally partial; Zoho India Organization only; Marg/Vyapar include FAQPage but with errors | Ship clean SoftwareApplication, FAQPage, BreadcrumbList, Article from the start. Rating/Review markup only with real reviews. |
| Heading/canonical hygiene errors | Vyapar (`__trashed` canonical), Marg (mega-menu text in H2, domain split), Ginesys (stray H2s), ERPNext (stale sitemap) | A clean build that validates canonicals, headings and sitemap is a quiet advantage. Stromule's check_seo.py enforces this. |
| Transparent INR pricing | Tally (from ₹750), Zoho (₹999–4,999/mo), Ginesys (₹3,500–7,500/user/mo), myBillBook (₹291+/mo shown), Odoo, ERPNext | Pricing is unannounced. Publish a price page, with Offer markup, the day pricing is real. Do not invent it. |
| Local vocabulary and language | Vyapar ("kirana", "khata", 9+ languages), myBillBook (/hi/ folder) | Stromule's udhaar/khata content is on-pattern. Hindi pages are an opportunity once the product supports Hindi. Not claimed today. |

Per-competitor detail follows (raw reports).


---

## Competitor SEO research: Vyapar, myBillBook, Marg ERP (fetched 2026-11-30)

Method: raw HTML fetched with curl (HTTP 200 unless noted); title, meta, H1/H2, canonical and JSON-LD types parsed from source (raw files in scratchpad/raw). No traffic, volume or ranking data collected. "Unverified" = not confirmable from fetched HTML. User counts are the competitors' own claims.

### 1. Vyapar (vyaparapp.in)

**Source: https://vyaparapp.in/**
- Observation: Title "Best GST Billing Software for Small Businesses (2026) | Vyapar". H1 "Best GST Billing Software for Small Businesses in India"; 15+ H2s incl. "One Billing Software Across Industries", "Multi-Language Support Across India". JSON-LD: Organization, WebSite+SearchAction, SoftwareApplication, AggregateRating, Offer, FAQPage, VideoObject. Self-claimed: "1.5 Cr+ businesses", "1 Cr+ app downloads", "9+ Indian languages", press-coverage section. Phone-number download modals.
- Why it matters: Year in title plus large user claim is the standard SERP pattern; long FAQ on the head term.
- Opportunity: Skip unverifiable counts; lead with a specific benefit and "2026" freshness.

**Source: https://vyaparapp.in/sitemap.xml and /sitemap (HTML)**
- Observation: XML sitemap has only 28 URLs (tools, pricing, about, thermal-printer pages). The HTML sitemap lists ~726 links: /free/ 242 (about 49 are /free/billing-software-for-retail-shop/{industry}: grocery-store, pharmacy, jewellery-shop, sweet-shop, vegetable-shop, milk-dairy, mobile-shop, hardware-stores, fmcg-distributor...), /invoice-formats/ 87, /quotation-formats/ 47, /guides/ 35, /use-cases/ 26, /receipt-format/ 24, /account-format/ 23, /balance-sheet-formats/ 22, /tools/ 17, /city/ 15, /pos-software/ 15, /success-stories/ 10. robots.txt explicitly allows GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot.
- Why it matters: Programmatic template/format library funnels to app download; most pages are absent from the XML sitemap.
- Opportunity: Fewer, higher-quality Indian formats tied to a free generator; complete XML sitemap.

**Source: https://vyaparapp.in/free/billing-software-for-retail-shop/grocery-store**
- Observation: Title "Best Grocery Billing Software (2026)". H1 "Grocery Billing Software". H2s: trust claim, problems solved, features (batch/expiry, multi-unit, khata credit), hardware integrations, pricing, FAQs. JSON-LD: FAQPage, BreadcrumbList, WebPage (no SoftwareApplication).
- Why it matters: Kirana vertical uses local vocabulary ("kirana", "khata").
- Opportunity: Go deeper on local terms and Hindi; add SoftwareApplication schema.

**Source: https://vyaparapp.in/free/billing-software-for-retail-shop/pharmacy**
- Observation: Title "Best Pharmacy Billing Software in India [2026] | Vyapar"; meta claims "Trusted by 10,000+ pharmacies". Canonical points to a URL containing "__trashed" (misconfiguration). No FAQPage schema despite FAQ text. H2 includes "Vyapar vs Manual Billing vs Generic Billing Tools" and drug-licence compliance sections.
- Why it matters: Even the leader has technical SEO errors.
- Opportunity: Clean canonicals and consistent schema from day one.

**Source: https://vyaparapp.in/invoice-formats/kirana-store**
- Observation: Title "Kirana Store Bill Format Free Download". H1 "Kirana Store Bill Format". H2s include "What is a Kirana Store Bill?", kirana vs supermarket, tips, FAQ; ends by pitching the app over a static template. JSON-LD: Q&A, BreadcrumbList, WebPage.
- Opportunity: Instant interactive kirana bill generator, no phone gate.

**Source: https://vyaparapp.in/pricing**
- Observation: Title "Vyapar Plans and Pricing"; HTML ~5 KB, no H1/H2/JSON-LD (client-rendered). Prices unverified. No comparison/alternative pages found in the ~726-link sitemap (searched vs-, alternative, compar, mybillbook, marg).
- Opportunity: Server-rendered pricing with FAQ; comparison pages are unclaimed by Vyapar.

**Source: https://vyaparapp.in/blog/excel-vs-accounting-software/**
- Observation: Title "Excel vs Accounting Software: When Should You Switch? | Vyapar App". JSON-LD: BlogPosting, Person, FAQPage, BreadcrumbList. About 10 question-style H2s. WordPress /blog/ with ~126 posts (post-sitemap); mostly top-of-funnel definitions and GST topics.
- Opportunity: Fewer, practical Indian posts with author, date and FAQ markup.

**Gaps:** my guessed /free/gst-billing-software returned 404 (real GST page unverified). Full nav seen only as Home, Pricing, About Us, Desktop, Partner With Us, Login. Testimonial text not captured.

### 2. myBillBook (mybillbook.in)

**Source: https://mybillbook.in/**
- Observation: Title "Billing Software for Small Businesses in India | myBillBook". H1 "Best GST Billing Software for Small Businesses in India". H2s: "Built for Every Industry", "Stop Chasing Payments. Let AI Follow Up.", "100% Free Complete Account Setup", FAQ. JSON-LD: Organization, WebSite, SoftwareApplication, AggregateRating, FAQPage, VideoObject. Claim: "Trusted by 1 Crore+ Businesses".
- Why it matters: Same head-term pattern as Vyapar, with an AI angle.
- Opportunity: Pick a distinct angle rather than mirroring the head-term pattern.

**Source: https://mybillbook.in/sitemap.xml (index of 3 files)**
- Observation: /products-sitemap.xml has 14 URLs (pricing-plans, customer-reviews, free tools: invoice generator, barcode generator, GST calculator, late-fee and EMI calculators, CA/ICAI page). /s/page-sitemap.xml has 767 URLs: gst-goods-and-services-tax 104, billing-software-for-retail-shop 49, business-loan 44, features 39, e-way-bill 36, gst-e-invoice 30, bill-format 27, business-ideas-in-india 26, quotation-format 24, pos-billing-software 20, plus nic-code/sac-code. Blog: 366 posts (/blog/post-sitemap.xml). A small /hi/ folder exists.
- Why it matters: Largest topical hub: GST/compliance plus adjacent loan and business-idea content.
- Opportunity: Own a tighter GST/e-invoicing/e-way-bill cluster with fresher, accurate content.

**Source: https://mybillbook.in/s/marg-alternative/ and /s/mybillbook-vs-vyapar/**
- Observation: Sitemap lists alternative/versus pages: vyapaar-alternative, tally-alternative(s), zoho-alternative, quickbooks-alternative, swipe-alternative, marg-alternative, mybillbook-vs-vyapar/-tally/-zoho/-swipe. Marg page: title "Best Marg Alternative in 2026", H2s on why businesses look for alternatives, a 3-step switch, and a vs table. Vyapar page: feature and pricing comparison, verdict. Both carry FAQPage and BreadcrumbList. Messy: canonical differs from fetched URL (/mybillbook-vs-vyapaarapp/), and duplicate-looking variants (-old, -v2).
- Why it matters: myBillBook targets switchers directly.
- Opportunity: Accurate, dated "Stromule vs X" pages; clean URLs.

**Source: https://mybillbook.in/s/billing-software-for-fmcg-businesses/ and /s/pos-billing-software/pharmacy/**
- Observation: FMCG title "FMCG Billing Software for Small Businesses | myBillBook" (canonical /s/fmcg-billing-software/), H2 "Just ₹199 per month!", FAQPage. Pharmacy POS page has Offer and SoftwareApplication. Vertical coverage is wide (plumbing, fertilizer, laundry, photo studio, pet shop, tyre shop, pre-schools, NGO).
- Opportunity: Start with the 15-20 largest Indian verticals with real screenshots.

**Source: https://mybillbook.in/pricing-plans**
- Observation: Title "myBillBook Pricing Plans | Monthly & Yearly Billing Software Plans". Visible: an Essential-tier "₹403 → ₹291/month, ₹4833 → ₹3490/year, billed annually" (1 business, 1 user + 1 CA). Other figures (₹665, ₹7982) not mapped to tiers. JSON-LD: FAQPage, SoftwareApplication, AggregateRating.
- Opportunity: Transparent crawlable pricing with FAQ schema.

**Source: https://mybillbook.in/customer-reviews**
- Observation: Video testimonials and a self-claimed "Increased sales turnover by 60%"; no JSON-LD on page. Case studies under /s/case-studies/.
- Opportunity: Named, real beta testimonials with genuine Review markup.

**Source: https://mybillbook.in/blog/bank-reconciliation-statement/**
- Observation: Title "Bank reconciliation statement (BRS) - Meaning & Fundamentals". JSON-LD FAQPage only (no Article, no author). Generic finance explainer.
- Opportunity: Article/author/date schema and product-linked posts.

### 3. Marg ERP (margerp.com, canonical domain margcompusoft.com)

**Source: https://margerp.com/**
- Observation: margerp.com returned 200 with the same page as margcompusoft.com; canonical and all sitemap URLs use margcompusoft.com (domain split). Title "Marg ERP - GST Billing, Inventory & Accounting Software"; meta claims "Trusted by 10 lakh+ businesses". H1 is just "Marg ERP AI+". H2s: What is Marg ERP, Pricing, FAQ, blogs, awards. JSON-LD: Organization, WebSite, SoftwareApplication, Offer, ContactPoint, FAQPage. Claims: "10 Lakh+ Satisfied Users", "850+ Sales & Support Centers", "1.75 Lakh+ Chemists | 80,000+ Distributors".
- Why it matters: Strength in pharma/distribution plus an offline support network.
- Opportunity: Avoid pharma depth early; compete on online self-serve setup.

**Source: https://margcompusoft.com/sitemap.xml (158 URLs)**
- Observation: 116 root, 26 /gallery/ (press releases), 13 /retail/, 1 each /Package/, /distribution/, /manufacturing/. URLs use .html/.aspx and mixed case. Verticals: pharmacy, chemist, clinic, hospital, grocery, supermarket, jewellery, garment, restaurant, salon, optical, mobile, footwear, bakery, hardware, FMCG, mandi, textile, automobiles; ~15 "pos-software-for-X" and ~12 "X-invoicing-software" pages; GST pages (gst-billing-software, eway-bill, einvoicing-software, gst-faq). No XML blog sitemap found; blog structure unverified (articles.html has title only, no H1/H2/schema).
- Opportunity: Clean extensionless lowercase URLs and a page per GST workflow.

**Source: https://margcompusoft.com/pharmacy-software.html, /grocery-store-software.html, /gst-billing-software.html**
- Observation: Pharmacy: title "Pharmacy Software India - Billing, Inventory & GST for Chemists | Marg ERP", H1 "Pharmacy Software for Retail Chemists & Medical Stores in India", ~17 H2s (how to choose, types, which is better), JSON-LD incl. FAQPage, AggregateOffer, BreadcrumbList. Grocery: keyword-stuffed title, H1 "Power up your Grocery/Kirana Shop with Marg Grocery Software", H2s polluted by mega-menu text and a stray "Garment Software" H2; schema lacks FAQPage despite FAQ. GST page: H1 "GST Billing Software for Small Business in India" with an on-page "Marg ERP vs Other GST Billing Software" comparison section.
- Why it matters: Newer pages are better structured than older ones.
- Opportunity: Heading hygiene and consistent schema.

**Source: https://margcompusoft.com/marg-price-list.html**
- Observation: Title "Marg ERP Pricing | GST Billing, Accounting & Inventory Software"; no H1, no JSON-LD. One-time prices visible, GST extra (Nano ₹5550; other tiers ₹10300, ₹13900, ₹26000, names unmapped), ₹3000 per extra user/company, an ARC (annual charge) table.
- Opportunity: Simple monthly pricing with no renewal complexity.

**Comparison/blog:** no standalone comparison page found on Marg's site.

## Five cross-competitor insights for an Indian new entrant

1. **Industry pages are the core, but breadth varies** (Vyapar ~49 retail verticals, myBillBook similar under /s/, Marg a long flat list). Launch with 15-20 well-written vertical pages (kirana, pharmacy, wholesale, garments, mobile, hardware), not hundreds of thin ones.
2. **Comparison pages are an open gap.** myBillBook has alternative/versus pages for Vyapar, Marg, Tally, Zoho; none found for Vyapar; Marg only an on-page section. Honest, dated "Stromule vs X" pages are low-competition.
3. **FAQ schema is near-universal, so it will not differentiate.** Accuracy of answers (GST rates, e-invoicing, e-way bill) and clean technical SEO will. Leaders have flaws: Vyapar's "__trashed" canonical, Marg's menu-polluted H2s and domain split, myBillBook's duplicate-looking comparison URLs.
4. **Trust claims are huge and self-reported** (1.5 Cr+, 1 Cr+, 10 Lakh+). A new entrant cannot match them; use verifiable proof instead: named beta customers, screenshots, changelog, transparent pricing, Review markup only on genuine reviews.
5. **Transparent pricing and free tools win.** myBillBook shows crawlable monthly prices, Marg shows licence plus renewal, Vyapar's pricing is not readable in source. Publish server-rendered pricing and free no-login tools (GST invoice, kirana bill, GST calculator). Regional-language content is the clearest gap: I verified only Vyapar's multi-language section and a small /hi/ folder on myBillBook.

---

## Competitor SEO research: TallyPrime, BUSY, Zoho Inventory (fetched 2026-11-30)
Method: raw HTML via curl (WebFetch got 403 on tallysolutions.com), sitemaps parsed. Anything not seen = unverified. No traffic/ranking data collected.

### 1. TallyPrime (tallysolutions.com)
- Source: https://tallysolutions.com/ | Obs: Title "Tally Solutions - Best Business Software for SMBs in India"; meta desc claims "Trusted by 2.7M businesses". 3 H1s on page (multiple H1s). H2s: product pitch, "Trusted by millions globally" (2.7M+, #1, 4 Decades), "Built for businesses of all sizes". JSON-LD: Organization, WebSite, SearchAction, BreadcrumbList, ContactPoint. No FAQ schema on home. | Why: brand-led homepage, weak keyword targeting; stats vary across pages (2.7M+/3 vs 4 decades on home; 2.5M+/40 years on buy page). | Opp: keep claims consistent; use one H1.
- Source: https://tallysolutions.com/sitemap.xml | Obs: sitemap index, 16 children (10 India/en by topic + bd, global, mena, ssa, us). Counted <loc>: accounting 521, business_guides 396, commercial 97, erp 61, gst 576, india_en 79, inventory 55, smart_moves 137, tally 126, technology 52 (about 2,100 India-English URLs; lastmod 2026-07-20). | Why: ~75% of URLs are informational content (gst, guides, blogs) feeding product pages. | Opp: topical hub-and-spoke on GST/inventory/billing is the proven model.
- Source: commercial_sitemap.xml (97 URLs) | Obs: programmatic "{category}-software/{modifier}" pattern. Billing: retail, grocery, cafe, garment, jewellery, law, travel, cloud, free, app. GST-software: catering, transport, construction, courier, canteen, ambulance, beauty, printing, security, educational. Inventory: retail, manufactures, barcode, perpetual, small-business, free, cloud, download. | Why: long-tail "billing software for X" captured by templated pages. | Opp: Stromule can template industry pages with genuine differentiation per vertical (Hindi/regional variants too).
- Source: https://tallysolutions.com/accounting-software/retail/ | Obs: Title "Retail Accounting Software – Best Shop Accounting & POS Billing Solution | Tally Solutions"; H1 "Retail Accounting Software"; H2s: why choose, key features, "Free & Affordable Options" with price tiers inline (Rs 750; 2,250 vs 2,138; 9,000 vs 8,100; 22,500 etc.); JSON-LD FAQPage, BreadcrumbList, Organization. Inventory retail page: same, no FAQPage. | Why: price shown on every commercial page; FAQ schema on some. | Opp: same pattern, add FAQ schema consistently.
- Source: https://tallysolutions.com/buy-tally/ | Obs: Title "Buy TallyPrime Silver & Gold – Rental or Lifetime Plans"; H1 "flexible plans starting at ₹750"; Product + Offer JSON-LD; rental and lifetime prices public, discounts shown. (/buy-tally-prime/ and /tally-prime-pricing/ are 404.) | Why: transparent pricing, Product/Offer schema. | Opp: pricing page with Offer schema and INR plainly.
- Source: https://tallysolutions.com/tally/looking-for-tally-alternatives/ | Obs: Title "Looking for Tally Alternatives"; self-promotional "alternatives" page, Article+FAQPage schema, no named competitors visible in headings. Also /inventory/connected-e-invoice-software-vs-other-e-invoicing-tools/ in sitemap. | Why: they defend "Tally alternative" query themselves. | Opp: own "Tally alternative" and "Tally vs Stromule" content; Tally's page is thin on actual comparison (headings only).
- Source: https://tallysolutions.com/gst/working-of-e-invoice-system/ and /inventory/what-is-perpetual-inventory/ | Obs: Titles "How does e-Invoice System Works | Tally Solutions", "What is Perpetual Inventory: How it Works | Tally Solutions"; H1 definition-style; JSON-LD Article, Person, VideoObject (e-invoice), ImageObject; FAQ section on e-invoice page; every article ends with free-trial and Rs 750 CTA. URL pattern /gst/, /inventory/, /tally/, /business-guides/. | Why: informational content funnels to trial. | Opp: author Person schema, in-article CTA.
- Nav/other: india_en sitemap lists /features/* (13 feature pages), /tally-prime-demo/* (about 14 demo pages), /customer-stories/, /learning-hub/, /blogs/, /smart-moves/, /business-tools-templates/, /tally-for-startup/, /eway-bill-software/. Trust (claimed): 2.7M+ businesses, #1, decades, customer testimonials. Home nav menu text not verified.

### 2. BUSY (busy.in)
- Source: https://busy.in/ | Obs: Title "BUSY - Accounting & GST Billing Software for MSMEs in India"; meta desc names accounting, GST, inventory, e-invoices, e-way bills; H1 "#1 Accounting & GST Billing Software for SMBs"; H2s include "Trusted by 6,00,000+ Businesses for 30+ Years", industry section, plans, free tools, webinars, FAQ. JSON-LD: SoftwareApplication, Offer, AggregateRating, Review, Person, FAQPage, WebSite+SearchAction, Organization. FAQ: 5 questions (H3). | Why: richest schema stack of the three; rating stars eligibility. | Opp: replicate SoftwareApplication+AggregateRating only with real reviews.
- Nav (via WebFetch): Features (8 sub-pages under /accounting-software/), Industry Solutions (20+ pages, e.g. Retail Shop, Pharmacy, FMCG), Products (Start, Smart, Power, Power+, Mobile, Cloud, Recom, Mandi), Pricing, GST (dedicated section: basics, e-invoice, e-way bill, HSN, SAC, GST rates), Resources (accounting guide, inventory guide, TDS, glossary, FAQs, calculators, invoice formats, webinars), CA/community pages. Free Trial CTA.
- Source: https://busy.in/sitemap.xml | Obs: index of 31 child sitemaps: hsn x16, faq x7, post x2, ca, india, international, page, sac, video (one each). Per-file URL counts unverified (children not fetched). | Why: HSN/SAC code pages are programmatic long-tail, plus FAQ pages at scale. | Opp: HSN/SAC/GST-rate lookup pages are a proven Indian programmatic play.
- Source: https://busy.in/accounting-software/retail-shop/ | Obs: Title "Retail Shop Billing & Accounting Software | BUSY"; H1 "All-in-One Retail Accounting Software for Shops, Stores & Supermarkets"; H2s incl. "Why Retail Shops Choose BUSY Over Tally & Other Accounting Software", pricing, how billing works, resources, testimonials, FAQ; JSON-LD FAQPage, VideoObject, Review, AggregateRating, BreadcrumbList. Pharmacy URL guess /pharmacy-software/ is 404 (real slug unverified). | Why: embedded comparison-vs-Tally section inside industry page. | Opp: put "vs Tally" sections on every vertical page.
- Source: https://busy.in/pricing/ | Obs: Title "Busy Software Plans and Pricing | Buy Accounting Software"; H1 "BUSY Plans & Pricing"; prices public (Rs 11,000 for a basic non-GST plan, Rs 16,500 for "Standard ... Complete GST"; billing period/licence type unverified); FAQPage, AggregateOffer, BreadcrumbList. Mobile app free first year.
- Source: https://busy.in/accounting-software/ | Obs: Title "Best Accounting Software in India | Billing & Inventory for SMBs"; H1 "Accounting Software for Small and Medium Businesses in India"; 11 H2s, FAQ.
- Source: https://busy.in/inventory-guide/ and /faqs/ | Obs: guide title "Inventory Guide - BUSY", H1 "Complete Inventory Management Guide", Article+ItemList schema; /faqs/ is a category hub ("Explore FAQs By Category"). Trust claimed: 6,00,000+ businesses, 30+ years, ratings (Google 4.5 with 387 reviews, Capterra 4.2, G2 4.4, others), 24/7 live support. Comparison page: none found as a standalone (comparison sits in industry pages).

### 3. Zoho Inventory (zoho.com/in/inventory/)
- Source: https://www.zoho.com/in/inventory/ | Obs: Title "Inventory Management Software| Online Inventory Management – Zoho Inventory" (missing space); meta desc mentions GST compliance, free sign-up; H1 "Inventory management software designed for Indian businesses"; H2s incl. GST compliance, "Simple pricing. No surprises.", Indian customer testimonials. JSON-LD: Organization only. No FAQ on home. | Why: weakest schema, strong domain/brand and help depth. | Opp: schema gap on SaaS pages is an easy win.
- Source: sitemap.xml | Obs: 834 URLs (full file read): kb 441, help 234, case-study 14, plus marketing, free calculators/templates, integrations (e.g. xpressbees, yesbank), industry (inventory-software-for-retail, -for-manufacturers, ecommerce-inventory-management-software, best-inventory-management-software), tradegecko-alternative, pricing-comparison. All lastmod identical (2026-11-24): auto-generated. | Why: documentation (kb/help ~81%) is the SEO engine, plus free calculator tools. | Opp: build free calculators (reorder point, EOQ, GST) as link magnets.
- Source: https://www.zoho.com/in/inventory/features/ | Title "Complete inventory management features | Zoho Inventory"; H1 "A complete range of inventory management features"; no JSON-LD.
- Source: https://www.zoho.com/in/inventory/inventory-software-for-retail/ | Title "Retail inventory management software | Zoho Inventory"; H1 "Engineered to handle all your retail inventory needs"; 6 H2s; no JSON-LD. Only 4 industry pages (retail, ecommerce, manufacturing, dropshipping) vs Tally's dozens.
- Source: https://www.zoho.com/in/inventory/pricing/ | Title "Inventory Plans and Pricing | Zoho Inventory"; H1 "Flexible and affordable."; prices public in INR: Standard Rs 999, Premium Rs 2,299, Plus Rs 4,999 per org per month billed annually (limits e.g. 500 orders, 3 users, 2 locations for Standard); FAQ section present, but no schema; separate /pricing-comparison/ feature matrix. Free trial.
- Source: /what-is-inventory-management/ | Title "What is Inventory Management? | Process of Inventory Management – Zoho"; H1 "Inventory Management Explained"; no schema. KB: /kb/general-overview/ H1 "General Overview".
- Comparison: only tradegecko-alternative found; no Tally/BUSY comparison page (guessed URL 404; sitemap grep for "vs" empty). Trust claimed: Capterra 4.5, Software Suggest 4.7, Software Advice 4.5, named customers, "Made in India"; support claim inconsistent (24x5 vs Mon-Fri 9-7 IST).

## Cross-competitor insights
1. Programmatic vertical pages win long-tail: Tally templates /billing-software/{industry}/ and /gst-software/{service}/ (about 97 commercial URLs); BUSY has 20+ industry pages. Zoho has 4. Stromule should launch with 15-25 distinct vertical pages, not thin clones.
2. Informational GST content is the traffic funnel: Tally has about 576 GST and 396 guide URLs; BUSY has HSN (16 sitemaps), SAC, GST rates, FAQ sitemaps. A new entrant should pick narrow lookup tools (HSN finder, GST calculator, invoice formats) rather than compete on breadth.
3. Nobody owns honest comparisons: Tally's "alternatives" page is self-promotional, BUSY embeds Tally comparisons in industry pages, Zoho has no India comparison. "Stromule vs Tally/BUSY/Zoho" pages with fair tables are open space.
4. Schema is uneven: BUSY has full SoftwareApplication/FAQPage/AggregateRating, Tally has FAQPage/Article/Product on select pages, Zoho India has only Organization. Ship complete JSON-LD (SoftwareApplication, Offer, FAQPage, BreadcrumbList, Article+Person) from day one; use ratings only when real.
5. Transparent INR pricing is the norm (Tally from Rs 750, BUSY Rs 11,000+, Zoho Rs 999/mo); hiding price would be a disadvantage. Trust claims (millions of users, decades) cannot be matched at launch, so lead with free trial, migration from Tally/Excel (Tally has an Excel-migration page), local support, and regional-language content. Their claims are inconsistent across pages, which is a reminder to keep yours verifiable.
Unverified: Tally nav menu text, blog/help article counts inside child sitemaps for BUSY, BUSY's pharmacy URL slug, any traffic or ranking figures.

---

## Competitor SEO research: GoFrugal, Ginesys, ERPNext (fetched 2026-11-30)
Method: raw HTML via curl (title/meta/H1/H2/JSON-LD), sitemap via WebFetch (counts approximate, manual tally by a summarizer model). Traffic/ranking/volume data: not collected (unverified).

### 1. GoFrugal (gofrugal.com)
Source: https://www.gofrugal.com/ (and /retail/, /restaurant/, /retail/pharmacy-software/chemist-pos.html, /plans-pricing.html, /blog/billing-software-cost/, /sitemap.xml)
- Titles/meta: Home "Gofrugal | ERP Software for Retail, Restaurant, & Distribution Industries"; /retail/ "Retail POS Software | Point of Sale System for Retail Stores"; /restaurant/ "Best Restaurant Management Software for 2026 - Gofrugal"; chemist page "Chemist POS software | Chemist Shop Management Software with Billing, Accounting"; pricing "POS Software Pricing, GOFRUGAL POS Pricing for Retail, Restaurant and Distribution Business"; blog "What is the Cost of Billing Software in India? - Gofrugal". All have meta descriptions and canonicals.
- Structure: H1 per page; home H1 targets "omnichannel ERP"; /retail/ H1 "Point of Sale (POS) Software for Retail Shop" with 11 H2s (why choose, verticals, multi-outlet, FAQ-style, overview). Pricing page has no H1 (21 H2 plan names). Blog H2s are question/comparison framed.
- URL/IA: sitemap is single urlset, ~489 URLs: /retail/ ~91, /restaurant/ ~67, /distribution/ ~28, /newsletters/ ~37, /support/ ~31, /customers/ ~20, /gst/ ~16, root pages ~120. Industry pages nest as /retail/{vertical}/{page}.html (e.g. apparel-pos, pharmacy-software/chemist-pos.html, restaurant pizza-pos-system, distribution cement-erp-software). Blog lives at /blog/ but is NOT in the sitemap (verified: no /blog paths). Blog slugs seen: billing-software-cost, billing-vs-invoice, cloud-vs-offline-billing-software, how-to-choose-billing-software-for-retail, accounting-vs-billig-software, how-to-conduct-stock-audit. Mixed .html and trailing-slash URLs.
- Schema: home SoftwareApplication+aggregateRating; /retail/ VideoObject, SoftwareApplication, FAQPage (5 Q); /restaurant/ FAQPage (7 Q); chemist page, pricing, blog: none found. No Organization/BreadcrumbList detected.
- FAQ: home has visible FAQ (10 Q per fetch) but no FAQ JSON-LD; pricing page mentions FAQ heavily.
- Trust (self-claimed): 30,000+ customers/stores, 2,15,000+ users, 75 countries (meta says 70+), 4.5/5 rating, 250+ partners (meta says 1000+, inconsistent), ONDC, 30-day trial, named testimonials/case studies (/customers/).
- Pricing: /plans-pricing.html lists tiers (Starter, Standard, Professional, Basic, Elite, Enterprise, Cash register); rupee prices not detected in HTML (only one ₹ occurrence) so likely quote/loaded dynamically: unverified. Blog on billing software cost exists.
- Comparison/alternatives: none found on own site (/compare 404); third-party Capterra/GetApp alternatives pages exist.
Why it matters: Deepest vertical long-tail in India (pharmacy, apparel, pizza, cement, bakery) via a folder hierarchy; blog is outside sitemap so discoverability may rely on internal links.
Opportunity: Build vertical landing pages for small shops (kirana, pharmacy, garments, salon, hardware) with transparent price and FAQ+FAQPage schema; publish "GoFrugal vs X"/alternatives pages they lack; include blog in sitemap.

### 2. Ginesys (ginesys.in -> canonical www.ginesys.in)
Source: https://www.ginesys.in/ (/pricing, /products/retail-erp, /solutions/supermarket-billing-software, /solutions/d2c-brands, blog article /blog/retail-inventory-management-software-and-its-benefits)
- Titles/meta: Home "Best Omnichannel and Multichannel Retail Software Solution"; pricing "Ginesys Pricing for Retail ERP, POS, OMS & GST Software"; ERP "Retail ERP Software for Omnichannel Retail | Ginesys"; supermarket "Supermarket Billing Software in India | Grocery Store POS"; D2C "Ginesys One suite for D2C Brands - ERP, OMS, WMS & POS"; blog "Top 3 Benefits of having an inventory management system | Ginesys". Meta present on all.
- Headings: single H1 each; H2s include stray "Main navigation" and "home-revamp" (hygiene issue). Solution pages use benefit-style H2s; ERP page copy is positioning-led ("generic ERP vs retail ERP").
- Nav: Solutions (By Need: omnichannel, fashion distribution, wholesale; By Vertical: D2C, MBO, lifestyle brands, supermarkets), Products (ERP modules, BI, e-commerce OMS, Web/Mobile/Desktop POS, InsightX, GST software, integrations), Company, Pricing, Demo. Footer includes free tools: Seller Fee Calculator, HSN GST Calculator, Retail MRP Calculator.
- URL/IA: /solutions/{slug}, /products/{slug}, /blog/{slug}, /pricing. Sitemap is a single urlset (truncated read; ~400+ visible URLs) containing ONLY homepage + /blog/* posts (lastmod 2021-2026); product/solution/pricing pages not seen in visible portion (unverified for remainder).
- Schema: home Organization, WebSite, SoftwareApplication, AggregateRating; pricing OfferCatalog/Offer/UnitPriceSpecification + FAQPage (16 Q); ERP page SoftwareApplication, BreadcrumbList, FAQPage (9 Q); supermarket, D2C, blog: none found.
- Trust (self-claimed): 1,200+ brands, 20+ years, ISO 27001 (own blog post), SOC logos, awards (SoftwareSuggest, Techimply 2025, TechJockey 4.5), named customer logos.
- Pricing: public monthly INR on /pricing: ERP user Rs 7000/mo (min 2 users), production Rs 7500 (min 4), finance Rs 7500, extra company Rs 5000; POS user Rs 3500/mo (min 2). Others (Web/mPOS, OMS, EaseMyGST) listed; "Ask for Demo" CTA. Price points are mid/enterprise, not small business.
- Blog: large archive (200+ posts per sitemap), mix of evergreen retail topics, product release notes, events; article H2s thin (utility labels only).
- Comparison pages: none found.
Why it matters: Transparent pricing + FAQ schema at the high end of Indian retail; no content aimed at micro/small shops.
Opportunity: Own "billing software price in India for small business" with prices far below Rs 7000/user; use free calculators (GST/HSN/MRP) as link magnets; avoid their heading-hygiene gaps.

### 3. ERPNext (erpnext.com 301 -> frappe.io/erpnext)
Source: https://erpnext.com/ redirects (301) to https://frappe.io/erpnext; fetched /pricing, /india, /open-source-pos-software, /comparisons/erpnext-vs-netsuite, /manufacturing/open-source-tea-manufacturing-software, /blog/erpnext-features/5-steps-to-automate-indian-gst-in-erpnext
- Titles/meta: Home "Open Source Cloud ERP Software | ERPNext"; India "ERPNext for India | Open Source ERP"; POS "Open Source POS Software | ERPNext"; pricing "Pricing - ERPNext"; NetSuite comparison "Here's why Open Source ERPNext is better than NetSuite"; tea mfg "Open Source ERP Software for Tea Manufacturing" (meta duplicates title); blog "5 Steps to automate Indian GST in ERPNext | Frappe Blog". All with canonicals to frappe.io.
- Headings: H1 on all product pages (pricing page: none; blog page: none detected by regex). Industry page: 18 H2s, one per feature (BOM, subcontracting etc.).
- URL/IA: legacy sitemap on erpnext.com (single urlset, ~530 URLs, lastmod 2020-2025-01) still lists old paths while canonicals moved to frappe.io/erpnext/*: mismatch worth noting. Patterns: /partners/{country}/{name} ~138, /blog ~150, /manufacturing/* ~35, /erp-guide ~25, /comparisons ~12, /retail, /distribution, /hrms, /accounting, /regional/open-source-erp-for-india, /best-free-erp. Comparisons index lists 6: NetSuite, Odoo, QuickBooks, Salesforce, SAP B1, Zoho.
- Schema (strongest of the three): home SoftwareApplication, Offer, AggregateRating, Review, Organization, BreadcrumbList, FAQPage (7 Q); product pages Product+Offer+AggregateRating+BreadcrumbList; blog BlogPosting.
- Trust: 30,000+ companies, 200+ partners, named case studies (Zerodha), open-source credentials, Frappe School.
- Pricing: transparent; hosting from $10/mo (Rs 820/mo), $20 (Rs 1,800), $125 (Rs 5,400) tiers; also "use it for free" self-host angle.
- India: dedicated India page (India hosting, GST), GST blog post, India partner pages. Positions as free alternative; comparison pages use "alternative" framing.
Why it matters: Shows the schema/comparison playbook and the "free" value hook; but ERP-first, heavy for a tiny shop.
Opportunity: Compete on "simple vs complex setup": ERPNext vs Stromule page, GST billing walkthroughs, no-implementation promise.

## Cross-competitor insights
1. Nobody owns small-business billing in plain language; GoFrugal is broad ERP, Ginesys enterprise/fashion retail, ERPNext generic ERP. Target "billing software for [shop type]" pages.
2. Pricing transparency varies: Ginesys and ERPNext publish prices, GoFrugal tiers appear opaque in HTML (unverified). A clear low INR price page is a differentiator.
3. Vertical folder hierarchy (GoFrugal) is the long-tail model, and none of the three pairs it with proper per-page schema; FAQPage/Breadcrumb/SoftwareApplication JSON-LD on every page is an easy edge.
4. No GoFrugal or Ginesys comparison/alternative pages exist; only ERPNext (6 vs-pages, none about Indian rivals). "Stromule vs GoFrugal/Tally/Vyapar/Zoho" and "ERPNext alternative for small shop" are open.
5. Blog sprawl: Ginesys has many posts of mixed quality, GoFrugal's blog is absent from its sitemap, ERPNext's old domain sitemap is stale. Keep one clean sitemap, GST/compliance-led content, and free tools (GST/HSN/MRP calculators) as link assets.

---

## Competitor SEO research: Odoo, Unicommerce, EasyEcom (fetched 2026-11-30, raw HTML via curl; sitemaps counted from live XML)

Method note: titles/meta/H1/H2/JSON-LD types/URL counts come from fetched HTML and sitemaps. No traffic, volume or ranking data collected. Claims like "India's #1" are THEIR claims, not verified.

### 1. Odoo (odoo.com)
- Source: https://www.odoo.com/ , /app/inventory , /pricing , /industries/clothing-store , /page/odoo-vs-gofrugal , /blog/business-hacks-1 , docs India page
- Titles/meta: Home "Open Source ERP and CRM | Odoo" (meta: one platform of integrated apps). Inventory "Inventory management software | Odoo" (meta: inventory/warehouse, try free). Pricing "Odoo Pricing | Discover Odoo Plans". Industry "Clothing Store | Industry | Odoo": no meta description detected. Comparison "Gofrugal vs Odoo, 2024 Comparison Whitepaper": no meta description detected. Blog category page: title "Business Hacks | Odoo", no meta description detected.
- Structure: one H1 per page; inventory page H1 "Modern inventory system", H2s are feature stories (replenishment, receipts, picking, packing). Industry page H1 "The best software fit for your Clothing Store". Homepage H2 shows an India-localised price headline (580 Rs/month for all apps; geo-localised, shown from our fetch).
- URL/nav architecture (sitemap: 3 files, ~126,198 URLs, ~108,768 are /forum): /app/{app} and /app/{app}-features (114 URLs), /industries/{vertical} and -features variants (120 URLs, 60 verticals incl. clothing-store, grocery-store, hardware-store, electronics-store, bakery, hair-salon, pharmacy), /page/odoo-vs-* (36 comparison pages), /blog (1,821 URLs), /customers (241), /partners (173), /accounting-firms/country/india-101, /event (12,773, incl. Odoo Community Days India 2024/2025, Experience India 2026), /slides (1,383 = eLearning docs). Homepage nav links: 74 /app, 48 /industries.
- India: sitemap shows no dedicated India product/marketing pages (unverified that none exist outside sitemap). India depth lives in docs: fiscal localization page covers e-Invoice, E-Way bill, GSTIN check, GST return filing, TDS/TCS (H2s).
- Schema: single JSON-LD type "OnlineStore" on every fetched marketing page (generic, same everywhere); none on docs. No FAQPage on product/industry pages; pricing page has FAQ text (no FAQ schema detected).
- Pricing: highly transparent: One App Free (Rs 0, one app, unlimited users), Standard Rs 580/user/month (yearly, 12-month discount; list Rs 760/725/950 variants shown), Custom Rs 1080/user/month; savings calculator. 
- Trust claims: "28 million happy users" (homepage).
- Blog: category-based (business hacks, odoo-news, customer-reviews, partner-stories); heavy customer stories; blog pages thin on H2 structure at index level (article-level not sampled: unverified).
- Comparisons: "odoo-vs-X" whitepapers including Indian competitor GoFrugal, plus SAP B1, Netsuite, Lightspeed, Clover etc.
- Why it matters: programmatic vertical (60 industries) x feature architecture is the template for "billing software for X shop" long tail. Free tier + Rs price is the pricing bar for SMB India. Weak on schema and meta descriptions (industry/comparison pages lack them).
- Opportunity: build India-first vertical pages (kirana, pharmacy, hardware, garment, electronics) with unique meta, FAQPage schema, GST specifics; Odoo's India GST content lives in docs, not marketing pages, so GST-billing marketing pages are a gap. Publish dated Stromule-vs-X pages with meta descriptions.

### 2. Unicommerce (unicommerce.com)
- Source: https://unicommerce.com/ , /products/inventory-management-system/ , /products/warehouse-management-system/ , /products/quick-commerce/ , /plan/ , /frequently-asked-questions/ , /unicommerce-vs-easyecom-comparison/ , /blog/sell-on-myntra/
- Titles/meta: Home "Unicommerce | Leading E-commerce Enablement SaaS Platform" (meta claims India's #1 e-commerce enablement SaaS; demo CTA). Inventory "Best E-commerce Inventory Management System | Unicommerce" (meta claims 30+ channels, 135M+ SKUs, 7,500+ brands: their claims). WMS "Unicommerce WMS | Simplify Warehouse & Supply Chain Ops". Quick commerce "Quick Commerce Management Software | OMS & WMS for Q-Commerce | Unicommerce" (names Blinkit, Zepto, Instamart). Plans "E-commerce Plans - SMBs & Enterprises". FAQ "Unicommerce FAQs | D2C, Inventory & Marketplace Help". Compare "Unicommerce vs EasyeCom: Which Is Better for Scale?". Blog "A Seller's Guide to Selling on Myntra in 2026".
- Structure: product pages: H1 keyword-rich, 7-10 H2s with FAQ H2 ("Frequently Asked Questions on Inventory Management"). Homepage H2s: "290+ Plug & Play Integrations", "Trusted by E-commerce and Retail Pioneers", analyst-recognition. Comparison page: 13 H2s (At-a-Glance, integrations, reconciliation, pricing, FAQ). Blog H1 uses bracketed keyword list; 20 H2s (eligibility, documents, fees, categories, steps).
- URL/nav (WordPress/Divi; sitemap index: page 42, blog 311, cases 71 URLs): /products/{product}/ (10: inventory, WMS, multichannel OMS, B2B OMS, quick-commerce, omnichannel retail, UniReco reconciliation, video capture, dashboards, mobile app), /integrations/ (+shipping, ERP), /plan/, /blog/{slug}/, case studies, flat money pages (/ecommerce-returns-management/, /shiprocket-integration/, /shopify-ecommerce-integrations/, /endless-aisle-retail-solutions/). Nav: 29 /products, 15 /integrations links on homepage; Tally, GoFrugal, Ginesys listed in nav.
- Industry pages: no vertical landing pages in page sitemap (unverified elsewhere); segmentation is by size/channel (quick commerce, B2B, omnichannel) not industry.
- Comparison pages: three: vs EasyEcom, vs Increff, vs Vinculum. 
- Schema: rich: Organization/WebSite/SearchAction/BreadcrumbList sitewide; FAQPage + SoftwareApplication + VideoObject on product pages; Article+BlogPosting+HowTo+FAQPage on blog post. Plan page has no Offer/FAQ schema.
- Pricing: no prices; three tiers (Standard, Professional, Enterprise) and "speak to sales" based on order volumes. Not transparent.
- Trust: "7,500+ brands", "30+ channels", "290+ integrations", analyst/market-leader badges, review-forum embeds, investor relations/governance pages (all claimed).
- Blog: 311 posts, marketplace "how to sell on X" guides (Myntra, Blinkit seller onboarding, 10-minute delivery), dropshipping products India; each with FAQ + HowTo schema. robots.txt blocks utm/gclid URLs.
- Why it matters: shows the Indian long-tail playbook: marketplace-seller how-tos + registration/fees/documents answered in-page, converted to a software CTA; comparison pages target rival brand names.
- Opportunity: copy the question-led format for GST/billing topics (GST invoice formats, e-invoice thresholds, e-way bill) with HowTo/FAQ schema; pricing transparency is a differentiator vs this tool.

### 3. EasyEcom (easyecom.io)
- Source: https://www.easyecom.io/ , /order-management-system , /solutions/by-industry/apparel-footwear , /pricing , /vinculum-alternative , /resources/blog , /resources/blog/cycle-counting , /sitemap.xml (176 URLs), /robots.txt (allow all)
- Titles/meta: Home "EasyEcom — The operating system for modern commerce" (meta: 1,800+ brands and 3PLs across 12 countries). OMS "EasyOMS — Order & Ecommerce Inventory Management Software" (455+ channels, sync under 60s: claimed). Industry "Apparel & Footwear Inventory Management Software | EasyEcom". Pricing "Pricing | EasyEcom — Operating System for E-commerce". Alternative "Vinculum Alternative: EasyEcom vs Vin eRetail Compared (2026)". Blog index "The Operations Desk — Guides on OMS, WMS & Reconciliation | EasyEcom". Article "Cycle Counting: Methods, Frequency and How to Start".
- Structure: question-style H2s on article ("What is cycle counting?", "How often should you cycle count?", "How do you start..."), numbered sections, FAQ H2, "Keep reading". Industry page H2s: returns-to-stock, RTO dispute video evidence, outcomes, FAQ.
- URL/nav (clean, no .html, hand-built): /order-management-system, /warehouse-management-system, /payment-reconciliation (4 products); /solutions/by-industry/{5: apparel-footwear, beauty-wellness, electronics, food-beverages-fmcg, jewelry-accessories}; /solutions/brands/{d2c,omnichannel,retail-wholesale}; /solutions/3pl/{4}; /solutions/use-case/{4}; /integrations/{~58 incl. shopify-erp, tally-integration, xero-*, woocommerce-*}; /customers/{~25 case studies, e.g. named D2C brands}; /resources/blog (58 articles), /resources/reports (5), /vinculum-alternative, /increff-alternative; /pricing + /pricing/enterprise + /pricing/implementation. Header nav on homepage is slim (demo CTAs, pricing, solutions, products, resources, integrations, customers).
- Schema: FAQPage + Answer + SoftwareApplication + Offer + Organization + SpeakableSpecification on home/pricing/OMS; Service + DefinedTerm on industry page; Article + Person + FAQPage on blog; AggregateOffer on pricing; BreadcrumbList on inner pages.
- FAQ: present on essentially every page fetched (including blog, pricing, alternative pages), with matching schema.
- Pricing: three plans (Starter, Growth, Enterprise) with fit-by-orders selector (e.g. orders/month, warehouses); no rupee/dollar figures verified; demo-led quote. Claims: monthly billing, first channel live ~72 hours, SLA table.
- Trust (claimed): 1,800+ brands/3PLs, 12 countries, 99.97% uptime SLA, ISO 27001, SOC 2 Type II, GDPR, VAPT, $8.1B GMV / 5.1B+ orders, ratings from Shopify/Gartner/G2 (5.0 / 4.8 / 4.6), dedicated /trust page and sub-processors list; "10 weeks go-live guaranteed".
- Comparison: /vinculum-alternative, /increff-alternative (dated "2026", "sourced"), H2s are vs-structure, testimonials, FAQ. Note Unicommerce has an /unicommerce-vs-easyecom page, so EasyEcom is itself a comparison target.
- Why it matters: most technically thorough on-page SEO of the three (answer-first blocks, speakable and FAQ schema, 'by-industry' pages, integration-pair pages like "xero-amazon-integration"). 
- Opportunity: replicate integration-pair and tally-integration pages for Indian accounting tools (Tally, Zoho, Busy) and GST-specific use-case pages; show actual prices where they hide them.

## Cross-competitor insights (Indian SMB new entrant; all three are indirect competitors, mostly e-commerce/ERP, not counter billing)
1. Nobody here owns "GST billing/invoice software" marketing pages: Odoo's GST content sits in documentation, Unicommerce/EasyEcom target marketplace sellers. Own GST invoice, e-invoice, e-way bill, HSN queries with product-tied pages.
2. Vertical x feature page matrix works (Odoo 60 verticals, EasyEcom 5): for Stromule build narrower Indian verticals (kirana, pharmacy, hardware, garments, electronics, wholesale) each with unique meta, FAQ schema and local examples. Odoo's industry pages lack meta descriptions, so a well-optimised page can beat them on snippet quality (my inference, not tested).
3. Question-led, how-to articles with FAQPage/HowTo schema (Unicommerce, EasyEcom) are the dominant content pattern; ship them from launch, answer first, short lead.
4. Comparison and alternative pages are standard (Odoo 36, Unicommerce 3, EasyEcom 2); launch dated, fair, sourced "Stromule vs X / alternative to X" pages for the tools SMBs actually use, including these three only where honest.
5. Pricing transparency is a gap: Unicommerce and EasyEcom are demo-led with no verified figures; Odoo publishes a free tier and Rs per user pricing. A public INR price table with free tier gives a trust and conversion edge; add Offer schema.
Unverified: article-level Odoo blog depth; existence of India pages outside sitemap; actual rankings/traffic; competitor claims themselves.
