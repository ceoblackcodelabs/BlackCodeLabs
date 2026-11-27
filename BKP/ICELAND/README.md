# Travel Service Iceland — website

A fast, static website for Travel Service Iceland (private tours and airport transfers, Reykjavík). Plain HTML, CSS and JavaScript: no framework, no build step, no database. Open `index.html` in a browser or upload the folder to any web host.

## What's inside

| Path | What it is |
|---|---|
| `index.html` and page folders | 29 pages: home, airport & Blue Lagoon transfers, day tours (Golden Circle, South Coast, Glacier Lagoon, 2-day), VIP, women's tours, cruise service, experiences, good to know (daylight, packing, FAQs, links), reviews, about, book online, contact, terms, cancellation, child seats, privacy |
| `assets/js/config.js` | **Prices, contacts, payment links, switches. Edit prices here only.** |
| `assets/js/calculator.js` | Price and date logic (pure functions) |
| `assets/js/booking.js` | Quick price panels on tour pages + the 4-step booking wizard |
| `assets/js/api.js` | `submitForm()`: builds the WhatsApp message and email fallback; optional POST to a form service or backend |
| `assets/css/` | `tokens.css` (colours, fonts), shared components, `iceland.css` (page styles) |
| `assets/img/` | Optimised photos (WebP 800/1600 + JPEG 1200), logo, favicon |
| `assets/og/` | Share images (1200×630) for every page |
| `data/faqs.json`, `data/reviews.json` | FAQ answers and reviews (reviews empty until you send real ones) |
| `tests.html` | Open in a browser: 38 checks of prices, passenger bands, ISK, dates, flights, cancellation |
| `docs/` | `OPEN_QUESTIONS.md` (please read), `BACKEND_CONTRACT.md`, `ASSISTANT_PLAN.md` |
| `redirects.json`, `_redirects`, `.htaccess`, old-URL folders | Old Wix links → new pages (301) |
| `sitemap.xml`, `robots.txt`, `404.html` | SEO basics |
| `tools/` | Optional maintainer scripts (Python 3) |

## Everyday changes

- **Change a price:** edit the `services` block in `assets/js/config.js`. Every price on every page, the tables, the quick panels and the wizard update automatically. (Prices are also written into the HTML for Google; run `python3 tools/build_pages.py` after changing them, or edit the numbers by hand.) Update the expected numbers in `assets/js/tests.js` and open `tests.html`.
- **Change the ISK rate:** `iskPerEur` in `config.js`.
- **Add a payment link:** paste it into `paymentLinks` in `config.js`.
- **Add reviews:** edit `data/reviews.json`, then run `python3 tools/build_pages.py`.
- **Change the menu or footer:** edit `tools/partials/*.html`, then `python3 tools/sync_partials.py`.

## How booking works today

1. The guest picks a trip, date, time, passengers (and flight for airport pick-ups) and sees the price instantly in EUR or ISK.
2. Pressing **Send booking request** opens WhatsApp to +354 88 33 777 with the full request typed out; an email link is the fallback.
3. Ruth confirms availability and sends a secure card payment link.

No card details or personal data are stored by the website. Forms have honeypot spam protection.

## Going live

1. `python3 tools/set_base_url.py https://www.travelservice.is` (updates canonical links, share tags, sitemap).
2. Upload everything except `tools/`, `docs/`, `content_export/` and `dist/` (they are harmless if uploaded).
3. On Netlify `_redirects` is used; on Apache `.htaccess`; elsewhere the old-URL folders redirect by themselves.
4. Submit `sitemap.xml` in Google Search Console and update the website link on your Google Business Profile.

## Maintainer scripts (optional, Python 3)

- `tools/build_pages.py` regenerates all pages, redirects, sitemap and share images from the content (needs Pillow for images).
- `tools/images.py` re-optimises photos from `content_export/images/` (kept locally, not in git).
- `tools/sync_partials.py` re-injects header/footer/overlays.
- `tools/set_base_url.py` switches the public domain.

## Privacy & security

- Content Security Policy on every page; scripts only from the site itself.
- No tracking or advertising cookies. The EUR/ISK choice is kept in the browser.
- No API keys in the front end. The AI assistant is off and, when switched on, talks only to your own backend.
