"""Industries ("niches") and the offers we make to each.

Single source of truth used by the first-visit pop-up, the /industries/ pages,
the blog (Post.niche / Post.service) and the content API. Add a niche or an
offer here and every one of those picks it up.
"""

SERVICES = [
    {
        "slug": "ai-erp",
        "name": "AI-powered ERP",
        "short": "Run the whole company from one system that finds leads, follows up and alerts you when a deal closes.",
        "icon": "grid",
    },
    {
        "slug": "website-revamp",
        "name": "Website revamp",
        "short": "A fast, modern website that ranks on Google and turns visitors into enquiries.",
        "icon": "layout",
    },
    {
        "slug": "lead-automation",
        "name": "AI lead generation & follow-up",
        "short": "Find new leads, answer every enquiry in seconds and follow up automatically on WhatsApp and email.",
        "icon": "zap",
    },
    {
        "slug": "system-integration",
        "name": "Connect your existing systems",
        "short": "Link your website, CRM, M-Pesa, WhatsApp and accounting so data flows without retyping.",
        "icon": "link",
    },
    {
        "slug": "seo",
        "name": "SEO & Google ranking",
        "short": "Get found on Google when customers in your area search for what you sell.",
        "icon": "search",
    },
    {
        "slug": "mobile-app",
        "name": "Mobile app",
        "short": "Your own Android and iOS app for bookings, payments, orders and loyalty.",
        "icon": "smartphone",
    },
    {
        "slug": "cybersecurity",
        "name": "Cybersecurity & data protection",
        "short": "Protect your website, systems and customer data, and stay on the right side of the Data Protection Act.",
        "icon": "lock",
    },
    {
        "slug": "digital-marketing",
        "name": "Branding & digital marketing",
        "short": "A strong brand, social media and ads that bring in leads you can measure.",
        "icon": "trending",
    },
]

# The ERP capabilities every niche gets. Shown on each industry page.
ERP_FEATURES = [
    ("Lead pipeline", "See every lead at every stage, and exactly where deals get lost."),
    ("AI lead hunting", "The system searches for new prospects and adds them to your pipeline."),
    ("Competitor watch", "Track competitors' prices, offers and activity in one place."),
    ("Automatic follow-ups", "WhatsApp, email and call reminders run until the lead answers."),
    ("Closed-deal alerts", "Your team handles the routine. You get told when a deal is won."),
    ("Who earns what", "Every lead has an owner, so commissions and performance are clear."),
    ("Staff & attendance", "Manage employees, clock-in times and attendance from your phone."),
    ("M-Pesa & finance", "Request payments, track receipts and see revenue as it happens."),
]

NICHES = [
    {
        "slug": "real-estate",
        "noun": "property business",
        "audience": "real estate agencies and developers",
        "name": "Real Estate",
        "label": "Agencies, developers & property managers",
        "headline": "Run your property business on autopilot.",
        "intro": ("From the first WhatsApp enquiry to the signed sale agreement, every lead, viewing, "
                  "agent and commission in one AI-powered system."),
        "questions": [
            "Are buyers waiting hours for a reply while they message three other agents?",
            "Do you know which agent is sitting on your hottest leads?",
            "Are viewings booked on paper and forgotten on the day?",
            "Do diaspora buyers lose interest because nobody followed up?",
        ],
        "proof": ["realty-boris", "marisol-estates", "montaire-collection-property-management", "2hame-realestate"],
        "icon": "home",
    },
    {
        "slug": "tourism",
        "noun": "tourism business",
        "audience": "tour operators and travel companies",
        "name": "Tourism & Travel",
        "label": "Tour operators, safari companies, hotels & travel agents",
        "headline": "More bookings, fewer missed enquiries.",
        "intro": ("Answer travellers in seconds in any time zone, send quotes and itineraries fast, collect deposits "
                  "and keep every booking and guide on schedule."),
        "questions": [
            "Are overseas enquiries arriving while you sleep and going cold by morning?",
            "How long does it take your team to send a custom quote?",
            "Do you know how many enquiries became bookings last month?",
            "Is your website taking direct bookings, or sending guests to the big booking sites?",
        ],
        "proof": ["daysafari-adventures"],
        "icon": "compass",
    },
    {
        "slug": "car-dealers",
        "noun": "car dealership",
        "audience": "car dealers",
        "name": "Car Dealers",
        "label": "Car yards, importers & dealerships",
        "headline": "Sell more cars without chasing every lead by hand.",
        "intro": ("Stock, enquiries, test drives, financing and follow-ups in one system that keeps every buyer warm "
                  "until they drive away."),
        "questions": [
            "Are buyers asking “is this car still available?” and getting no answer?",
            "Do test drives get booked and then forgotten?",
            "Is your stock list on the website up to date right now?",
            "Do you know which salesperson closes, and which one loses leads?",
        ],
        "proof": ["topnotch-tints"],
        "icon": "car",
    },
    {
        "slug": "insurance",
        "noun": "insurance agency",
        "audience": "insurance agencies and brokers",
        "name": "Insurance",
        "label": "Agencies, brokers & intermediaries",
        "headline": "Never miss a quote or a renewal again.",
        "intro": ("Capture quote requests, follow up automatically, remind clients before renewals and see every "
                  "agent's pipeline and commission in one place."),
        "questions": [
            "How many quote requests never get a follow-up?",
            "Do policies lapse because nobody reminded the client in time?",
            "Can you see each agent's pipeline and commission without a spreadsheet?",
            "Are clients still sending documents through five different WhatsApp chats?",
        ],
        "proof": [],
        "icon": "shield",
    },
    {
        "slug": "schools",
        "noun": "school",
        "audience": "schools, colleges and training centres",
        "name": "Schools & Education",
        "label": "Schools, colleges & training centres",
        "headline": "Fill every class and keep every parent informed.",
        "intro": ("Admissions enquiries, fee payments, parent communication and staff attendance in one system, "
                  "so your team teaches instead of chasing paperwork."),
        "questions": [
            "Do admission enquiries go unanswered during holidays and weekends?",
            "Are fee balances tracked in spreadsheets and chased one parent at a time?",
            "Do parents call the office because they can't find simple information?",
            "Can you see teacher and staff attendance without a paper register?",
        ],
        "proof": [],
        "icon": "book",
    },
    {
        "slug": "logistics",
        "noun": "logistics company",
        "audience": "logistics, transport and courier companies",
        "name": "Logistics & Transport",
        "label": "Couriers, movers, freight & fleets",
        "headline": "Quote faster, deliver on time, get paid sooner.",
        "intro": ("Quote requests, bookings, drivers, deliveries and payments tracked in one system, with customers "
                  "updated automatically at every step."),
        "questions": [
            "How long does a customer wait for a delivery or moving quote?",
            "Do customers call to ask “where is my parcel?” all day?",
            "Do you know which driver is where, and which jobs are running late?",
            "Are proof of delivery and payments matched by hand at month end?",
        ],
        "proof": [],
        "icon": "truck",
    },
    {
        "slug": "healthcare",
        "noun": "clinic",
        "audience": "clinics, hospitals and pharmacies",
        "name": "Healthcare & Clinics",
        "label": "Clinics, hospitals, dental & pharmacies",
        "headline": "Fewer missed appointments, more patients served.",
        "intro": ("Appointment booking, reminders, patient enquiries and staff rosters in one system that keeps "
                  "your front desk calm and your diary full."),
        "questions": [
            "How many patients book and then simply don't turn up?",
            "Is your front desk answering the same questions on the phone all day?",
            "Can patients book an appointment online at 10 pm?",
            "Do you know which services and doctors are fully booked next week?",
        ],
        "proof": [],
        "icon": "heart",
    },
    {
        "slug": "retail",
        "noun": "retail business",
        "audience": "shops, supermarkets and online stores",
        "name": "Retail & E-commerce",
        "label": "Shops, supermarkets & online stores",
        "headline": "Sell online and in store from one system.",
        "intro": ("Stock, orders, M-Pesa payments, WhatsApp sales and customer follow-ups connected, so you sell "
                  "more and count less."),
        "questions": [
            "Are customers ordering on WhatsApp and getting lost in the chats?",
            "Does your online stock match what is actually on the shelf?",
            "Do customers who bought once ever hear from you again?",
            "Do you know your best-selling products this week without a stock take?",
        ],
        "proof": ["bhealthy-ecommerce"],
        "icon": "bag",
    },
    {
        "slug": "law-firms",
        "noun": "law firm",
        "audience": "law firms and advocates",
        "name": "Law Firms",
        "label": "Advocates, legal practices & chambers",
        "headline": "Run your practice, not your paperwork.",
        "intro": ("Client intake, matters, court dates, documents, billable time and fee payments in one secure system, "
                  "so your advocates spend their time on the law."),
        "questions": [
            "Do new client enquiries wait days for a callback?",
            "Are court dates and deadlines tracked in diaries that only one person checks?",
            "Is billable time recorded at the end of the month, from memory?",
            "Can you see every open matter, its stage and its fees on one screen?",
        ],
        "proof": [],
        "icon": "scale",
    },
    {
        "slug": "other",
        "noun": "business",
        "audience": "businesses of every kind",
        "name": "Other business",
        "label": "Any business we have not listed",
        "headline": "Whatever you sell, stop losing leads.",
        "intro": ("Every business runs on leads, follow-ups and people. We build the system that handles the routine "
                  "so your team can focus on closing."),
        "questions": [
            "Are enquiries scattered across phones, WhatsApp and email?",
            "Does follow-up depend on someone remembering?",
            "Can you see today's sales, leads and staff attendance on one screen?",
            "Is your website bringing you customers, or just sitting there?",
        ],
        "proof": ["verrifix", "team-and-fix"],
        "icon": "briefcase",
    },
]

NICHE_BY_SLUG = {n["slug"]: n for n in NICHES}
SERVICE_BY_SLUG = {s["slug"]: s for s in SERVICES}
NICHE_CHOICES = [(n["slug"], n["name"]) for n in NICHES]
SERVICE_CHOICES = [(s["slug"], s["name"]) for s in SERVICES]


def funnel_config():
    """The small JSON the pop-up needs (embedded on public pages)."""
    used = {n["icon"] for n in NICHES} | {x["icon"] for x in SERVICES}
    return {
        "niches": [{"slug": n["slug"], "name": n["name"], "label": n["label"], "icon": n["icon"], "noun": n["noun"]}
                   for n in NICHES],
        "services": [{"slug": x["slug"], "name": x["name"], "short": x["short"], "icon": x["icon"]} for x in SERVICES],
        "icons": {k: v for k, v in ICON_PATHS.items() if k in used},
    }


# Feather icons (MIT), shared with funnel.js so the pop-up and the pages match.
ICON_PATHS = {
    "home": '<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    "compass": '<circle cx="12" cy="12" r="10"/><path d="m16.24 7.76-2.12 6.36-6.36 2.12 2.12-6.36 6.36-2.12z"/>',
    "car": '<path d="M5 17h14M5 17a2 2 0 1 0 4 0M15 17a2 2 0 1 0 4 0M3 17V11l2-5h14l2 5v6"/><path d="M3 11h18"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "truck": '<rect x="1" y="3" width="15" height="13"/><path d="M16 8h4l3 3v5h-7V8z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>',
    "heart": '<path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/>',
    "bag": '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><path d="M3 6h18M16 10a4 4 0 0 1-8 0"/>',
    "scale": '<path d="M12 3v18M7 21h10M4 7h16M12 3l-1 4h2z"/><path d="M6 7l-3 7a3 3 0 0 0 6 0zM18 7l-3 7a3 3 0 0 0 6 0z"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/>',
    "smartphone": '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "trending": '<path d="m23 6-9.5 9.5-5-5L1 18"/><path d="M17 6h6v6"/>',
    "grid": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/>',
    "layout": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/>',
    "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>',
    "link": '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
}


def icon_svg(name):
    from django.utils.safestring import mark_safe
    return mark_safe('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
                     'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
                     + ICON_PATHS.get(name, "") + "</svg>")
