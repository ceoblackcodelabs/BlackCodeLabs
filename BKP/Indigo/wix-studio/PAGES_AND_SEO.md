# Wix Studio pages, SEO, and audit actions

## Route map

Use the existing routes where Wix permits clean URL slugs. Keep each page focused and avoid stacking every guidebook on the homepage.

| Wix page or dynamic route | Main content |
|---|---|
| `/` | Short hero, apartment search, property highlights, guest quote, corporate-stay link, contact CTA |
| `/apartments` | Filterable cards by area, bedrooms, and guests |
| `/apartments/{slug}` | One dynamic CMS page per apartment: gallery, facts, rates, amenities, policies, map, FAQ, reviews, and Reserveport booking CTA |
| `/book-now` | Official Reserveport booking widget/hosted flow and direct support fallback |
| `/corporate-long-stays` | Company and long-stay enquiry |
| `/guidebooks` | Guidebook index |
| `/guidebooks/{slug}` | Public place recommendations, grouped by category |
| `/guest/{token}` | Keep private guest information out of public CMS and search indexing; do not migrate codes or Wi-Fi passwords into a public collection |
| `/reviews` | Approved testimonials, Google rating link, and moderated review submission |
| `/about`, `/contact`, `/house-rules`, `/terms`, `/privacy` | Business information, forms, policies, and legal content |
| Wix 404 | Branded not-found page with links to apartments and contact |

Build the apartment listing with a repeater and the IDs used by `page-code/apartments.js`. Use Wix dynamic pages for apartment and guidebook detail routes. The `IndigoGuidebookCategories` seed file creates all four category headings for Astoria and City Oasis without inventing businesses; show a clear "local recommendations coming soon" message and a contact link when a category has no places yet.

## SEO migration

- Set one unique title and meta description per page. Apartment titles must include the apartment name, bedroom count, and area.
- Keep canonical URLs on the Indigo domain, use descriptive image alt text, and add image dimensions/appropriate mobile crops in Wix Media Manager.
- Add `LodgingBusiness`, `Apartment`, `BreadcrumbList`, and relevant `FAQPage` structured data using Wix SEO structured-data settings. Do not add review schema for the Google aggregate score unless Wix can verify the underlying source and review policy permits it.
- Redirect old Wix slugs with Wix SEO > URL Redirect Manager:

| Old path | New path |
|---|---|
| `/residences-overview` | `/apartments` |
| `/oak-classic-residency` | `/apartments/oak-classic-residency` |
| `/copy-of-oak-classic-residency` | `/apartments/astoria-residency` |
| `/neptune-residency` | `/apartments/neptune-residency` |
| `/testimanials` | `/reviews` |
| `/about-1` | `/about` |
| `/book-now` | `/book-now` (retain) |

- Connect the published domain to Google Search Console and submit the Wix-generated sitemap. Inspect indexing and canonicalization after the route cutover; do not compare staging traffic with live search reporting.

## Google Search Console and Google Business Profile

The supplied Wix screenshots show a SEO setup score of 92%, 2 issues, and 3 recommendations. The performance screenshot shows 5,136 impressions and 98 clicks, with clicks down 28% (the pasted client update describes an approximately three-month period). These are a baseline, not a result of this migration. Export the same Search Console date range and queries before and after the changes to assess impact.

Before publishing:

1. Ask the owner for Google Business Profile manager access; do not create a duplicate listing.
2. Confirm business name, phone, website, service area/address display, primary category, hours, and booking URL against Ruth's approved details.
3. Update the profile website and booking links only after the new booking path has passed the Reserveport test.
4. Use accurate property photos and descriptive image text; request approval before changing profile ownership or business identity.
5. In Search Console, verify the live domain, inspect the home and four property URLs, submit the sitemap, and record clicks, impressions, CTR, and average position by page/query.

## Mobile and performance acceptance

- Test the booking CTA and complete booking flow on a real phone and a mobile viewport before go-live.
- Check Core Web Vitals and Lighthouse on Home, Apartments, one apartment detail page, and Book Now. Record results; do not promise a 90+ score before testing against the published Wix site.
- Keep the homepage concise, use responsive image variants, avoid autoplay media, and load non-hero imagery lazily.
- Review Wix's SEO checklist issues and recommendations; close the actionable image-alt, metadata, and internal-link items before launch.

