# Measurement: is search traffic producing sign-ups?

## What is measured today (no extra setup, no cookies)
Every call to action to the early-access form carries its source in the link (`/early-access/?src=<page>`):
`home-hero`, `home-band`, `header`, and one per landing page (`retail-shops-hero`, ...). When someone submits the
form, the submission to Forminit includes `src`, any `utm_*` tags, the referring hostname and the consent time.
So in the Forminit dashboard you can count **early-access sign-ups by the page that produced them** and, for
campaigns, by UTM tag. Contact Us messages are the enquiry count. Use `?utm_source=...` on any link you share.

## What still needs an account (not set up: needs your login)
1. **Google Search Console** and **Bing Webmaster Tools**: verify stromule.com and submit `https://stromule.com/sitemap.xml`.
   This shows which queries and pages get impressions and clicks. Compare clicks per landing page with sign-ups per `src`.
2. **Aggregate analytics (optional)**: `site.js` has `PLAUSIBLE_DOMAIN`. Set it to `stromule.com` after creating a Plausible
   site, and update the privacy policy first. It then records page views plus the events `CTA Click`, `Early Access View`
   and `Early Access Signup` (mark them as goals). Without it, page views are not counted.
3. **Product registrations**: once the product exists, pass the same `src` through its sign-up so registrations can be tied back
   to the landing page.

## Reading the numbers
Early-access sign-ups divided by landing-page clicks (Search Console) per page is the conversion rate that matters.
Review monthly. A page with clicks and no sign-ups needs a clearer promise or call to action, not more traffic.
