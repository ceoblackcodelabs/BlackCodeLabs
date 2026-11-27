# AI assistant plan

**Status:** designed, not switched on. Today the floating chat button on every page opens WhatsApp with a message that names the page (for example "Hello Ruth, I'd like to ask about the Golden Circle tour"). The chat window code is in `assets/js/assistant.js`. It turns on only when `ASSISTANT_ENABLED: true` **and** `API_BASE` are set in `config.js`. The browser only talks to our own backend (`POST /api/assistant/`). No AI provider is called from the front end and no API key is ever placed in it.

## Who it serves

Travellers planning Iceland: families, couples, solo travellers, cruise guests, VIP clients. The tone is warm, calm and brief, like Ruth.

## Languages

English first. German and French later (matching future `/de/` and `/fr/` pages). It replies in the guest's language.

## What it may answer, from the site's own data only

| Topic | Source |
|---|---|
| Services, routes, durations, what's included | Service / Route records (same as `config.js`) |
| Prices per vehicle, passenger bands, "on request" | Price rules (same as the quote logic) |
| Cancellation (24 h / 5 days), payment methods | Terms records |
| Child seats, vehicles, meeting point, flight delays | FAQ records (`data/faqs.json`) |
| Daylight by month, what to bring, weather tips | Good-to-know pages |
| Lagoons, whale watching, pools (links only) | Experiences pages |

It must not invent prices, availability, road conditions or facts. For weather and roads it links to vedur.is and safetravel.is and never predicts conditions itself.

## Tools the backend gives the assistant

1. `get_quote(service, route, passengers, date, time)` → same result as the site calculator
2. `create_booking_request(...)` → creates a `pending` booking (same fields as the wizard)
3. `lookup_faq(topic)`
4. `handover_to_human(reason, summary)` → WhatsApp notification to Ruth with the conversation summary

## Hand over to Ruth when

- groups over 7, multi-day or VIP trips, cruise timings, ice caves
- the guest asks for a discount or something outside the published prices
- complaints, lost property, payment problems
- weather or safety decisions about a booked tour
- the assistant is unsure, or the guest asks for a person

## Guardrails

- Never confirm a booking; only Ruth confirms availability.
- Never collect card details in chat; payment only through the secure link.
- Never give medical, legal or road-safety guarantees.
- Log conversations for 30 days, then delete (state this in `/privacy/` before launch).
- Cap message length and rate-limit per IP.
