from django.db import migrations

# Plain text only: paragraphs separated by a blank line, "•" for list items.
COPY = {
"topnotch-tints": dict(
    summary="A website and shop-management system for Topnotch Tints, a window tinting business: services shown clearly to customers, with bookings, vehicle details, job tracking, payments and staff organised in one place.",
    description="""Topnotch Tints is a window tinting shop that needed to look professional online and run smoothly behind the counter. We built a website that presents its services clearly and makes it easy for customers to get in touch, together with a system that keeps the shop organised.

What it covers:
• Customer bookings and vehicle details
• Job tracking from arrival to completion
• Payments, staff and service history in one place

The result is no messy paperwork and no missed jobs, just a clean, streamlined system that keeps the shop running smoothly and the customers coming back."""),
"votehub-awards-platform": dict(
    title="BCL Production Awards Platform",
    summary="A live voting and competition platform for BCL Production's award shows, with M-Pesa payments, digital tickets and tour bookings.",
    description="""BCL Production runs branded award shows and needed one platform to handle everything around them. We built it end to end, managed from a single admin area.

What it does:
• Real-time voting for nominees, with votes paid for by M-Pesa STK push
• Digital ticketing for events
• Tour and event bookings
• One admin area where the team manages nominees, votes, tickets and bookings

Fans vote and pay from their phones in seconds, and the organisers see results as they happen."""),
"realty-boris": dict(
    summary="A premium Nairobi real estate website with filterable property listings, WhatsApp enquiries and viewing requests, plus a custom system that runs the agency's leads, sales, finance and marketing.",
    description="""Realty Boris is a Nairobi real estate company selling and renting apartments, penthouses, villas and townhouses. We built both its public website and the internal system the team runs the business on.

The website
• Featured listings with location, bedrooms and price, each with a View Details button and a one-tap WhatsApp enquiry
• Browsing by area (Westlands, Kilimani, Kileleshwa, Lavington, Karen, Riverside, Runda and more), by style, budget and use, whether for family or investment
• A viewing scheduler, a general enquiry form, a blog and area guides, a media section with videos and a Google reviews widget
• A language selector and floating contact buttons for call, WhatsApp and social channels on every page

The management system
A custom platform that gives every department one shared view of leads, clients and properties.
• Front desk and sales: lead capture from WhatsApp, calls, walk-ins and social channels, a pipeline from enquiry to closed deal, and agents who only see their own leads
• Finance, marketing and production: dedicated modules for each team, plus reports, imports and exports, calendar, tasks and notifications
• Documents: PDF generation and e-signature with a certificate page
• Security and control: role-based access for every staff level, two-factor sign-in for sensitive roles, a full audit history of changes and data-protection tooling"""),
"2hame-realestate": dict(
    summary="Kenya's all-in-one real estate platform connecting tenants, landlords, buyers, agents and movers, with verified listings, transparent pricing and tools to search, list and move.",
    description="""Tuhame (2Hame) is a real estate platform built for how Kenyans actually find, rent and move into homes. It connects tenants, landlords, buyers and agents directly, so people deal with each other without the usual runaround.

What it offers:
• Verified property listings with transparent pricing
• Tools for landlords and agents to list and manage their properties
• A movers marketplace and a move-cost calculator for tenants planning a move
• Tenant accounts for rent and bills, with each tenant seeing only their own
• Help centre, safety tips and issue reporting

The goal is simple: find a home, move in and settle with confidence."""),
"daysafari-adventures": dict(
    summary="A safari and tourism booking website showcasing curated Kenyan travel experiences, with safari packages and day trips that visitors can book online.",
    description="""DaySafari Adventures offers safari packages and day trips across Kenya. We built a tourism website that showcases each experience clearly and lets visitors book online.

What we focused on:
• Safari packages and day trips presented with the detail travellers look for
• Simple online booking
• A content structure built for local search, so the site can be found for the Kenyan travel searches that matter to the business

It gives DaySafari a professional shopfront that works on any phone."""),
"bhealthy-ecommerce": dict(
    summary="An online store for BHealthy selling Halal-certified sports nutrition and beauty products, with a browsable catalogue, secure checkout and easy ordering.",
    description="""BHealthy sells Halal-certified sports nutrition, supplements and beauty products. We built its online store with a modern beauty-retail look and feel.

What it covers:
• A browsable catalogue for sports nutrition and supplements, and a separate range for beauty products
• Easy ordering with payment options suited to Kenyan customers, including M-Pesa
• A clean, mobile-friendly shopping experience

Customers can find what they need and order quickly."""),
"marisol-estates": dict(
    summary="A real estate website and management system for Marisol Estates, connecting buyers, sellers, landlords and tenants across Nairobi and helping the team manage its property portfolio in one place.",
    description="""Marisol Estates connects buyers, sellers, landlords and tenants across Nairobi's most desirable neighbourhoods, from leafy Kilimani apartments to gated family estates in Tatu City. We built the platform that supports that service.

What it covers:
• A polished public website that presents the portfolio and neighbourhoods
• A management system for the property portfolio and daily operations
• Everything the team needs in one place, so clients get quick, informed answers

It matches Marisol's promise of deep local knowledge and a client experience that puts people first."""),
"montaire-collection-property-management": dict(
    summary="Premium short-stay (BNB) management and property solutions for Montaire Collection: a platform that maximises returns for owners and gives guests an unforgettable experience.",
    description="""Montaire Collection manages premium short-stay properties and offers wider property solutions. The platform is built around the outcomes people actually want.

Who it serves:
• Renters, who get better choices and a smoother stay
• Owners, who receive serious enquiries and better returns
• Service providers, who reach customers that understand what they offer
• Property teams, who get a system that keeps operations in order

The platform is designed so guests, owners and staff each get what they need."""),
"team-and-fix": dict(
    summary="A website for Team and Fix presenting its cleaning services for homes and industries, with a simple way to request a quote.",
    description="""Team and Fix provides reliable cleaning solutions for homes and industrial spaces. We built its website to explain the services clearly and make it simple to request a quote.

The business delivers high-quality results using proven methods, modern equipment and eco-friendly products, so the site focuses on building trust and turning visitors into quote requests.

What it covers:
• Residential and industrial cleaning services presented separately
• A quick quote request
• A clean, fast design that works on any phone"""),
"megaearn-agencies": dict(
    summary="A members' platform with M-Pesa STK push activation, a wallet with withdrawal approvals, referral links, a leaderboard and a full staff admin panel.",
    description="""MegaEarn Agencies Kenya is a members' platform. Visitors register, activate their account with an M-Pesa STK push prompt, and then manage everything from a personal dashboard, while a separate staff panel gives the operators full control behind the scenes.

What we built
• M-Pesa payments: STK push for both Till Number and Paybill setups, automatic confirmation, and a manual confirmation-code fallback that staff can approve
• Wallet: a ledger for every credit and debit, deposits, and a withdrawal workflow where staff mark requests as paid or reject them with an automatic refund
• Member area: registration and login, referral links, profile, notifications, leaderboard and a help centre
• Staff admin panel: members, payments, withdrawals, content, announcements, scheduled jobs and a settings screen where the payment keys are entered and the connection can be tested
• Security and reliability: rate limiting on sensitive actions, safe handling of repeated payment callbacks, and automated tests covering payments, the wallet ledger, withdrawals and the admin panel
• Handover: environment-based configuration and a written admin manual"""),
"imax-technologies": dict(
    summary="A product and quote website for IMAX Technologies, a Nairobi security company: CCTV systems, solar solutions, networking and smart security, with Dahua and Hyxipower ranges.",
    description="""IMAX Technologies installs CCTV systems, solar solutions, networking and smart security across Kenya. We built the website that shows what they sell and brings in quote requests.

What it covers:
• A product catalogue organised by system type
• Dedicated brand ranges, including Dahua and Hyxipower
• Quote requests that go straight to the sales team
• Clear service pages for installations across Kenya

Customers can compare options and ask for a quote in minutes, from any device."""),
"verrifix": dict(
    summary="An AI-powered relationship status search tool that uses WhatsApp numbers to check relationship status, with free partner registration backed by photo proof.",
    description="""Verrifix is an AI-powered relationship status search tool. Users enter a WhatsApp number to check relationship status, and can also register their own partner for free, with photo proof, to protect their relationship.

What it covers:
• Search by WhatsApp number
• Free partner registration with photo proof
• A simple, mobile-first experience built for quick checks

We built it to make the search quick and simple."""),
}


def apply(apps, schema_editor):
    P = apps.get_model("Home", "PortfolioProject")
    for slug, f in COPY.items():
        P.objects.filter(slug=slug).update(**f)
    P.objects.all().update(technologies="")


class Migration(migrations.Migration):
    dependencies = [("Home", "0022_real_google_profile")]
    operations = [migrations.RunPython(apply, migrations.RunPython.noop)]
