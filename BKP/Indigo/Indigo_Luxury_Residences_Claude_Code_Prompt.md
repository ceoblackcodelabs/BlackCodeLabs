# Claude Code build prompt: Indigo Luxury Residences (revamped website)

You are building a complete, production-ready replacement website for **Indigo Luxury Residences**, a serviced apartment business in Nairobi, Kenya (current site: https://www.indigoluxuryresidence.com, built on Wix). The goal is a luxury, fast, phone-first site that turns visitors into **direct booking requests** with an instant price quote instead of sending them to Airbnb and Booking.com. This first version is a static front end; the booking engine, payments and AI assistant come later.

## Step 0: pull the existing content first
Before designing anything, crawl the live site and every page listed below with Playwright or wget. Save all text, headings, prices, link targets, the contact block and every image (with original filenames) into `/content_export/`. Use that export plus the verified data below as the single source of truth, and note any difference between the two in `docs/OPEN_QUESTIONS.md`. If the network is blocked, build from the data below and flag it.

## Brand
- Name: Indigo Luxury Residences. Tagline: "Elegance • Comfort • Distinction". Logo: a house outline with a key, wordmark "INDIGO LUXURY RESIDENCES" (extract the original from the crawl; use it once in the header, not four times).
- Current look: deep indigo and purple with white and warm photography. Keep the purple identity (take the exact colours from the existing CSS) but make it feel more premium: generous white space, a refined serif for headings with a clean sans for text, restrained gold accent for key details, large photography, subtle motion.
- Voice: warm, calm, confident, hospitable. Short sentences. Written for travellers, business guests and families.

## Verified business data
**Founder and host:** Ruth Nadala Pétursdóttir Alexandersson. Guest support: "Ruth and the Indigo team".
**Contact:** +254 718 998 888, +254 738 998 888, info@indigoluxuryresidence.com. WhatsApp button on every page (pre-filled message that names the apartment). Instagram and Facebook links (take from the crawl). Existing Booking.com and Airbnb listing links per apartment (take from the crawl, keep as secondary buttons).
**Social proof:** Google rating 5.0 from 7 reviews (display with a link, do not invent more). Guest quote on the current site: "Indigo Luxury Residences is the true definition of elegance. Impeccable service, breathtaking views, and a seamless blend of comfort and sophistication." Build a reviews wall with a way for guests to leave a review (the current site embeds a review widget; replace it with an on-site review form moderated in admin, and keep a link to the Google review page).

**Services (keep the meaning, tighten the words):** Short stays; Long stays (weekly and monthly discounts); Corporate stays (fast Wi-Fi, work-friendly spaces, privacy, flexible check-in); Family and group stays (equipped kitchens, smart TVs, safety); Flexible check-in and check-out (subject to availability); Dedicated guest support.

**Apartments**
1. **Oak Classic Residency**, Kilimani (Yaya Centre area), 18th floor, 3 bedrooms, 120 sq m, up to 6 guests. Described as an executive penthouse with panoramic city views, expansive living spaces, modern open plan and high-end design.
   - Rates on current site: US$88 or KES 12,000 per night. Weekly (7+ nights, 15% off): US$522 or KES 61,200. Monthly (30% off): US$1,848 or KES 252,000.
   - Check-in from 14:00, check-out 10:00, 1-hour grace period then US$20 per hour late check-out fee. Quiet hours 22:00 to 07:00.
   - House rules on current site (crawl the exact wording): no loud music or parties, no events, no smoking indoors (balcony only), handle furniture and appliances with care, plus the cleaning policy and on-site support sections.
2. **Neptune Residency**, Lavington, Mararo Road next to Valley Arcade, 16th floor, 2 bedrooms, 95 sq m. Modern suite with stylish décor and city views.
   - Rates on current site: US$75 or KES 10,000 per night. Weekly 15% off: US$455 or KES 59,500. Monthly 30% off: US$1,448 (crawl the KES figure).
3. **Astoria Residency**, Lavington near Junction Mall, 12th floor, 2 bedrooms, 120 sq m. Serene urban retreat with spacious living. **No correct page exists today** (the live "Astoria" menu item shows a copy of the Neptune page). Rates, photos and house details are unknown.
4. **City Oasis Residency**, Lavington, 1 bedroom, 55 sq m. Sleek executive apartment. **No page exists today** (its menu item points to the home page). Rates, photos and details are unknown.

**Rate rules to implement as configurable settings (not hard-coded):** nightly rate per apartment in KES and USD, weekly discount 15% for 7+ nights, monthly discount 30% for 30+ nights, one exchange rate setting for USD display, late check-out fee, max guests. **Known inconsistency to flag:** the current Oak Classic weekly KES figure (61,200) does not equal 15% off seven nights at 12,000 (71,400), and the Neptune monthly figure does not match 30% off 30 nights at 75 dollars. Compute from the rules, show the calculated figure, and list both in OPEN_QUESTIONS.md for Ruth to confirm.

**Area guidebooks (migrate fully, one guidebook page per apartment, with a shareable guest link)**
- *Oak Classic, Kilimani:* Malls: Yaya Centre (5 min; shops, restaurants, banks, Carrefour), Adlife Plaza (3 min; Artcaffé Market, salons, restaurants, pharmacy), Prestige Plaza (7 min; Carrefour, cinema, fashion, electronics). Supermarkets: Quickmart Kilimani (3 min; 24 hours, groceries, bakery, household), Chandarana Ngong Road (5 min; groceries and wines), Carrefour Prestige Plaza (7 min). Hospitals and clinics: The Nairobi Hospital (8 min), Coptic Hospital (5 min), Aga Khan University Clinic Kilimani (6 min). Restaurants: Java House Adlife Plaza, Artcaffé Adlife Plaza, Nyama Mama Delta (10 min; modern Kenyan fusion), Fogo Gaucho (10 min; Brazilian steakhouse).
- *Neptune, Lavington:* Malls: Valley Arcade Mall (1 min walk; Carrefour Express, restaurants, salons, pharmacy), Lavington Mall (3 min; Naivas, retail, cafés), Junction Mall (10 min; Carrefour, restaurants, fashion, entertainment). Supermarkets: Carrefour Express Valley Arcade (1 min), Naivas Lavington Mall (3 min), Chandarana Foodplus Lavington Curve (5 min; groceries and wines). Hospitals and clinics: Aga Khan University Clinic Lavington (2 min), Nairobi Women's Hospital Hurlingham (10 min; 24/7 emergency), The Nairobi Hospital (12 min). Restaurants: Artcaffé Valley Arcade, Eden Bistro Lavington, KFC Lavington Mall, Java House Lavington Curve.
- Create guidebooks for Astoria and City Oasis as well (neighbourhood data to be completed by the client, so seed the structure and list as open items).

## Site map
Home; Apartments (list with filters by area, bedrooms, guests); one detail page per apartment (gallery, key facts, rates, house rules, check-in details, map, availability calendar, reviews, FAQs, booking panel); Corporate and Long Stays; Guidebooks (index plus one per apartment, public and a private guest link); Reviews (Wall of Love); About (Ruth and the team); Book Now (full booking flow); Contact (form, phones, WhatsApp, email, map); House Rules and Cancellation; Terms; Privacy; custom 404.

## Core features (front end only for now)
1. **Apartment pages** with gallery and lightbox, key facts, rates, house rules, check-in details, map link, reviews, FAQs and a booking panel.
2. **Live price calculator** (`calculator.js`) driven by `config.js`: nightly rate per apartment in KES and USD, weekly discount 15% for 7 nights or more, monthly discount 30% for 30 nights or more, one exchange-rate setting for the USD display, late check-out fee, maximum guests. Guest picks apartment, dates and guests and sees the exact total, with a KES and USD toggle.
3. **Availability, front-end version.** A date picker that blocks dates listed in `data/blocked-dates.json` (edited by hand for now). Document in the backend contract how this will later be fed by Airbnb and Booking.com calendar feeds so double bookings cannot happen.
4. **Booking request flow.** The panel collects name, phone, email, dates, guests and notes, shows the quote, and sends a pre-filled WhatsApp message and an email fallback. After sending, show the deposit instructions (M-Pesa details come from `config.js`; mark them as an open item) and say the booking is confirmed once the deposit is received.
5. **Corporate and long-stay request form** (company, dates, invoice details) sent the same way.
6. **Guidebook pages**, one per apartment, with a clean shareable address a guest can open on a phone.
7. **Reviews wall** from `data/reviews.json` with the Google rating linked, and a "Leave a review" button linking to the Google review page.
8. **JSON-LD** (`Apartment`/`LodgingBusiness`, `Review`, `FAQPage`, `BreadcrumbList`), a unique title and description per apartment naming the area and bedrooms, and Open Graph images.
9. **Redirects from old URLs:** `/residences-overview`, `/oak-classic-residency`, `/copy-of-oak-classic-residency` (old Astoria copy), `/neptune-residency`, `/testimanials`, `/about-1`, `/book-now`, and the home page.

## Problems on the current site that the new site must not repeat
Logo repeated four times in the header; headline text over a busy photo; photo file names used as image descriptions (for example "IMG_0899"); a "Heading 1" placeholder; typos ("ndulge"); every section title marked as a main heading (home 5, Oak 9, Neptune 13); a Residences Overview page that still has the website template's instructions; Astoria page that is a copy of Neptune; no City Oasis page; no map; no enquiry or booking form; no cancellation or payment terms; contact details listing a wrong web address with an extra "s" (indigoluxuryresidences.com); a home page of roughly 24,000 pixels with the guidebooks stacked at the bottom.

## Later phase: AI assistant (design for it now, build it with the backend)
- Add a floating "Chat on WhatsApp" button on every page with a pre-filled message that names the page or service.
- Build a simple chat-widget UI (open and close, message list, input) in `assets/js/assistant.js`, switched off by a flag in `config.js`. When off, the button opens WhatsApp. When on later, it talks to `API_BASE/assistant`.
- Write `docs/ASSISTANT_PLAN.md`: the questions the assistant must answer from the site's own data, the tools it will need (availability, quote, create booking, payment link, policy lookup, hand-over to a human), when it must hand over, and the languages to support. Do not call any AI service from the front end and never put an API key in it.
- Assistant specifics for the plan: welcome guests in English and Swahili; answer from the apartment data (rates, rules, check-in, area guide); quote stays and create booking requests; send the payment link; send arrival details and the guidebook link before arrival; answer questions during the stay; ask for a review after check-out; hand over to Ruth and the team for complaints, special requests, groups, and anything outside the rules.

## Stack and delivery rules (static front end only, for now)
- Plain HTML5, CSS3 and vanilla JavaScript. **No framework, no React, no bundler, no npm, no build step.** The site must work by opening `index.html` or running `python3 -m http.server`, and deploy by uploading the folder to GitHub Pages, Netlify, cPanel or any static host.
- Folder layout: one `index.html` per page inside clean-URL folders (for example `/apartments/oak-classic-residency/index.html`), `/assets/css/` (`tokens.css` for colours, type and spacing variables, then `base.css`, `components.css`, `pages.css`), `/assets/js/` (small ES modules: `main.js`, `config.js`, `calculator.js`, `forms.js`, `api.js`), `/assets/img/` (optimised WebP with JPEG fallback, sized for phones), `/data/` (JSON for rates, reviews, FAQs, blocked dates) and `/docs/`.
- All real content goes directly in the HTML so Google can read it. JSON and `config.js` hold only what the scripts need (prices, rules, contacts, WhatsApp number). Change a price in one place and every calculator updates.
- Shared header and footer are repeated in each page (no includes). Provide an optional `tools/sync_partials.py` (Python standard library only) that re-injects the header and footer into every page, so edits stay consistent. The site must work without ever running it.
- Design system in CSS variables, Google Fonts with `preconnect` and `display=swap`, fluid type, a spacing scale, reusable components (buttons, cards, grids, forms, accordions, modals, gallery lightbox), smooth but light animation (CSS and `IntersectionObserver`), and `prefers-reduced-motion` respected.
- Mobile first. Fast: compressed images, `loading="lazy"` below the fold, explicit width and height on images, preloaded hero image, no layout shift. Accessible: semantic HTML, one H1 per page, correct heading order, descriptive alt text for each image (never file names), visible focus states, keyboard-friendly menus and modals, AA contrast.
- SEO built in: unique title and meta description per page, canonical URLs, Open Graph and Twitter tags, JSON-LD in each page, `sitemap.xml`, `robots.txt`, a proper `404.html`, and redirects from every old URL listed below. Provide `redirects.json` (old path, new path), a `_redirects` file for Netlify, an `.htaccess` for Apache, and a small stub page at each old path with a canonical link and a meta refresh for hosts that cannot redirect.
- Security and privacy: no secrets in the front end, a Content-Security-Policy meta tag, `rel="noopener noreferrer"` on external links, a honeypot field on every form, no personal data in URLs, and a short privacy notice near every form.
- **Backend-ready.** All forms go through one function `submitForm()` in `assets/js/api.js` with an `API_BASE` setting. For now, a booking or enquiry request opens a pre-filled WhatsApp message (`wa.me` link) and offers an email fallback, and can optionally post to a form service whose URL is set in `config.js`. Write `docs/BACKEND_CONTRACT.md` listing the endpoints a later Django and DRF backend will provide (availability, quote, create booking, payment webhooks, assistant webhook), with request and response examples, so the front end can be connected without a rewrite.
- A `tests.html` page runs the price and date logic in the browser with simple assertions and shows pass or fail, so the calculators can be checked without any tooling.
- Do not invent facts, prices, reviews or photos. Where data is missing or contradictory, use a clearly named placeholder, keep going, and list every open item in `docs/OPEN_QUESTIONS.md` for the client to confirm.
- Client-facing text must read like a person wrote it for the business. No filler, no AI-style disclaimers, no draft markers on live pages.
- Deliver a complete zip that excludes `.git`, plus a `README.md` explaining how to preview, edit prices and content, and deploy.

## Acceptance checklist (verify each before you finish)
- Every page loads with no console errors, no broken links and no placeholder text, when opened from a plain static server.
- No framework, no `package.json`, no build step anywhere in the project.
- Lighthouse on the home page and one detail page: Performance, Accessibility, Best Practices and SEO all 90 or above on mobile.
- A booking or enquiry request can be completed from a phone, from first tap to the WhatsApp message, in under two minutes, with the correct price shown.
- `tests.html` passes. All old URLs are covered by `redirects.json`, `_redirects`, `.htaccess` and the stub pages.
- `docs/OPEN_QUESTIONS.md`, `docs/BACKEND_CONTRACT.md`, `docs/ASSISTANT_PLAN.md`, `README.md` and a zip are produced.
