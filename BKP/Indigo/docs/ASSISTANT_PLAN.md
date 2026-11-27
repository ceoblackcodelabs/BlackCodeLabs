# AI assistant plan

**Status:** designed, not switched on. Today the floating chat button on every page opens WhatsApp with a message that names the page (for example "I'd like to ask about Oak Classic Residency"). The chat window code is already in `assets/js/assistant.js`. It turns on when `ASSISTANT_ENABLED: true` **and** `API_BASE` are set in `config.js`. The browser only ever talks to our own backend (`POST /api/assistant/`). No AI provider is called from the front end, and no API key is ever placed in it.

## Who it serves

Travellers, business guests and families, before, during and after a stay. The tone is warm, calm and brief, like Ruth's team.

## Languages

English and Swahili. It replies in the guest's language and greets in both ("Karibu! Welcome to Indigo.").

## What it must answer from the site's own data

| Topic | Source |
|---|---|
| Apartments: area, floor, bedrooms, size, max guests, amenities | Apartment records (same data as the apartment pages) |
| Prices, weekly 15% and monthly 30% discounts, late check-out fee | Rate rules (same as `config.js` / quote endpoint) |
| Availability for given dates | Availability endpoint (iCal-synced) |
| Check-in 14:00, check-out 10:00, grace hour, quiet hours | House rules |
| House rules, cleaning policy, cameras notice, house manual | House rules records |
| Neighbourhood: malls, supermarkets, clinics, restaurants | Guidebook records |
| How booking, deposits and cancellation work | Booking policy (once Ruth confirms it, see OPEN_QUESTIONS) |
| Contacts and directions | Settings |

It must not invent prices, availability, policies or facts. If the data doesn't cover a question, it hands over.

## Tools the backend gives the assistant

1. `check_availability(apartment, checkIn, checkOut)`
2. `get_quote(apartment, checkIn, checkOut, guests, lateHours, currency)`
3. `create_booking_request(apartment, dates, guests, name, phone, email, notes)` creates a booking with `pending_deposit` status
4. `send_payment_link(booking)` sends an M-Pesa STK push or a payment link
5. `lookup_policy(topic)` covers house rules, cleaning, cancellation, check-in
6. `get_guidebook(apartment)` returns the public guidebook and the private guest link
7. `handover_to_human(reason, summary)` notifies Ruth's team on WhatsApp with the conversation so far

## Journey

- **Before booking:** answer questions, check dates, quote, create the booking request, send the payment link.
- **Before arrival** (24–48 hours): send arrival details, the check-in time, directions and the private guest-guide link. The Wi-Fi password is sent in this message, never published on the site.
- **During the stay:** answer questions from the house manual and guidebook. Hand over anything about maintenance, electricity or internet straight away.
- **After check-out:** thank the guest and ask for a review, with links to the on-site form and Google.

## Hand over to Ruth and the team when

- the guest complains or is unhappy
- the request is special (early check-in outside availability, airport pick-up, events, extra guests, pets)
- the group is large or the booking is for a company (corporate stays)
- anything falls outside the published rules or prices, or the guest asks for a discount
- payment fails or the guest disputes a charge
- safety or security issues come up
- the assistant is unsure, or the guest asks for a person

On hand-over it says so clearly ("I'm passing this to Ruth's team now; they'll reply here shortly") and sends the team a summary.

## Guardrails

- Never confirm a booking until the deposit webhook has marked it paid.
- Never share door codes or Wi-Fi passwords before a confirmed, paid booking.
- Keep personal data to the minimum needed; follow the Kenya Data Protection Act. Log conversations for quality, with a retention limit.
- Rate-limit by session and phone number.

## Rollout

1. Backend endpoints live (availability, quote, bookings, payments).
2. Assistant answering questions only, staff reviewing transcripts.
3. Assistant creating booking requests and sending payment links.
4. The same assistant on WhatsApp (Meta Cloud API webhook), sharing the team inbox.
