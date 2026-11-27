/* =========================================================
   Travel Service Iceland — site settings.
   Change prices, contacts, payment links and switches HERE.
   Every price on the site and in the booking wizard reads from this file.
   Prices are in EUR, PER VEHICLE (not per person).
   ========================================================= */
window.TSI = window.TSI || {};
window.TSI.config = {
  /* Later backend (Django + DRF). Leave empty until it exists. See docs/BACKEND_CONTRACT.md */
  API_BASE: '',
  /* Optional form service (e.g. a Formspree endpoint). Empty = WhatsApp + email only. */
  FORM_ENDPOINT: '',
  /* AI assistant switch. false = the chat button opens WhatsApp. See docs/ASSISTANT_PLAN.md */
  ASSISTANT_ENABLED: false,

  contact: {
    whatsapp: '3548833777',                    // main WhatsApp line, no + or spaces
    phone: '+354 88 33 777',
    mobile: '+354 848 7016',
    email: 'info@travelservice.is'
  },

  /* ISK per 1 EUR, used for the króna display only. Bookings are quoted in EUR. */
  iskPerEur: 144,
  iskRounding: 100,                             // show ISK rounded to the nearest 100

  /* Passenger groups. Prices are per vehicle for each group. */
  bands: {
    small: { min: 1, max: 4, label: '1–4 passengers' },
    large: { min: 5, max: 7, label: '5–7 passengers' }
  },
  maxPassengers: 7,                             // more than this = larger vehicle, price on request

  /* Cancellation rules (from the current terms). 'short' = transfers and Reykjavík-area services,
     'long' = full-day and long-distance tours. */
  cancellation: {
    short: { hours: 24, text: 'Free cancellation up to 24 hours before pick-up.' },
    long: { hours: 120, text: 'Free cancellation up to 5 days before the tour.' }
  },

  /* Optional card payment link per service (for example a Stripe Payment Link).
     Leave empty and the guest is told the secure payment link will be sent by message. */
  paymentLinks: {
    'airport-transfer': '', 'blue-lagoon': '', 'golden-circle': '', 'south-coast': '',
    'glacier-lagoon': '', 'south-coast-glacier-2-day': '', 'vip-custom': '', 'womens-tours': '', 'cruise-ship': '', 'sky-lagoon': ''
  },

  reviews: {
    googleRating: 5.0,
    googleCount: 9,
    googleUrl: 'https://www.google.com/maps/search/?api=1&query=Travel%20Service%20Iceland%20Reykjavik'
  },

  /* What the price includes, shown in the booking summary. */
  includes: {
    transfer: ['Private vehicle, no shared rides', 'Professional local driver', 'Meet & greet with a name sign (airport)', 'Free child seats on request'],
    tour: ['Private vehicle and local driver-guide', 'Door-to-door pick-up and drop-off', 'Fuel, parking and taxes', 'Flexible stops at your pace', 'Free child seats on request']
  },
  notIncluded: 'Entrance fees (lagoons, craters, ice caves) and meals are paid on site.',

  /* Services and routes. price: { small, large } in EUR per vehicle, or null = price on request. */
  services: {
    'airport-transfer': {
      name: 'Keflavík Airport Transfer', kind: 'transfer', policy: 'short', needsFlight: true,
      routes: [{ id: 'kef-reykjavik', label: 'Keflavík Airport (KEF) ↔ Reykjavík', price: { small: 160, large: 210 }, duration: 'about 45 minutes' }]
    },
    'blue-lagoon': {
      name: 'Blue Lagoon Transfer', kind: 'transfer', policy: 'short',
      routes: [
        { id: 'one-way', label: 'One way: Reykjavík ↔ Blue Lagoon', price: { small: 160, large: 220 }, duration: 'about 45 minutes' },
        { id: 'return', label: 'Return, driver waits up to 3–4 hours', price: { small: 350, large: 450 }, duration: 'half day' }
      ]
    },
    'golden-circle': {
      name: 'Golden Circle Private Tour', kind: 'tour', policy: 'long',
      routes: [{ id: 'reykjavik-round-trip', label: 'Reykjavík round trip', price: { small: 620, large: 820 }, duration: 'about 6–8 hours' }]
    },
    'south-coast': {
      name: 'South Coast Private Tour', kind: 'tour', policy: 'long',
      routes: [
        { id: 'reykjavik-round-trip', label: 'Reykjavík round trip', price: { small: 790, large: 1050 }, duration: 'about 9–10 hours' },
        { id: 'one-way-vik', label: 'One way: Reykjavík → Vík', price: { small: 570, large: 680 }, duration: 'about 7–8 hours' }
      ]
    },
    'glacier-lagoon': {
      name: 'Glacier Lagoon Private Tour', kind: 'tour', policy: 'long',
      routes: [
        { id: 'from-vik', label: 'From Vík (South Coast)', price: { small: 640, large: 850 }, duration: 'about 8 hours' },
        { id: 'from-reykjavik', label: 'Reykjavík round trip', price: { small: 1150, large: 1450 }, duration: 'about 12–14 hours' }
      ]
    },
    'south-coast-glacier-2-day': {
      name: '2-Day South Coast & Glacier Lagoon', kind: 'tour', policy: 'long',
      routes: [{ id: 'two-day', label: 'Two-day private journey', price: null, duration: '2 days' }]
    },
    'vip-custom': {
      name: 'VIP & Custom Trip', kind: 'tour', policy: 'long',
      routes: [{ id: 'custom', label: 'Custom itinerary', price: null, duration: 'your choice' }]
    },
    'womens-tours': {
      name: 'Women’s Private Tour', kind: 'tour', policy: 'long',
      routes: [{ id: 'custom', label: 'Tailor-made tour', price: null, duration: 'your choice' }]
    },
    'cruise-ship': {
      name: 'Cruise Ship Tour or Transfer', kind: 'tour', policy: 'long',
      routes: [{ id: 'custom', label: 'From the cruise port', price: null, duration: 'fits your time in port' }]
    },
    'sky-lagoon': {
      name: 'Sky Lagoon Transfer', kind: 'transfer', policy: 'short',
      routes: [{ id: 'request', label: 'Reykjavík ↔ Sky Lagoon', price: null, duration: 'about 15 minutes' }]
    }
  }
};
