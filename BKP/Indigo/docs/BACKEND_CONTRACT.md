# Backend contract (Django + Django REST Framework)

The static front end is ready to connect to a backend without a rewrite. Everything goes through three settings in `assets/js/config.js`:

| Setting | Today | With the backend |
|---|---|---|
| `API_BASE` | `''` | `https://api.indigoluxuryresidence.com/api` |
| `blockedDatesUrl` | `data/blocked-dates.json` | `https://api.indigoluxuryresidence.com/api/availability/` |
| `ASSISTANT_ENABLED` | `false` | `true` |

All forms call `INDIGO.api.submitForm(type, data)` in `assets/js/api.js`. When `API_BASE` is set it POSTs to the endpoint for that form type (below) **and** still opens WhatsApp, so guests always reach a person.

Conventions:

- JSON in, JSON out, UTF-8. Dates are `YYYY-MM-DD` (Africa/Nairobi). Money is an integer in KES, or a number with two decimals in USD.
- Errors: HTTP 4xx with `{"error": {"code": "dates_unavailable", "message": "Some of those nights are already booked."}}`.
- CORS: allow the site's origin only. Rate-limit public POSTs and keep the honeypot check (`website` must be empty).
- No secrets ever reach the browser. Payment and AI keys live only on the server.

---

## 1. Availability

`GET /api/availability/` returns booked nights for every apartment, in exactly the shape the front end already reads from `data/blocked-dates.json`:

```json
{
  "oak-classic-residency": [{ "from": "2026-12-20", "to": "2026-12-26", "source": "airbnb" }],
  "neptune-residency": [],
  "astoria-residency": [{ "from": "2027-01-03", "to": "2027-01-09", "source": "direct" }],
  "city-oasis-residency": []
}
```

Each range blocks every night from `from` to `to` inclusive. Guests may check out on the morning after `to`.

**How double bookings are prevented:**

1. **Import.** A scheduled task (Celery beat, every 10–15 minutes) downloads each apartment's iCal feed from Airbnb and Booking.com and stores the events as `BlockedRange(source="airbnb"|"booking")`.
2. **Export.** `GET /api/ical/<apartment>.ics` publishes direct bookings and manual blocks. Paste this URL into Airbnb and Booking.com so they block those nights too.
3. **Re-check before confirming.** `POST /api/bookings/` re-checks availability inside a database transaction. A held booking blocks its nights for a limited time (for example 2 hours) while the deposit is pending.
4. **Manual blocks** (owner stays, maintenance) are entered in the Django admin.

## 2. Quote

`POST /api/quote/` uses the same rules as `calculator.js`, server-side, so a guest can't change the price in the browser.

```json
// request
{ "apartment": "oak-classic-residency", "checkIn": "2026-12-05", "checkOut": "2026-12-12", "guests": 3, "lateHours": 0, "currency": "KES" }
// response
{
  "apartment": "oak-classic-residency", "nights": 7, "currency": "KES",
  "nightly": 12000, "subtotal": 84000,
  "discount": { "kind": "weekly", "percent": 15, "amount": 12600 },
  "lateFee": { "hours": 0, "amount": 0 },
  "total": 71400, "available": true
}
```

## 3. Create booking

`POST /api/bookings/`

```json
// request (fields match the front-end form)
{
  "apartment": "oak-classic-residency", "checkIn": "2026-12-05", "checkOut": "2026-12-12",
  "guests": 3, "lateHours": 0, "currency": "KES",
  "name": "Amina Otieno", "phone": "+254712345678", "email": "amina@example.com", "notes": "Arriving 20:00",
  "website": ""
}
// response 201
{
  "id": "BK-2026-0142", "status": "pending_deposit", "holdExpiresAt": "2026-11-27T18:00:00+03:00",
  "quote": { "total": 71400, "currency": "KES" },
  "deposit": { "amount": 21420, "currency": "KES", "methods": ["mpesa_stk", "mpesa_paybill", "card"] },
  "paymentUrl": "https://indigoluxuryresidence.com/pay/BK-2026-0142"
}
```

Statuses: `pending_deposit → confirmed → checked_in → completed`, plus `cancelled` and `expired`.

## 4. Payments

| Method | Endpoint | Notes |
|---|---|---|
| M-Pesa STK push | `POST /api/payments/mpesa/stk/` `{ "booking": "BK-…", "phone": "2547…" }` | Daraja STK push; returns `{ "checkoutRequestId": "…" }` |
| M-Pesa callback | `POST /api/webhooks/mpesa/` | Safaricom calls this. Verify the source and amount, mark the deposit paid, set the booking to `confirmed`, and send the WhatsApp confirmation. |
| Card (optional) | `POST /api/payments/card/` | Hosted checkout (e.g. Pesapal or Flutterwave). Their webhook goes to `POST /api/webhooks/card/`. |

Webhooks must be idempotent (store the provider's transaction ID). Never trust payment state sent from the browser.

## 5. Enquiries (corporate, long stay, contact)

`POST /api/enquiries/` with `{ "type": "corporate" | "contact", "data": { … }, "sentAt": "…" }` and response `201 { "id": "EQ-…" }`. The fields arrive with the same labels the form uses: Company, Contact name, Email, Phone, Apartment, Guests, Arrival, Departure, Invoice details, Notes.

## 6. Reviews (moderated)

- `POST /api/reviews/` with `{ "type": "review", "data": { "Name", "Apartment", "Rating", "Stay month", "Review" } }` → `201 { "status": "pending" }`
- `GET /api/reviews/?status=approved` → `[{ "quote", "author", "apartment", "rating", "date" }]`
- Approving a review in the Django admin publishes it. Until a backend exists, approved reviews are added by hand to `data/reviews.json`.

## 7. Assistant

`POST /api/assistant/` with `{ "page": "/apartments/oak-classic-residency/", "messages": [{ "role": "guest", "text": "Is it free 5–12 Dec?" }] }`, returning:

```json
{ "reply": "Yes, Oak Classic is free 5–12 December. 7 nights comes to KES 71,400 with the weekly discount. Shall I reserve it?",
  "actions": [{ "type": "quote", "apartment": "oak-classic-residency", "checkIn": "2026-12-05", "checkOut": "2026-12-12" }],
  "handover": false }
```

See `docs/ASSISTANT_PLAN.md`.

## 8. WhatsApp Business (later)

`POST /api/webhooks/whatsapp/` receives Meta Cloud API messages so the same assistant can answer on WhatsApp, with a hand-over to Ruth's team inbox.

## Data model (sketch)

`Apartment` (slug, name, area, bedrooms, size, maxGuests, nightlyKES, nightlyUSD, icalImportUrls), `RateRule` (weekly %, monthly %, late fee), `BlockedRange`, `Booking`, `Payment`, `Enquiry`, `Review`, `GuestGuide` (public slug, private token).
