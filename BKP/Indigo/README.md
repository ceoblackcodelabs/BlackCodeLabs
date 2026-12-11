# Indigo Luxury Residences — website

A fast, phone-first static website for Indigo Luxury Residences (Nairobi), replacing the old Wix site. Plain HTML, CSS and JavaScript: no framework, no npm, no build step.

## Preview

- **Quickest:** open `index.html` in a browser. Everything works, except that booked dates from `data/blocked-dates.json` can't be read from disk, so all dates are selectable.
- **Full preview** (recommended):

  ```
  cd Indigo
  python3 -m http.server 8000
  ```

  Then open http://localhost:8000.
- **Tests:** open `tests.html` (34 checks of the price and date logic, which should all pass).

## Change prices, discounts and contacts

Edit **`assets/js/config.js`**. It's the single place for:

- nightly rate per apartment in KES and USD (`nightly: { kes: 12000, usd: 88 }`; `null` shows "rates on request")
- weekly (15%, 7+ nights) and monthly (30%, 30+ nights) discounts
- exchange rate (`fxKesPerUsd`), late check-out fee, check-in and check-out times, maximum guests
- WhatsApp number, phone numbers, email
- M-Pesa deposit details (`deposit.mpesa`)
- Google rating and review link

Every price label and calculator on the site reads from this file. After changing prices, update the expected figures in `assets/js/tests.js` and open `tests.html`.

The prices written into each page are a fallback for search engines; the live figures come from `config.js` as soon as the page loads.

## Block booked dates

Edit **`data/blocked-dates.json`**:

```json
"oak-classic-residency": [
  { "from": "2026-12-20", "to": "2026-12-26", "note": "Airbnb" }
]
```

Each range blocks the nights from `from` to `to`, both included. Guests can still check out on the morning after `to`. Copy bookings from Airbnb and Booking.com here until the backend syncs calendars automatically (see `docs/BACKEND_CONTRACT.md`).

## Edit text and pages

All content is written directly in each page's `index.html` so Google can read it. The header, footer and floating buttons are repeated in every page. To change them everywhere:

1. edit `tools/partials/header.html`, `footer.html` or `overlays.html`
2. run `python3 tools/sync_partials.py`

This step is optional, and the site never depends on it.

- **Reviews:** add approved reviews to `data/reviews.json` and to `reviews/index.html`.
- **FAQs:** the answers live in each apartment page; `data/faqs.json` keeps the master list.

## Pages

| Path | Page |
|---|---|
| `/` | Home with quick price search |
| `/apartments/` | All apartments with filters |
| `/apartments/oak-classic-residency/` and 3 more | Apartment pages: gallery, rates, rules, map, calendar, booking panel |
| `/book-now/` | Full booking flow |
| `/corporate-long-stays/` | Corporate and long-stay enquiry |
| `/guidebooks/` and `/guidebooks/<apartment>/` | Public neighbourhood guides with shareable links |
| `/guest/<token>/` | Private guest guides (not indexed) |
| `/reviews/` | Wall of Love and review form |
| `/about/`, `/contact/`, `/house-rules/`, `/terms/`, `/privacy/` | Information pages |
| `404.html` | Not-found page |

## How booking requests work

1. The guest picks an apartment, dates and guests and sees the exact price in KES or USD.
2. **Send booking request** opens WhatsApp with the request and price filled in, with email as a fallback.
3. The confirmation screen explains the deposit and says the booking is confirmed once the deposit is received.

Every form goes through one function, `submitForm()` in `assets/js/api.js`. Setting `FORM_ENDPOINT` (for example a Formspree form) also emails each request. Setting `API_BASE` connects the future Django backend.

## Deploy

Upload the `Indigo` folder contents (not `content_export/`, `tools/`, or `wix-studio/`) to any static host:

- **GitHub Pages:** works as is.
- **Netlify:** `_redirects` handles the old Wix URLs.
- **cPanel / Apache:** `.htaccess` handles redirects, the custom 404 and security headers.
- **Any other host:** each old URL also has a small page that forwards to the new one (`/oak-classic-residency/`, `/neptune-residency/`, `/copy-of-oak-classic-residency/`, `/residences-overview/`, `/testimanials/`, `/about-1/`). The full list is in `redirects.json`.

At launch, switch the preview address to the real domain:

```
python3 tools/set_base_url.py https://www.indigoluxuryresidence.com
```

## Folder layout

```
assets/css/   tokens.css (colours, type, spacing) · base.css · components.css · pages.css
assets/js/    config.js · calculator.js · api.js · forms.js · assistant.js · main.js · tests.js
assets/img/   photos as WebP (800 and 1600 px) with a 1200 px JPEG fallback, plus the logo
assets/og/    1200×630 share images for every page
data/         blocked-dates.json · reviews.json · faqs.json
docs/         OPEN_QUESTIONS.md · BACKEND_CONTRACT.md · ASSISTANT_PLAN.md
tools/        sync_partials.py · set_base_url.py · partials/
content_export/  text, links and image list crawled from the old site (original photos kept locally, not in git)
wix-studio/      Wix Studio/Velo handoff, CMS seed data, and migration checklist (not part of the static deploy)
```

## Notes

- The scripts are small, plain files (not ES modules) because browsers block modules on pages opened straight from disk. They share one `window.INDIGO` namespace in the same order on every page: config → calculator → api → forms → assistant → main.
- A Content-Security-Policy meta tag on every page only allows scripts from this site. External links use `rel="noopener noreferrer"`, every form has a honeypot field, and personal data never goes into the site's own URLs.
- Open items for Ruth (prices that don't add up, Astoria and City Oasis details, M-Pesa details, cancellation policy) are listed in `docs/OPEN_QUESTIONS.md`.

## Wix Studio migration

The Wix Studio/Velo handoff, CMS seed data, SEO/redirect checklist, and Reserveport integration gate are in [`wix-studio/README.md`](./wix-studio/README.md). The static preview remains unchanged; publishing the Wix rebuild requires access to the Wix Studio account and Reserveport's supported integration details.
