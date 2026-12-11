# Open questions for Ruth

These items need a confirmed answer before launch. The website already works without them: where something is unknown it shows "rates on request", hides the section, or uses the safe wording noted below. Each item says where to change it once confirmed.

## Prices (change in `assets/js/config.js`)

The site now **calculates** weekly and monthly prices from the nightly rate and the discount rules (15% off for 7 or more nights, 30% off for 30 or more nights). Several figures on the old website don't match those rules:

| Apartment | Old website figure | Calculated by the rules | Shown on new site |
|---|---|---|---|
| Oak Classic, weekly (KES) | KES 61,200 | 12,000 × 7 × 0.85 = **KES 71,400** | KES 71,400 |
| Oak Classic, weekly (USD) | US$522 | 88 × 7 × 0.85 = **US$523.60** | US$524 |
| Oak Classic, monthly | US$1,848 / KES 252,000 | matches | same |
| Neptune, weekly (KES) | KES 59,500 | matches | same |
| Neptune, weekly (USD) | US$455 | 75 × 7 × 0.85 = **US$446.25** | US$446 |
| Neptune, monthly (USD) | US$1,448 | 75 × 30 × 0.70 = **US$1,575** | US$1,575 |
| Neptune, monthly (KES) | KES 180,000 | 10,000 × 30 × 0.70 = **KES 210,000** | KES 210,000 |

1. Are the rules right (15% and 30%), or should some apartments have fixed weekly/monthly prices instead?
2. **Exchange rate.** `fxKesPerUsd` is set to **136**. It's only used to convert the US$20/hour late check-out fee to KES and for apartments without a USD rate. Is 136 right?
3. **Astoria Residency.** Nightly rate (KES and USD), maximum guests, check-in/out times and house rules. The site shows "rates on request" until these are set.
4. **City Oasis Residency.** Nightly rate, maximum guests, floor, street address, check-in rules, and Airbnb or Booking.com links if it has them.
5. **Neptune maximum guests.** The old Neptune page said "Max Guests: 6", but that page was a copy of the Oak page. Is 6 right for a two-bedroom?

## Payments and policies

6. **M-Pesa deposit details.** Paybill or Till number, account name, and deposit percentage. Set `deposit.mpesa` and `deposit.percent` in `config.js`. Until then the confirmation screen says "we'll reply with the M-Pesa details for your deposit".
7. **Cancellation and refund policy.** The old site had none. The new site says cancellation terms are confirmed in writing with each booking (`house-rules/` and `terms/`). Please give us the policy (for example: full refund up to X days before arrival, deposit kept after that) and we will publish it.
8. **Balance payment.** When is the rest paid: on arrival, or a set number of days before?

## Apartment details

9. **House rules for Neptune.** The old Neptune page repeats the Oak rules word for word (check-in 14:00, check-out 10:00, US$20/hour late fee, cleaning policy, cameras). The new site shows these for both. Please confirm they also apply to Neptune.
10. **Photo assignment.** The old Neptune page reused several Oak photos, so some were assigned by their descriptions and look. Please check the galleries on both apartment pages.
11. **Astoria photos.** Four Astoria photos were on the old home page (file names "Astoria Residence (15 of 40)" etc.), so 40+ more probably exist. Please send the full set.
12. **City Oasis photos.** None exist online. Its card shows a branded panel saying "Photos on request".
13. **Amenities for Astoria and City Oasis.** Pool, gym, parking, balcony, Wi-Fi speed, TV, workspace.
14. **Parking.** Is secure parking available at each building? It's not mentioned on the old site, so it's left out.

## Contact details

15. **Email address.** The old site shows the address as **info@indigoluxuryresidence.com**, but every email link points to **info@indigoluxuryresidences.com** (extra "s"). The About page also lists "www.indigo-luxury-residences." The new site uses **info@indigoluxuryresidence.com** everywhere. Which mailbox is correct, and do both receive mail?
16. **Management office.** The About page mentions a management office in Kileleshwa. Should its address be published, with visiting hours?

## Location data

17. The **Oak** page on the old site listed different distances from the guidebook (for example Valley Arcade 3 min, Junction Mall 10 min, Nairobi Women's Hospital 5 min, Coptic Hospital 7 min). The new site uses the guidebook figures from the brief. Which list is correct?
18. **Neptune:** the old page says Valley Arcade is "3 minutes walking"; the guidebook says "1 min walk". The new site uses 1 minute.
19. **Guidebooks for Astoria and City Oasis.** We need the nearby malls, supermarkets, clinics and restaurants. Their guidebook pages currently invite guests to ask on WhatsApp.

## Reviews and social

20. **Google review link.** We need the direct "write a review" link from the Google Business Profile (it contains a place ID). The site currently links to a Google Maps search for "Indigo Luxury Residences Nairobi". Update `reviews.googleUrl` in `config.js` and `data/reviews.json`.
21. **Google rating.** The site shows 5.0 from 7 reviews. Update `config.js` and `data/reviews.json` as it changes. Do not add reviews that guests haven't written.
22. **The guest quote** ("the true definition of elegance…") has no name. Can we name the guest, with permission?
23. The old **"Leave a Review"** button went to writeacustomerreview.com. It's replaced by an on-site form (moderated via WhatsApp/email for now) plus the Google link. OK to retire the old service?

## Team (About page)

24. The old About page lists **Trevis Ryan (Product Manager), Kevin Nye (HR Lead) and Alex Young (Customer Support Lead)** with generic stock photos. These look like website-template placeholders, so they're **not** on the new site. Please confirm, and send real names, roles and photos for anyone who should appear.
25. **Eunice Voreza Ebole (Office Manager)** is shown with initials; please send a photo if you'd like one.
26. Two photos labelled "Indigo Staff" (a young person in a suit, and a WhatsApp selfie) weren't used because we don't know who they are.

## Technical

27. **Domain.** The preview runs at `https://ceoblackcodelabs.github.io/BlackCodeLabs/BKP/Indigo`. At launch, run `python3 tools/set_base_url.py https://www.indigoluxuryresidence.com` so canonical links, share images and the sitemap use the real domain.
28. **Form service.** Optional: set `FORM_ENDPOINT` in `config.js` (for example a Formspree form) so every request is also emailed automatically, in addition to WhatsApp.
29. **Private guest links.** Each apartment has an unlisted guest guide (for example `/guest/oak-7k2m/`). These are hidden from search engines but aren't password-protected, so don't put door codes or the Wi-Fi password on them.
30. **Calendar sync.** Until the backend exists, booked nights must be copied by hand into `data/blocked-dates.json` from Airbnb and Booking.com. See `docs/BACKEND_CONTRACT.md` for the automatic version.
31. **Reserveport integration.** The supplied Wix audit screenshot shows the browser's request to `https://pms.reserveport.com/api/propertydetails` blocked by CORS. Please provide the Reserveport support contact and confirm the supported Wix app/widget or server API contract, property ID, allowed Wix origins, and sandbox payment flow. Do not remove the current live integration or publish a replacement until the Reserveport flow has passed end-to-end testing. See `wix-studio/RESERVEPORT.md`.
