# Open questions for Ruth & Kristófer

Things found while moving the content from the current Wix site (travelservice.is) that only you can confirm. Nothing below has been guessed: where the old site disagreed with itself, the new site uses the value named here and is easy to change in `assets/js/config.js`.

## 1. Prices: the old site shows different numbers in different places

All prices are **per vehicle**, for 1–4 or 5–7 passengers. The new site uses the **home page** prices everywhere. Please confirm, or tell us the right ones:

| Trip | Home page (used now) | Tour page on the old site |
|---|---|---|
| Golden Circle | €620 / €820 | €570 / €680 and "82,000 ISK" |
| South Coast, Reykjavík round trip | €790 / €1,050 | €640 / €850 |
| Glacier Lagoon from Reykjavík | €1,150 / €1,450 | €1,280 / €1,700 |

Also:
- **Blue Lagoon:** one page says "5–8 passengers", the other "5–7". The site uses 5–7 (the maximum is set by `maxPassengers: 7`).
- **ISK prices:** the site converts EUR to ISK at **144 ISK per €1**, rounded to the nearest 100 ISK, for guidance only. Bookings are quoted in EUR. Do you want fixed ISK prices instead, and what rate?
- **Prices still on request:** 2-day South Coast & Glacier Lagoon, VIP & custom, women's tours, cruise ship service, Sky Lagoon transfer, ice cave add-on. Add a price in `config.js` and it appears everywhere.

## 2. Business details

- **"ID: 050483-4609" in the old footer** looks like a personal kennitala, not a company number. It is **not** shown on the new site. If you have a company kennitala / VAT number you want shown, send it.
- **Names:** the old site also uses "Indigo Travel Service Iceland" and the older "Taxi For You". The new site uses only **Travel Service Iceland**. Correct?
- **US phone number:** the old site lists a US number with an extra "1-" prefix that makes it un-dialable. It is left out for now; send it again if you want it shown.
- **Address:** the site says "Reykjavík, Iceland" only. Do you want a street address or a Google Business Profile map pin?
- **Social links used:** facebook.com/touristservice.is and instagram.com/travelservice_iceland. Please confirm the Facebook one (its name differs from the business name).

## 3. Reviews

- The old site's Endorsal reviews widget couldn't be copied (it loads from Endorsal's servers). We have **not** written or copied any reviews. Send us the reviews you have permission to publish (name or initials, trip, text) and they go in `data/reviews.json`.
- Google rating shown: **5.0 from 9 reviews.** Please confirm, and send the direct link to your Google Business Profile reviews (right now the button opens a Google Maps search).

## 4. Photos

- **Partner photos** (Blue Lagoon, Sky Lagoon, Fontana, Krauma, Secret Lagoon, whale-watching companies) came from the old site. Do you have permission to use them? If not, we swap in your own photos.
- **Icelandair and Wix stock images** on the old site were **not** used.
- **Team photos** (Ruth, Kristófer, wedding/landscape photo) are used on the home and About pages. OK to use them?
- More of your own photos of the vehicles, guests on tour (with their permission) and real pick-ups would make the site stronger.

## 5. Pages removed or merged

- **Forum, Members and Cart** pages from Wix are dropped and redirect to the home page.
- **Solar eclipse 2026** page is archived (the eclipse was on 12 August 2026) and redirects to Day tours. Want an eclipse page for a future date?
- **"Travel quotes"** page redirects to Good to know.

## 6. Booking & payment

- Do you have **card payment links** (for example Stripe Payment Links) per service? Paste them into `paymentLinks` in `config.js`.
- **Cancellation:** the site shows 24 hours for transfers and 5 days for full-day tours, as in your current terms. Correct for the 2-day tour and VIP trips too?
- **Booking lead time:** should the wizard block same-day bookings, or a minimum number of hours ahead?
- **Ice cave add-on:** which glacier company do you book with, and what is the price?

## 7. Small text fixes we made

"Oktober" → "October", "Se knows" → "She knows", plus general tidying. Tell us if any wording should go back.

## 8. Launch

- Final domain: we assume **https://www.travelservice.is**. Run `python3 tools/set_base_url.py https://www.travelservice.is` before going live.
- German or French versions? The structure is ready for `/de/` and `/fr/`.
