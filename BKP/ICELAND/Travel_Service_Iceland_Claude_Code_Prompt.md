# Claude Code build prompt: Travel Service Iceland (revamped website)

You are building a complete, production-ready replacement website for **Travel Service Iceland** (https://www.travelservice.is, currently on Wix), a private tour and airport transfer company in Reykjavík, Iceland. The goal is a fast, trustworthy, phone-first site with a **working booking request flow and instant price quote**, a page for every service, strong search visibility for visitors planning a trip, and a plan for an AI travel assistant later. This first version is a static front end; the booking engine, payments and assistant come later.

## Step 0: pull the existing content first
Before designing anything, crawl the live site and every page listed below with Playwright or wget. Save all text, headings, prices, link targets, the contact block and every image (with original filenames) into `/content_export/`. Use that export plus the verified data below as the single source of truth, and note any difference between the two in `docs/OPEN_QUESTIONS.md`. If the network is blocked, build from the data below and flag it.

## Brand
- Name: **Travel Service Iceland** (some places on the current site use a second name; standardise on this one and list the question in OPEN_QUESTIONS.md). Current hero line: "Private Tours & Airport Transfers in Iceland. Explore Iceland in comfort with a trusted local driver."
- Look: clean, calm, confident, Nordic. Big landscape photography (glacier, black beaches, waterfalls, geothermal), lots of white space, a deep blue or indigo base taken from the current logo and header, one warm accent (sunset orange from the current hero photo). Modern sans-serif type, strong hierarchy, subtle motion. Prices and the booking button must always be easy to find.
- Voice: friendly, knowledgeable local, plain English, honest about what is and is not included.

## Verified business data (from the current site; confirm each price in the crawl)
**Business:** private tours and transfers run by Ruth Nadala Pétursdóttir and Kristófer Alexandersson. Presents itself as a licensed and authorised day tour provider, certified by the Icelandic Tourist Board, **licence number 2026-032**, company ID shown in the footer (take the exact number from the crawl).
**Contact:** info@travelservice.is, phone (+354) 88 33 777, mobile (+354) 848 7016, WhatsApp (pre-filled message that names the service), social links from the crawl. The current site also lists a US number written with a wrong "1-" prefix; do not carry that over, list it in OPEN_QUESTIONS.md.
**Prices as listed today (euro, per vehicle, 1 to 4 passengers / 5 to 7 passengers):**
- Keflavík (KEF) airport transfer: €160 / €210
- Blue Lagoon one way: €160 / €220. Blue Lagoon return with waiting time: €350 / €450
- Golden Circle day tour: €620 / €820
- South Coast round trip: €790 / €1,050. One way to Vík: €570 / €680
- Glacier Lagoon from Vík: €640 / €850. From Reykjavík: €1,150 / €1,450
- Two-day South Coast and Glacier Lagoon packages: custom price on request (not listed)
- Not listed today and to be added as "price on request" until the client confirms: glacier ice caves, Sky Lagoon, optional lunch or entry fees, vehicles larger than seven passengers.
**Services and pages on the current site:** Airport transfer; Blue Lagoon transfer; Golden Circle tour; South Coast tour; Glacier Lagoon (day and 2-day South Coast and Glacier Lagoon journey); VIP and custom itineraries; Women's private tours (all year, guided by an experienced woman guide); Cruise ship service; Sea adventure; Wellness and spa; Swimming pools; Useful websites; Daylight in Iceland; Travel quotes; Solar eclipse 12 August 2026 (**already past, so archive it and redirect**); Terms and conditions; Privacy policy; Forum and Members (both empty or broken today, so drop them unless the client wants them).
**Payments today:** card (Visa and Mastercard) through a secure link sent in advance, or cash or card on the day for transfers. No online booking form exists.
**Social proof:** Google rating 5.0 from 9 reviews (display with a link; do not invent reviews). Build a reviews section that the client can add to in admin.
Crawl the exact tour descriptions, inclusions, durations, seasons, pick-up details, vehicle models and policies, and migrate them in full, tidied for clarity.

## Site map
Home; Airport Transfers (Keflavík); Blue Lagoon Transfer; Day Tours index; Golden Circle; South Coast; Glacier Lagoon; 2-Day South Coast and Glacier Lagoon; VIP and Custom Trips; Women's Private Tours; Cruise Ship Service; Experiences (sea adventure, wellness and spa, swimming pools); Good to Know (daylight by season, useful websites, FAQs, what to bring, travel tips); Reviews; About; Book Online; Contact; Terms; Cancellation and Refunds; Child seats and safety; Privacy; custom 404.

## Core features (front end only for now)
1. **Service and tour pages** with photos, itinerary, duration, what is included, pick-up options, FAQs, reviews, a "from" price and a booking panel. Cross-sell blocks (for example Glacier Lagoon with South Coast, Blue Lagoon with an airport transfer).
2. **Booking wizard** (`booking.js`): choose service or route, date, time, passengers (1 to 4, 5 to 7, larger group by request), pick-up and drop-off, and for airport transfers the flight number. The price appears instantly from the price table in `config.js`, with euro as the base and an Icelandic króna display option using one exchange-rate setting. Show what is included, waiting time, child seats, extra stops and cancellation before the guest sends the request.
3. **Sending the request.** The wizard builds a pre-filled WhatsApp message and an email fallback. In `config.js`, allow an optional card payment link per service (for example a Stripe Payment Link) so the guest can pay a deposit without a backend; if no link is set, say the payment link will be sent by message.
4. **Reviews section** from `data/reviews.json` with the Google rating linked (no invented reviews).
5. **Search and sharing:** a unique title and description per page with the place and service words people search for (for example "Keflavík airport transfer to Reykjavík", "private Golden Circle tour"). JSON-LD (`LocalBusiness` or `TravelAgency`, `TouristTrip`, `Offer`, `FAQPage`, `Review`, `BreadcrumbList`). Descriptive alt text for every photo. Structure ready for German and French pages later (`/de/`, `/fr/`), English first.
6. **Good to Know pages** (daylight by season, what to bring, FAQs, useful websites) written as helpful content, not filler.
7. **Redirects from old URLs:** `/copy-of-email-us` and `/bookatransfer` (airport transfer, currently a 404), `/bluelagoon`, `/goldencircletour`, `/copy-of-golden-circle-tour` (South Coast), `/womensprivatetours`, `/cruiseshipservice`, `/seaadventure`, `/wellnessandspa`, `/swimmingpools`, `/usefulwebsites`, `/daylightsiniceland`, `/travelqoutes`, `/emailus`, `/book-online`, `/solar-eclipse-iceland-2026`, `/terms-and-conditions`, `/privacy-policy`, `/about-1`, `/about-1-1`, `/about-4`, `/about-5`, `/forum`, `/members`.

## Problems on the current site that the new site must not repeat
The Airport transfer menu item opens a 404; Book Online says "Nothing to book right now"; the Forum shows "Widget Didn't Load" and Members is blank; editing notes are visible in the text of the home page; three pages are titled "... | Taxi For You" (an old name); a past event still in the main menu; typos such as "Oktober" and "Se knows all the best places"; a generic page title ("Travelservice.is | Private tours"); every section title marked as a main heading and two empty headings; photos described by file names ("IMG_6426", "DSC03259"); messy addresses ("copy-of-golden-circle-tour" used for the South Coast tour, "travelqoutes"); blank menu labels; only 9 Google reviews and no on-site proof.

## Later phase: AI assistant (design for it now, build it with the backend)
- Add a floating "Chat on WhatsApp" button on every page with a pre-filled message that names the page or service.
- Build a simple chat-widget UI (open and close, message list, input) in `assets/js/assistant.js`, switched off by a flag in `config.js`. When off, the button opens WhatsApp. When on later, it talks to `API_BASE/assistant`.
- Write `docs/ASSISTANT_PLAN.md`: the questions the assistant must answer from the site's own data, the tools it will need (availability, quote, create booking, payment link, policy lookup, hand-over to a human), when it must hand over, and the languages to support. Do not call any AI service from the front end and never put an API key in it.
- Assistant specifics for the plan: answer in the guest's language (English first, then common European languages); quote transfers and tours from the price table by route and passengers; ask for date, time, flight number and pick-up place; create the booking request and send the secure payment link; send pick-up details, daylight and weather notes the day before; answer questions during the trip; ask for a review afterwards and suggest a next trip; hand over to the owners for custom itineraries, large groups, complaints and anything outside the policies.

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
