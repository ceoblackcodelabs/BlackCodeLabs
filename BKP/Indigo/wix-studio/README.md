# Indigo Luxury Residences — Wix Studio migration

This folder is the Wix Studio/Velo handoff for Indigo. It contains CMS import files, public-content Velo methods, a sample apartment-list page script, and the migration checklist. It does not publish or alter the live Wix site; that requires access to the Wix Studio account.

## What this migration keeps

- Four apartment pages and the existing short, corporate, and long-stay enquiry paths.
- Editable apartment facts, rates, guidebook locations, FAQs, and approved testimonials in Wix CMS.
- Admin-only editing of business settings and published content.
- Search-friendly page URLs, titles, descriptions, structured data, and redirects from the old Wix URLs.
- Reserveport as the booking system. Its availability, checkout, and payment flow must use a Reserveport-supported widget or API contract.

The guest quote in the source files is a single approved testimonial. The Google score is recorded separately as 5.0 from 7 reviews; it is not represented as seven testimonials.

## Wix Studio setup

1. Duplicate the live Wix site as a staging site. Do not disconnect its domain, Reserveport, or payment configuration while rebuilding.
2. In Wix Studio, enable **Dev Mode / Velo** and create the collections described in `cms-schema.json`. Use the collection IDs exactly as written. Make public collections public-read and owner-controlled for writes. `IndigoReviewSubmissions` must remain write-protected from the public; do not collect guest personal data in a public collection.
3. Import the CSV files in `content/` into their matching collections. Configure `heroImage` as an Image field and add the supplied, optimized source photos to Wix Media Manager. Populate the image fields there; the CSV file names are references, not Wix media IDs.
4. Add the `.web.js` file from `backend/` to the Wix site's Backend code. Add the sample code from `page-code/apartments.js` to the Apartments page and create the element IDs listed in that file.
5. Build the routes and page sections in `PAGES_AND_SEO.md`. Use CMS dynamic pages for apartment detail pages and guidebooks; retain static pages for legal, about, contact, and corporate enquiries.
6. Add the official Reserveport Wix app/widget or vendor-provided embed to the booking page. Follow `RESERVEPORT.md` before enabling any booking or payment UI.
7. Set up redirects in Wix SEO > URL Redirect Manager using `redirects.csv`. Preserve the slash/canonical convention and update Google Search Console after the domain cutover.
8. Test the staging site at mobile widths and with keyboard navigation. Test a real sandbox booking from the Reserveport widget through its confirmation/payment flow before publishing.

## Important limits

- Wix does not import this static HTML project as a finished Studio site. Pages and visual sections need to be rebuilt in the Wix editor; this is the CMS/Velo and migration source for that work.
- The Reserveport screenshot shows the browser's request to `https://pms.reserveport.com/api/propertydetails` failing CORS. This project cannot add response headers to Reserveport. The CORS error must be resolved by Reserveport (approved Wix origins) or by using its supported hosted widget/server integration. Do not add a browser-side CORS workaround.
- Do not publish invented prices, guest limits, or amenities for Astoria or City Oasis. Blank values intentionally mean "ask for a quote".
- The sales correspondence also mentions Travel Service Iceland and Verifone. Those are outside this Indigo migration and must not be mixed into Indigo booking configuration.

## Source files

- `cms-schema.json` — collection fields and access boundaries.
- `content/*.csv` — seed data for CMS imports, including category-only guidebook structures for Astoria and City Oasis until Ruth supplies local recommendations.
- `backend/public-content.web.js` — read-only, whitelisted public CMS methods.
- `page-code/apartments.js` — example repeater binding for the apartment listing page.
- `PAGES_AND_SEO.md` — route, page, SEO, Google Business Profile, and Search Console migration checklist.
- `RESERVEPORT.md` — the vendor questions and safe integration gate.

