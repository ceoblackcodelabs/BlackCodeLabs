# Backend contract (later: Django + Django REST Framework)

The site runs today with **no backend**: every form opens WhatsApp with the message ready (email as fallback). When a backend exists, set `API_BASE` in `assets/js/config.js` and the front end will also POST each request there. Nothing else in the HTML needs to change.

## Endpoints the front end calls

All requests are `POST`, `Content-Type: application/json`, body:

```json
{ "type": "booking", "data": { ... }, "sentAt": "2027-03-01T10:22:31.000Z" }
```

| `type` | Endpoint | Sent from |
|---|---|---|
| `booking` | `POST {API_BASE}/bookings/` | Booking wizard (`/book-online/`) |
| `contact` | `POST {API_BASE}/enquiries/` | Contact form |
| `custom` | `POST {API_BASE}/enquiries/` | Reserved for custom-trip forms |

### `booking` data (labels are human-readable; map them server-side)

| Key | Example | Notes |
|---|---|---|
| `Service` | `Keflavík Airport Transfer` | service name from `config.js` |
| `Option` | `Keflavík Airport (KEF) ↔ Reykjavík` | route label |
| `Date` | `Wed, 10 Mar 2027` | display format; the backend should also accept ISO (planned: add `dateISO`) |
| `Pick-up time` | `14:30` | 24 h, Iceland time (UTC) |
| `Passengers` | `4` | 1–7; 8+ = price on request |
| `Flight` | `FI614 (arriving)` | airport transfers only |
| `Pick-up`, `Drop-off` | `KEF arrivals`, `Hotel Borg` | |
| `Child seats` | `1 (ages 3)` | free |
| `Extra stops / requests` | free text | |
| `Price` | `€160 per vehicle` or `On request` | **never trust this**: recompute from the price table |
| `Name`, `Email`, `Phone / WhatsApp`, `Reply by` | | `Reply by`: WhatsApp, Email or Phone call |
| `website` | `""` | honeypot; reject if not empty |

Response the front end can use (optional):

```json
{ "ok": true, "reference": "TSI-2027-0042", "status": "pending", "paymentUrl": "https://..." }
```

Errors: `400` with `{ "ok": false, "errors": { "field": "message" } }`. The front end never waits on this: WhatsApp always opens.

## Suggested models

- **Service** (slug, name, kind transfer/tour, cancellation policy short/long, needs_flight, active)
- **Route** (service, slug, label, duration, price_small_eur, price_large_eur or null = on request)
- **Booking** (reference, route, date, time, passengers, flight, direction, pickup, dropoff, child_seats, child_ages, extras, name, email, phone, reply_channel, price_eur, status: pending → confirmed → paid → completed / cancelled, created_at)
- **Enquiry** (type, name, email, phone, topic, message, created_at)
- **Review** (author, trip, rating, text, approved) → feeds `data/reviews.json`

## Server rules

1. Recompute the price from `Route` and passenger band (1–4 / 5–7). The front-end price is display only.
2. Validate date ≥ today (Iceland time) and time `HH:MM`.
3. Validate the flight number format for airport transfers (`^[A-Z0-9]{2}\s?\d{1,4}[A-Z]?$`).
4. Cancellation deadline: pick-up minus 24 h (`short`) or 120 h (`long`).
5. Rate-limit by IP, reject non-empty honeypot, cap body size.
6. Send Ruth a WhatsApp/email notification on every new booking; send the guest a confirmation with a payment link (Stripe Checkout or Payment Link) only after Ruth confirms availability.
7. CORS: allow only the site's origin. Add the API origin to `connect-src` in the CSP meta tag of each page.
8. GDPR: keep bookings only as long as needed for accounting; let guests request deletion (see `/privacy/`).

## Optional: read endpoints

- `GET {API_BASE}/prices/` → the same shape as `services` in `config.js`, so prices can be managed in Django admin. (Not wired yet; `config.js` remains the source until then.)
- `GET {API_BASE}/availability/?date=2027-03-10` → `{ "available": true }` for a later availability check in the wizard.
