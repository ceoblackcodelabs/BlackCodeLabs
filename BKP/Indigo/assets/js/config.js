/* =========================================================
   Indigo Luxury Residences — site settings.
   Change prices, discounts, contacts and switches HERE.
   Every calculator and price on the site reads from this file.
   ========================================================= */
window.INDIGO = window.INDIGO || {};
window.INDIGO.config = {
  /* Later backend (Django + DRF). Leave empty until it exists. See docs/BACKEND_CONTRACT.md */
  API_BASE: '',
  /* Optional form service (e.g. a Formspree endpoint). Leave empty to use WhatsApp + email only. */
  FORM_ENDPOINT: '',
  /* AI assistant switch. false = the chat button opens WhatsApp. See docs/ASSISTANT_PLAN.md */
  ASSISTANT_ENABLED: false,

  contact: {
    whatsapp: '254718998888',               // main WhatsApp line (no + or spaces)
    phones: ['+254 718 998 888', '+254 738 998 888'],
    email: 'info@indigoluxuryresidence.com'
  },

  /* KES per 1 USD. Used to show USD when an apartment has no USD rate, and to convert the late check-out fee. */
  fxKesPerUsd: 136,

  discounts: {
    weekly:  { minNights: 7,  percent: 15, label: 'Weekly rate (7+ nights)' },
    monthly: { minNights: 30, percent: 30, label: 'Monthly rate (30+ nights)' }
  },

  checkInFrom: '14:00',
  checkOutBy: '11:00',
  lateCheckout: { graceHours: 1, feeUsdPerHour: 20 },

  /* Deposit details shown after a booking request. Set mpesa to an object when confirmed, e.g.
     { paybill: '123456', account: 'Your name' } or { till: '123456' }.
     While null, guests are told the payment details come in our reply. */
  deposit: { mpesa: null, percent: null },

  reviews: {
    googleRating: 5.0,
    googleCount: 7,
    googleUrl: 'https://www.google.com/maps/search/?api=1&query=Indigo%20Luxury%20Residences%20Nairobi'
  },

  /* Blocked (already booked) nights, edited by hand for now. */
  blockedDatesUrl: 'data/blocked-dates.json',

  apartments: {
    'oak-classic-residency': {
      name: 'Oak Classic Residency', area: 'Kilimani', bedrooms: 3, sizeSqm: 120, floor: 18,
      maxGuests: 6, nightly: { kes: 12000, usd: 88 },
      airbnb: 'https://airbnb.com/h/oakclassic-kilimani', booking: 'https://www.booking.com/hotel/ke/3br-kilimani-nairobi-oak-classic-china-town-18fl-nairobi.html'
    },
    'neptune-residency': {
      name: 'Neptune Residency', area: 'Lavington', bedrooms: 2, sizeSqm: 95, floor: 16,
      maxGuests: 5, nightly: { kes: 8000, usd: 88 },
      airbnb: 'https://airbnb.com/h/neptune-lavington', booking: 'https://www.booking.com/hotel/ke/2br-lavington-nairobi-neptune-valley-arcade-16f.html'
    },
    'astoria-residency': {
      name: 'Astoria Residency', area: 'Lavington', bedrooms: 2, sizeSqm: 120, floor: 12,
      maxGuests: null, nightly: { kes: 12000 },
      airbnb: 'http://airbnb.com/h/indigo-astoria-2br', booking: 'https://www.booking.com/hotel/ke/2br-lavington-astoria-residency-nairobi-12fl-nairobi.html'
    },
    'city-oasis-residency': {
      name: 'City Oasis Residency', area: 'Lavington', bedrooms: 1, sizeSqm: 55, floor: null,
      maxGuests: null, nightly: { kes: 12000 },
      airbnb: null, booking: null
    }
  }
};
