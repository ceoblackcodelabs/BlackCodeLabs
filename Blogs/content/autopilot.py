"""Flagship pitch articles, one per industry: the AI ERP with lead pipeline, Competitor Watch and Autopilot.

Written so the team can share one link with a prospect before or after a pitch, and use the discovery
questions in the meeting itself.
"""
from Home.niches import NICHE_BY_SLUG

from .kit import cta, hub, ul


def ol(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def table(head, *rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def p(*xs):
    return "".join(f"<p>{x}</p>" for x in xs)


def h2(x):
    return f"<h2>{x}</h2>"


def h3(x):
    return f"<h3>{x}</h3>"


D = {
    "tourism": dict(
        slug="tourism-ai-erp-autopilot",
        title="The AI ERP for Tour Operators: Leads, Itineraries, Competitor Watch and a Business That Runs on Autopilot",
        excerpt="One system that captures every traveller enquiry, follows up on WhatsApp, builds custom itineraries, "
                "sends quotes and invoices, collects payment by M-Pesa STK push and watches your competitors, so your "
                "tour company runs on autopilot.",
        who="tour operators, safari companies, DMCs and travel agencies",
        hook=["A traveller in Germany messages three Kenyan safari companies on a Sunday evening asking for a 7-day "
              "Maasai Mara and Diani package. The first company replies on Tuesday with a PDF. The second never replies. "
              "The third replies in two minutes with a tailored itinerary, a price in euros and a link to pay a deposit. "
              "Guess who gets the booking.",
              "That third company is not bigger. It simply runs on a system that never sleeps. This article explains "
              "exactly what that system does, feature by feature, and what it would look like in your tour company."],
        pains=["Enquiries arrive on WhatsApp, Instagram, email, website forms and booking platforms, and some are never answered.",
               "Itineraries are rebuilt from scratch in Word for every client, taking hours.",
               "Quotes go out and nobody follows up, so travellers drift to faster competitors.",
               "Deposits and balances are chased manually, and M-Pesa payments are matched by hand.",
               "Supplier bookings for lodges, vehicles, guides and flights live in emails and phone calls.",
               "You have no idea how competitors are pricing, what packages they just launched or how fast they reply."],
        stages=["New enquiry", "Qualified", "Itinerary sent", "Quote sent", "Deposit paid", "Fully paid", "Travelled", "Lost"],
        cw=["New packages, prices and special offers on competitor websites, detected within hours of publishing.",
            "Changes to competitor itineraries, inclusions and seasonal rates.",
            "Their posting frequency, content themes and engagement on Instagram, Facebook and TikTok.",
            "New reviews on Google and TripAdvisor, and what travellers praise or complain about.",
            "How fast they reply to a test enquiry, measured from your own mystery enquiry, so you know your speed advantage.",
            "Booking signals visible publicly, such as “sold out” dates or limited availability banners."],
        sources=["Your website forms and live chat.", "WhatsApp Business and Instagram DMs from people who contact you.",
                 "Booking platforms and OTAs that send enquiry emails.", "Past travellers due for a repeat trip or referral.",
                 "Public business listings for B2B partners such as travel agents, corporate travel desks and event planners."],
        auto=["A traveller asks about a 5-day Mara and Amboseli safari on WhatsApp at 11 p.m.",
              "Autopilot replies instantly, asks the key questions (dates, group size, budget, lodge level) and scores the lead hot.",
              "It builds a custom itinerary from your package library and current lodge rates, and sends it with a quote.",
              "It moves the lead to <em>Quote sent</em> and schedules polite follow-ups if there is no reply.",
              "When the traveller says yes, it creates the booking and invoice and sends an M-Pesa STK push or a card payment link for the deposit.",
              "The moment payment lands, the booking moves to <em>Deposit paid</em>, supplier requests go out to lodges and transport, and you get an alert: “New booking: KES 486,000, deposit received.”",
              "Before travel, it sends balance reminders, the final itinerary, driver details and a packing list. After travel, it asks for a review."],
        ops=["<strong>Custom itinerary builder</strong>: day-by-day plans from your library of parks, lodges, activities and transfers, editable in seconds, exported as beautiful PDFs.",
             "<strong>Live pricing</strong>: seasonal rates, park fees, vehicle costs and margins calculated automatically, in KES, USD or EUR.",
             "<strong>Bookings and allocations</strong>: vehicles, drivers and guides assigned without double-booking.",
             "<strong>Supplier management</strong>: availability requests and confirmations to lodges, airlines and transport partners, with reminders.",
             "<strong>Shortage alerts</strong>: low allocations, unconfirmed rooms or expiring holds flagged before they become problems.",
             "<strong>Invoices, receipts and eTIMS</strong>: generated automatically and matched to payments.",
             "<strong>Traveller portal</strong>: itinerary, documents, payments and updates in one link."],
        day=["<strong>6:30 a.m.</strong> You open the dashboard: 14 new enquiries overnight, 5 marked hot, 2 deposits received while you slept.",
             "<strong>9:00 a.m.</strong> Competitor Watch flags that a rival dropped its Mara price by 12% for June. You decide whether to respond.",
             "<strong>11:00 a.m.</strong> A group of 8 confirms. The system has already sent the invoice and an STK push; the lodge confirmation is pending and you get a reminder.",
             "<strong>4:00 p.m.</strong> Autopilot follows up with 23 quotes sent last week. Three ask for changes; the itinerary is updated and resent in minutes.",
             "<strong>8:00 p.m.</strong> You get one message: “Today: 4 new bookings, KES 1.9M in deposits, 2 suppliers still to confirm.”"],
        metrics=["Response time to new enquiries", "Enquiry-to-booking conversion by source and market",
                 "Quotes awaiting follow-up", "Deposits and balances outstanding", "Revenue by package and season",
                 "Supplier confirmation status"],
        dq={"Your enquiries": ["Where do most of your enquiries come from today: website, WhatsApp, Instagram, OTAs, agents?",
                               "How many enquiries do you receive in a typical month, and how many become bookings?",
                               "How quickly do you usually reply, including at night and on weekends?",
                               "Who answers enquiries, and what happens when they are busy or off?"],
            "Your sales process": ["How long does it take to build and send a custom itinerary and quote?",
                                   "How do you follow up on quotes that get no reply?",
                                   "What are the most common reasons travellers do not book with you?"],
            "Operations and payments": ["How do you book lodges, vehicles and guides today, and where are confirmations kept?",
                                        "How do clients pay deposits and balances, and how are payments matched to bookings?",
                                        "Have you ever double-booked a vehicle or lost a room hold?"],
            "Competition and growth": ["Who are your main competitors, and how do you track what they offer?",
                                       "Which markets do you want to grow: local, regional, Europe, US?",
                                       "If you doubled bookings next season, what would break first?"],
            "Decision": ["What would success look like six months after launch?",
                         "Who else needs to be involved in deciding, and what is your timeline?"]}),

    "real-estate": dict(
        slug="real-estate-ai-erp-autopilot",
        title="The AI ERP for Real Estate: Lead Pipeline, Competitor Watch and an Agency That Runs on Autopilot",
        excerpt="One system for agencies and developers: capture every buyer and tenant enquiry, follow up automatically, "
                "book viewings, collect reservation fees by M-Pesa STK push, manage listings and tenants, and watch "
                "competing agencies and developments.",
        who="real estate agencies, developers and property managers",
        hook=["A diaspora buyer in Dubai sees your off-plan project on Instagram and sends a DM at 1 a.m. Kenyan time. "
              "By morning, two other developers have already replied with floor plans, payment plans and a video tour. "
              "Your agent sees the message at 10 a.m. The buyer has already booked a virtual viewing elsewhere.",
              "Property is a high-value, slow-decision purchase. The agencies that win are the ones that respond instantly, "
              "follow up patiently for months and never lose track of a buyer. That is exactly what an AI ERP on autopilot does."],
        pains=["Leads come from portals, social media, WhatsApp, calls and walk-ins, and many are never logged.",
               "Agents keep buyers in their personal phones; when they leave, the leads leave too.",
               "Viewings are arranged by phone with no reminders, so no-shows are common.",
               "Buyers go cold during long decision cycles because follow-up stops after a week.",
               "Reservation fees, deposits, instalments and rent are tracked in spreadsheets.",
               "You do not know what competing developments are pricing or launching until clients tell you."],
        stages=["New lead", "Qualified", "Viewing booked", "Viewed", "Offer", "Reservation paid", "Sale agreement", "Completed", "Lost"],
        cw=["New listings and price changes on competing agency websites and property portals.",
            "New developments launched nearby, with prices, payment plans and unit types.",
            "Units marked sold or reserved, showing how fast competitors are selling.",
            "Social media campaigns, video tours and ads competitors are running.",
            "Reviews and complaints about competing developers.",
            "Response time to a test enquiry, so you know how you compare."],
        sources=["Portal enquiries, website forms and landing pages.", "WhatsApp, Instagram and Facebook messages from interested buyers and tenants.",
                 "Past clients and tenants who may buy, upgrade or refer.", "Diaspora buyer campaigns and webinars.",
                 "Public listings of landlords and property owners for management mandates, contacted through permitted channels."],
        auto=["A buyer asks about 2-bedroom units in your Kilimani project on WhatsApp.",
              "Autopilot replies instantly with prices, payment plans, floor plans and a video tour, and asks about budget, timeline and financing.",
              "It scores the lead, assigns it to the right agent and offers viewing slots from the agent's calendar.",
              "It sends viewing reminders and directions, and logs feedback after the viewing.",
              "It follows up over weeks and months with new units, price changes and progress photos, without being pushy.",
              "When the buyer is ready, it sends the reservation form and an M-Pesa STK push for the reservation fee.",
              "Payment lands, the unit is marked reserved, the sale agreement process starts and you get an alert."],
        ops=["<strong>Listings and units</strong>: availability, prices, floor plans and status in one place, synced to your website.",
             "<strong>Payment plans and instalments</strong>: schedules, reminders, receipts and statements for buyers.",
             "<strong>Tenant and rent management</strong>: rent invoices, M-Pesa collection, arrears alerts and maintenance requests.",
             "<strong>Agent performance and commissions</strong>: leads, viewings, sales and commissions calculated automatically.",
             "<strong>Construction progress updates</strong>: photos and milestones sent to off-plan buyers.",
             "<strong>Documents</strong>: offer letters, reservation forms and agreements generated from templates."],
        day=["<strong>7:00 a.m.</strong> Dashboard: 22 new leads overnight, 6 hot, 3 viewings booked automatically for today.",
             "<strong>10:00 a.m.</strong> Competitor Watch: a nearby development launched with a lower deposit. You adjust your campaign messaging.",
             "<strong>1:00 p.m.</strong> A diaspora buyer pays a reservation fee via STK push; the unit is marked reserved and the agreement process begins.",
             "<strong>5:00 p.m.</strong> Autopilot sends rent reminders to 40 tenants and follows up with 15 buyers who viewed last week.",
             "<strong>8:00 p.m.</strong> Summary: 1 sale reserved, 9 viewings completed, KES 2.4M rent collected."],
        metrics=["Leads by source and cost per lead", "Lead-to-viewing and viewing-to-sale conversion",
                 "Units available, reserved and sold", "Instalments and rent arrears", "Agent performance",
                 "Average days to sell"],
        dq={"Your leads": ["Where do your buyer and tenant leads come from today?",
                           "How many leads do you get monthly, and how many become sales or tenancies?",
                           "How fast do agents respond, and how is follow-up tracked?",
                           "What happens to an agent's leads when they leave?"],
            "Sales process": ["How are viewings booked and confirmed?",
                              "How long is your typical sales cycle?",
                              "Why do most buyers not proceed?"],
            "Operations and payments": ["How do you track instalments, deposits and rent?",
                                        "How are agents' commissions calculated?",
                                        "How do you share construction progress with off-plan buyers?"],
            "Competition and growth": ["Which agencies or developments do you compete with most?",
                                       "How important are diaspora buyers to you?",
                                       "What growth target do you have for the next year?"],
            "Decision": ["What would success look like in six months?",
                         "Who will be involved in the decision, and what is the timeline?"]}),

    "car-dealers": dict(
        slug="car-dealer-ai-erp-autopilot",
        title="The AI ERP for Car Dealers: Lead Pipeline, Competitor Watch and a Yard That Sells on Autopilot",
        excerpt="One system for dealerships: every buyer enquiry captured and followed up, test drives booked, financing "
                "tracked, deposits collected by M-Pesa STK push, stock managed and competing yards' prices watched daily.",
        who="car dealerships, importers and used car yards",
        hook=["A buyer sends “Is the 2017 Prado still available?” to five dealers on a Saturday afternoon. Two reply on "
              "Monday. One replies within a minute with photos, the price, financing options and a test drive slot for "
              "Sunday. That dealer sells the car.",
              "Car buyers move fast and compare widely. The dealers who win respond instantly, follow up consistently and "
              "know their market. An AI ERP on autopilot does all three."],
        pains=["Enquiries arrive from social media, marketplaces, WhatsApp and calls, and many are lost.",
               "Salespeople keep buyers in their phones, with no shared record.",
               "Test drives are not tracked, and buyers who viewed are not followed up.",
               "Financing and import progress are hard to track and communicate.",
               "Stock ages on the yard because pricing decisions are based on guesswork.",
               "You do not know what competing yards charge for similar cars."],
        stages=["New enquiry", "Qualified", "Test drive booked", "Test drive done", "Financing", "Deposit paid", "Delivered", "Lost"],
        cw=["Prices and new stock on competing dealer websites and marketplaces.",
            "Price drops on similar models, so you can reprice confidently.",
            "Cars marked sold, showing what is moving in the market.",
            "Promotions and financing offers competitors advertise.",
            "Reviews and complaints about competing dealers.",
            "Response time to test enquiries."],
        sources=["Marketplace and website enquiries.", "WhatsApp, Instagram, Facebook and TikTok messages from interested buyers.",
                 "Past buyers due for an upgrade or service.", "Trade-in requests.",
                 "Public listings of fleet operators and companies for fleet sales, contacted through permitted channels."],
        auto=["A buyer asks about a Toyota Prado on Instagram.",
              "Autopilot replies with photos, mileage, price and financing options, and asks about budget and trade-in.",
              "It offers test drive slots and sends reminders.",
              "After the test drive, it follows up and suggests similar cars if needed.",
              "When the buyer commits, it sends the sale agreement and an M-Pesa STK push for the deposit.",
              "Payment lands, the car is marked reserved, financing paperwork is tracked and you get an alert.",
              "After delivery, it schedules service reminders and asks for a review."],
        ops=["<strong>Stock management</strong>: photos, specs, cost, price and days on yard for every car.",
             "<strong>Import tracking</strong>: shipping, clearing and registration status shared with buyers.",
             "<strong>Financing pipeline</strong>: applications, documents and bank approvals tracked.",
             "<strong>Pricing insights</strong>: market comparisons from Competitor Watch to reprice aging stock.",
             "<strong>Sales commissions</strong>: calculated automatically.",
             "<strong>After-sales</strong>: service reminders and loyalty offers."],
        day=["<strong>8:00 a.m.</strong> Dashboard: 18 new enquiries, 7 hot, 4 test drives booked.",
             "<strong>10:30 a.m.</strong> Competitor Watch: a rival listed a similar Harrier for KES 150,000 less. You review pricing.",
             "<strong>1:00 p.m.</strong> A buyer pays a deposit via STK push; the car is reserved.",
             "<strong>4:00 p.m.</strong> Autopilot follows up with buyers who test drove last week.",
             "<strong>7:00 p.m.</strong> Summary: 2 cars sold, KES 1.2M in deposits, 3 cars over 60 days on yard."],
        metrics=["Response time", "Enquiry-to-test-drive and test-drive-to-sale conversion", "Days on yard by car",
                 "Gross profit per car", "Financing approvals pending", "Salesperson performance"],
        dq={"Your leads": ["Where do your buyer enquiries come from?", "How many enquiries do you get per month, and how many become sales?",
                           "How quickly do salespeople respond?", "How do you follow up after test drives?"],
            "Stock and pricing": ["How do you decide when to reduce prices?", "What is your average days on yard?",
                                  "How do you track imports and clearing?"],
            "Payments and financing": ["How do buyers pay deposits?", "How do you track financing applications?"],
            "Competition and growth": ["Which dealers do you compete with most?", "Do you want to grow fleet or corporate sales?"],
            "Decision": ["What would success look like in six months?", "Who will be involved in the decision?"]}),

    "insurance": dict(
        slug="insurance-ai-erp-autopilot",
        title="The AI ERP for Insurance Agencies: Quotes, Renewals, Competitor Watch and Sales on Autopilot",
        excerpt="One system for agencies and brokers: every quote request captured and followed up, comparisons across "
                "underwriters, premiums collected by M-Pesa STK push, renewals automated and competitor offers watched.",
        who="insurance agencies, brokers and bancassurance teams",
        hook=["A client's motor cover expires on Friday. On Monday, they receive a renewal reminder from another agency, "
              "with a better quote and a payment prompt. You only notice the policy lapsed a week later.",
              "Insurance is won on speed, trust and follow-up, and lost at renewal. An AI ERP on autopilot never forgets a "
              "renewal, never leaves a quote request waiting and keeps your clients close."],
        pains=["Quote requests arrive from many channels and wait hours or days.",
               "Agents compare underwriters manually in spreadsheets.",
               "Renewals are missed, and clients switch without warning.",
               "Premium payments and instalments are matched manually.",
               "Claims status updates take many calls.",
               "You do not know what competitors are offering until clients tell you."],
        stages=["New request", "Qualified", "Quotes compared", "Quote sent", "Accepted", "Paid", "Policy issued", "Renewal due", "Lost"],
        cw=["New products and promotions on competing agency websites.", "Price messaging and offers in ads and social media.",
            "Reviews and complaints about competitors' service.", "Content and campaigns they run around renewals.",
            "Response time to test quote requests.", "Partnerships they announce."],
        sources=["Website and landing page quote forms.", "WhatsApp, Facebook and Instagram messages.",
                 "Existing clients for cross-selling (motor to medical, home, life).", "Renewals coming due.",
                 "Public business listings for SME and group cover, contacted through permitted channels."],
        auto=["A client requests motor insurance on WhatsApp.",
              "Autopilot collects vehicle details and documents, and asks about cover preferences.",
              "It prepares comparisons across your underwriters and sends a clear quote.",
              "It follows up and answers common questions.",
              "When the client accepts, it sends an M-Pesa STK push for the premium.",
              "Payment lands, the policy process starts and you get an alert.",
              "Months later, it starts renewal reminders automatically before expiry."],
        ops=["<strong>Policy register</strong>: all policies, underwriters, premiums and expiry dates.",
             "<strong>Renewals engine</strong>: reminders and renewal quotes before expiry.",
             "<strong>Claims tracking</strong>: status updates for clients.",
             "<strong>Commission tracking</strong> by underwriter and agent.",
             "<strong>Documents</strong>: secure storage of logbooks, IDs and policies.",
             "<strong>Compliance</strong>: consent, data protection and audit trails."],
        day=["<strong>8:00 a.m.</strong> Dashboard: 31 quote requests, 12 hot, 45 renewals due this month.",
             "<strong>10:00 a.m.</strong> Competitor Watch: a rival launched a family medical promotion.",
             "<strong>12:00 p.m.</strong> Autopilot collected premiums for 6 renewals via STK push.",
             "<strong>3:00 p.m.</strong> A corporate group cover request is assigned to a senior broker.",
             "<strong>7:00 p.m.</strong> Summary: 18 policies sold, KES 2.1M in premiums, 4 claims updated."],
        metrics=["Quote response time", "Quote-to-policy conversion", "Renewal retention rate", "Premiums collected",
                 "Commission by underwriter", "Claims turnaround"],
        dq={"Your leads": ["Where do quote requests come from?", "How long does it take to send a quote?",
                           "How many quotes become policies?"],
            "Renewals and retention": ["How do you track renewals today?", "What share of clients renew with you?"],
            "Operations": ["How do you compare underwriters?", "How are premiums and instalments collected?",
                           "How do clients get claims updates?"],
            "Competition and growth": ["Which agencies compete with you most?", "Which products do you want to grow?"],
            "Decision": ["What would success look like?", "Who else is involved in the decision?"]}),

    "schools": dict(
        slug="school-ai-erp-autopilot",
        title="The AI ERP for Schools: Admissions Pipeline, Competitor Watch, Fees and a School Office on Autopilot",
        excerpt="One system for schools and colleges: every admission enquiry followed up, visits booked, applications "
                "tracked, fees collected by M-Pesa STK push, parents updated and competing schools watched.",
        who="schools, colleges and training centres",
        hook=["A parent researching schools sends enquiries to four schools in January. One sends a warm reply within "
              "minutes, invites them to a school tour and follows up after the visit. That school gets the admission.",
              "Admissions are a sales process, and fee collection is a finance process. An AI ERP on autopilot runs both, "
              "so your team can focus on teaching and parents."],
        pains=["Admission enquiries arrive by phone, WhatsApp and social media and are not tracked.",
               "Families who visited are not followed up.",
               "Fee balances are chased by phone, and M-Pesa payments are matched manually.",
               "Parents call the office for information that could be sent automatically.",
               "Communication is scattered across WhatsApp groups.",
               "You do not know what competing schools charge or promote."],
        stages=["Enquiry", "Visit booked", "Visited", "Applied", "Assessed", "Offered", "Fees paid", "Enrolled", "Lost"],
        cw=["Fees, programmes and admission dates published by competing schools.", "Open days and campaigns they promote.",
            "Results and achievements they publicise.", "Reviews and parent feedback online.",
            "Social media activity.", "Response time to test enquiries."],
        sources=["Website and admission forms.", "WhatsApp and social media enquiries.", "Referrals from current parents.",
                 "Open day registrations.", "Past enquiries from previous intakes."],
        auto=["A parent asks about Grade 4 admission on WhatsApp.",
              "Autopilot replies with fees, curriculum and available dates, and offers tour slots.",
              "It sends reminders and follows up after the visit.",
              "It sends the application form and tracks documents.",
              "When an offer is accepted, it sends an M-Pesa STK push for the admission fee.",
              "Payment lands, enrolment starts and the admissions office is alerted.",
              "Each term, it sends fee reminders and statements automatically."],
        ops=["<strong>Student records</strong>: classes, guardians and documents.", "<strong>Fees</strong>: invoices, M-Pesa reconciliation, statements and arrears alerts.",
             "<strong>Parent communication</strong>: announcements, reports and reminders.", "<strong>Attendance</strong> and staff management.",
             "<strong>Transport and boarding</strong> where relevant.", "<strong>Reports</strong> for management and boards."],
        day=["<strong>7:30 a.m.</strong> Dashboard: 12 admission enquiries, 5 tours booked, KES 640,000 in fees overnight.",
             "<strong>10:00 a.m.</strong> Competitor Watch: a nearby school announced an open day.",
             "<strong>1:00 p.m.</strong> An admission fee paid via STK push; enrolment begins.",
             "<strong>3:00 p.m.</strong> Autopilot sends fee reminders to parents with balances.",
             "<strong>6:00 p.m.</strong> Summary: 3 new admissions, KES 1.3M in fees, 2 parent issues to follow up."],
        metrics=["Enquiry-to-enrolment conversion", "Admissions by source", "Fee collection rate", "Arrears by class",
                 "Parent response times", "Capacity per class"],
        dq={"Admissions": ["How do parents find you?", "How many enquiries become enrolments?", "How are tours booked and followed up?"],
            "Fees": ["How are fees collected and reconciled?", "What is your typical fee collection rate?"],
            "Communication": ["How do you communicate with parents?", "Which questions take most of the office's time?"],
            "Competition and growth": ["Which schools compete with you?", "Which classes have space to fill?"],
            "Decision": ["What would success look like?", "Who makes the final decision?"]}),

    "logistics": dict(
        slug="logistics-ai-erp-autopilot",
        title="The AI ERP for Logistics Companies: Quotes, Dispatch, Competitor Watch and Operations on Autopilot",
        excerpt="One system for logistics, transport and courier companies: quote requests answered instantly, jobs "
                "booked and dispatched, customers updated, payments collected by M-Pesa STK push and competitors watched.",
        who="logistics, transport, moving and courier companies",
        hook=["A business needs a truck from Mombasa to Nairobi tomorrow and messages four transporters. The first to reply "
              "with a clear price and booking link gets the job, and often the next ten.",
              "Logistics is a race against time. An AI ERP on autopilot quotes instantly, books jobs, updates customers and "
              "collects payment while your team focuses on moving goods."],
        pains=["Quote requests wait while staff calculate prices.", "Customers call repeatedly to ask where their goods are.",
               "Dispatch is managed on WhatsApp and paper.", "Proof of delivery is lost or delayed.",
               "Payments and credit accounts are chased manually.", "Competitor rates are unknown."],
        stages=["Quote request", "Quoted", "Booked", "Dispatched", "In transit", "Delivered", "Paid", "Lost"],
        cw=["Rates and services published by competitors.", "New routes and services launched.", "Promotions and corporate offers.",
            "Reviews and complaints.", "Social media activity.", "Response time to test quote requests."],
        sources=["Website and booking forms.", "WhatsApp and social media enquiries.", "Existing corporate customers.",
                 "Public business listings of importers, manufacturers and distributors, contacted through permitted channels.",
                 "Repeat customers due for their next shipment."],
        auto=["A customer requests a quote on WhatsApp.", "Autopilot asks for pickup, destination, size and date, and calculates the price.",
              "It sends the quote and booking link.", "When accepted, it sends an M-Pesa STK push or invoice.",
              "It creates the job, assigns a driver and vehicle, and notifies the customer.",
              "Customers receive tracking updates and proof of delivery.", "Overdue accounts receive reminders."],
        ops=["<strong>Dispatch board</strong>: jobs, drivers and vehicles.", "<strong>Live tracking</strong> and customer notifications.",
             "<strong>Proof of delivery</strong> with photos and signatures.", "<strong>Fleet management</strong>: fuel, maintenance and documents.",
             "<strong>Corporate accounts</strong> with credit limits and statements.", "<strong>Pricing engine</strong> by route, weight and vehicle."],
        day=["<strong>6:00 a.m.</strong> Dashboard: 27 jobs today, 3 unassigned, 11 new quote requests.",
             "<strong>9:00 a.m.</strong> Competitor Watch: a rival launched a Nairobi–Kisumu express service.",
             "<strong>12:00 p.m.</strong> Autopilot books 6 jobs and collects payments.",
             "<strong>3:00 p.m.</strong> Delivery confirmations sent automatically with photos.",
             "<strong>7:00 p.m.</strong> Summary: 31 deliveries, KES 870,000 collected, 2 vehicles due for service."],
        metrics=["Quote response time", "Quote-to-booking conversion", "On-time delivery rate", "Vehicle utilisation",
                 "Receivables", "Revenue by route"],
        dq={"Your leads": ["How do customers request quotes?", "How long does quoting take?", "How many quotes become jobs?"],
            "Operations": ["How do you dispatch jobs?", "How do customers track deliveries?", "How is proof of delivery captured?"],
            "Payments": ["How do customers pay?", "How are credit accounts managed?"],
            "Competition and growth": ["Who are your main competitors?", "Which routes do you want to grow?"],
            "Decision": ["What would success look like?", "Who will decide?"]}),

    "healthcare": dict(
        slug="clinic-ai-erp-autopilot",
        title="The AI ERP for Clinics: Patient Enquiries, Appointments, Competitor Watch and a Front Desk on Autopilot",
        excerpt="One system for clinics, hospitals and pharmacies: patient enquiries answered, appointments booked and "
                "reminded, payments collected by M-Pesa STK push, follow-ups automated and nearby providers watched.",
        who="clinics, hospitals, dental practices and pharmacies",
        hook=["A patient searching for a dentist on Sunday sends enquiries to three clinics. One replies instantly with "
              "available slots and books them for Monday morning. That clinic gains a patient, and often a whole family.",
              "Clinics lose patients through slow responses, missed follow-ups and no-shows. An AI ERP on autopilot handles "
              "the front desk work, while your team focuses on care."],
        pains=["Phone lines are busy and messages go unanswered.", "No-shows waste appointment slots.",
               "Patients are not followed up after treatment.", "Payments and insurance claims are tracked manually.",
               "Stock of medicines and consumables runs out unexpectedly.", "You do not know what nearby clinics offer."],
        stages=["Enquiry", "Booked", "Reminded", "Attended", "Follow-up due", "Returning patient", "Lost"],
        cw=["Services and prices published by nearby clinics.", "Promotions such as screenings and packages.",
            "Google reviews and ratings.", "Opening hours and new services.", "Social media activity.", "Response time to enquiries."],
        sources=["Website booking forms.", "WhatsApp and social media enquiries.", "Returning patients due for check-ups.",
                 "Corporate wellness partners.", "Referrals."],
        auto=["A patient asks about a dental cleaning on WhatsApp.", "Autopilot shares available slots and prices, and books the appointment.",
              "It sends reminders and directions.", "It collects a deposit or payment via M-Pesa STK push where appropriate.",
              "After the visit, it sends care instructions and books follow-ups.", "It reminds patients of check-ups and refills.",
              "The clinic manager receives daily summaries. Medical questions always go to clinicians."],
        ops=["<strong>Appointments</strong> across doctors and rooms.", "<strong>Patient records</strong> with strict access controls.",
             "<strong>Billing</strong>: M-Pesa, cash, cards and insurance.", "<strong>Pharmacy and stock</strong> with low-stock alerts.",
             "<strong>Follow-up programmes</strong> for chronic care.", "<strong>Compliance</strong> with health data protection rules."],
        day=["<strong>7:00 a.m.</strong> Dashboard: 34 appointments, 5 new bookings overnight.",
             "<strong>9:00 a.m.</strong> Competitor Watch: a nearby clinic launched a screening package.",
             "<strong>12:00 p.m.</strong> Autopilot fills cancelled slots from the waiting list.",
             "<strong>3:00 p.m.</strong> Low-stock alert for a common medication; a supplier request is prepared.",
             "<strong>7:00 p.m.</strong> Summary: 41 patients seen, KES 520,000 collected, 12 follow-ups scheduled."],
        metrics=["Response time", "No-show rate", "Returning patient rate", "Revenue by service", "Insurance claims pending",
                 "Stock levels"],
        dq={"Patients": ["How do patients book today?", "How many enquiries go unanswered?", "What is your no-show rate?"],
            "Operations": ["How do you manage records and billing?", "How do you manage stock?"],
            "Follow-up": ["How do you remind patients about follow-ups?"],
            "Competition and growth": ["Which providers compete with you?", "Which services do you want to grow?"],
            "Decision": ["What would success look like?", "Who will make the decision?"]}),

    "retail": dict(
        slug="retail-ai-erp-autopilot",
        title="The AI ERP for Retail: Orders, Stock, Competitor Watch and a Shop That Sells on Autopilot",
        excerpt="One system for shops, supermarkets and online stores: every WhatsApp and social order captured, stock "
                "synced, payments collected by M-Pesa STK push, deliveries tracked and competitor prices watched.",
        who="shops, supermarkets, wholesalers and online stores",
        hook=["A customer sees your post on TikTok and sends “How much?” on WhatsApp. Another shop replies faster with a "
              "price, delivery fee and payment prompt. The sale is gone in minutes.",
              "Retail today happens in chats as much as on shelves. An AI ERP on autopilot answers every enquiry, takes "
              "orders, collects payment and keeps your stock right."],
        pains=["Orders arrive in chats and comments, and some are missed.", "Stock levels are wrong across shop and online channels.",
               "Payments are confirmed manually from M-Pesa messages.", "Deliveries are coordinated by phone.",
               "Customers are not followed up for repeat purchases.", "Competitor prices are unknown."],
        stages=["Enquiry", "Quoted", "Order placed", "Paid", "Dispatched", "Delivered", "Repeat customer", "Lost"],
        cw=["Prices of key products at competing shops and online stores.", "Promotions and discount campaigns.",
            "New products launched.", "Reviews and complaints.", "Social media and TikTok activity.", "Out-of-stock signals."],
        sources=["WhatsApp, Instagram, TikTok and Facebook messages.", "Website and online store.", "Existing customers for repeat purchases.",
                 "Loyalty programme members.", "Wholesale buyers from public business listings, contacted through permitted channels."],
        auto=["A customer asks for a product price on WhatsApp.", "Autopilot replies with price, availability, photos and delivery options.",
              "It creates the order and sends an M-Pesa STK push.", "Payment lands, stock updates, and the order goes to dispatch.",
              "The customer receives delivery updates.", "Low stock triggers supplier reorder suggestions.",
              "Weeks later, it suggests a repeat purchase or new arrivals."],
        ops=["<strong>Inventory</strong> across branches and online.", "<strong>POS integration</strong>.",
             "<strong>Order management</strong> from all channels.", "<strong>Delivery tracking</strong>.",
             "<strong>Supplier and purchase orders</strong>.", "<strong>Loyalty and promotions</strong>."],
        day=["<strong>8:00 a.m.</strong> Dashboard: 57 orders overnight, 49 paid.",
             "<strong>10:00 a.m.</strong> Competitor Watch: a competitor cut prices on a top-selling product.",
             "<strong>1:00 p.m.</strong> Low stock alert; purchase order sent to supplier.",
             "<strong>4:00 p.m.</strong> Autopilot sends restock notifications to waiting customers.",
             "<strong>8:00 p.m.</strong> Summary: 132 orders, KES 780,000 revenue, 3 items to reorder."],
        metrics=["Response time", "Chat-to-order conversion", "Sales by product and channel", "Stock turnover",
                 "Repeat purchase rate", "Delivery times"],
        dq={"Orders": ["Where do most orders come from?", "How many chats become orders?", "How do you confirm payments?"],
            "Stock": ["How do you track stock across channels?", "How often do you run out of best-sellers?"],
            "Customers": ["How do you encourage repeat purchases?"],
            "Competition and growth": ["Who are your competitors?", "Which channels do you want to grow?"],
            "Decision": ["What would success look like?", "Who will decide?"]}),

    "law-firms": dict(
        slug="law-firm-ai-erp-autopilot",
        title="The AI ERP for Law Firms: Client Intake, Matters, Competitor Watch and a Practice on Autopilot",
        excerpt="One secure system for law firms: every enquiry answered and qualified, consultations booked, matters and "
                "court dates tracked, fees collected by M-Pesa STK push and peer firms' public activity watched.",
        who="law firms and advocates",
        hook=["A client facing an urgent land dispute contacts three firms on Friday evening. One responds immediately, "
              "collects the key facts and books a consultation for Monday. That firm gets the instruction.",
              "Law firms win clients through responsiveness and organisation. An AI ERP on autopilot handles intake, "
              "scheduling and fee follow-up, always within professional rules and never giving legal advice."],
        pains=["Enquiries wait until advocates are available.", "Intake information is incomplete.",
               "Court dates live in personal diaries.", "Billable time and fee notes are tracked inconsistently.",
               "Fee collection is slow.", "You do not track what peer firms publish and promote."],
        stages=["Enquiry", "Intake complete", "Conflict check", "Consultation booked", "Instructed", "Active matter", "Closed", "Not proceeding"],
        cw=["Practice areas and services peer firms promote.", "Articles and legal updates they publish.",
            "Events and webinars.", "Reviews and public feedback.", "Social media and LinkedIn activity.", "Response time to enquiries."],
        sources=["Website and consultation forms.", "WhatsApp, email and LinkedIn messages.", "Past clients with new needs.",
                 "Referrals from other professionals.", "Business clients identified through public sources, contacted within LSK rules."],
        auto=["A prospective client sends an enquiry about a land matter.", "Autopilot acknowledges it, collects key facts and documents, and flags urgency.",
              "It routes the enquiry for a conflict check.", "It books a consultation with the right advocate and sends reminders.",
              "It sends the engagement letter and an M-Pesa STK push for the consultation or deposit fee.",
              "Payment lands and the matter is opened.", "It never gives legal advice; substantive questions go to advocates."],
        ops=["<strong>Matter management</strong>.", "<strong>Court calendar</strong> with reminders.", "<strong>Time and billing</strong>.",
             "<strong>Client portal</strong> with secure document sharing.", "<strong>Trust and client accounts</strong>.",
             "<strong>Confidentiality</strong>: access by matter and full audit trails."],
        day=["<strong>8:00 a.m.</strong> Dashboard: 9 new enquiries, 3 urgent, 6 court dates this week.",
             "<strong>10:00 a.m.</strong> Competitor Watch: a peer firm published a guide on new land regulations.",
             "<strong>1:00 p.m.</strong> A consultation fee paid via STK push; matter opened.",
             "<strong>4:00 p.m.</strong> Fee reminders sent to clients with overdue notes.",
             "<strong>7:00 p.m.</strong> Summary: 2 new instructions, KES 650,000 collected."],
        metrics=["Response time", "Enquiry-to-instruction conversion", "Matters by stage", "Billable hours",
                 "Fees outstanding", "Court dates"],
        dq={"Intake": ["How do clients contact you?", "How quickly do you respond?", "How are conflict checks done?"],
            "Matters": ["How are matters and court dates tracked?"],
            "Billing": ["How is time recorded and fees collected?"],
            "Growth": ["Which practice areas do you want to grow?", "Which firms do you benchmark against?"],
            "Decision": ["What would success look like?", "Who are the decision-makers?"]}),

    "other": dict(
        slug="sme-ai-erp-autopilot",
        title="The AI ERP for Any Business: Lead Pipeline, Competitor Watch and Sales on Autopilot",
        excerpt="One system for growing businesses: capture every enquiry, follow up automatically, move deals through a "
                "visual pipeline, collect payment by M-Pesa STK push, run operations and watch competitors online.",
        who="growing businesses of every kind",
        hook=["Most businesses do not lose customers because their products are poor. They lose them because a message "
              "waited too long, a quote was never followed up or a payment was never chased.",
              "An AI ERP on autopilot fixes that. Whatever you sell, it captures every lead, follows up, collects payment "
              "and tells you exactly how your business is doing."],
        pains=["Enquiries are scattered across WhatsApp, social media, email and calls.", "Follow-ups depend on memory.",
               "Payments are matched manually.", "Operations run on spreadsheets.", "Reports take days to prepare.",
               "Competitor activity is unknown."],
        stages=["New lead", "Qualified", "Proposal sent", "Negotiation", "Won", "Paid", "Lost"],
        cw=["Competitors' website updates, prices and new offers.", "Their social media activity and campaigns.",
            "Reviews and customer complaints.", "New products or services.", "Response time to enquiries.", "Hiring and expansion signals."],
        sources=["Website forms.", "WhatsApp and social media messages.", "Past customers.", "Referrals.",
                 "Public business listings for B2B prospects, contacted through permitted channels."],
        auto=["A prospect sends an enquiry.", "Autopilot replies, qualifies and scores the lead.",
              "It sends a proposal or quote.", "It follows up automatically.", "On acceptance, it sends an invoice and an M-Pesa STK push.",
              "Payment lands and fulfilment starts.", "You receive an alert and daily summary."],
        ops=["<strong>CRM and pipeline</strong>.", "<strong>Invoicing and payments</strong>.", "<strong>Inventory or service scheduling</strong>.",
             "<strong>Staff, attendance and commissions</strong>.", "<strong>Reports and dashboards</strong>.", "<strong>Integrations</strong> with your existing tools."],
        day=["<strong>8:00 a.m.</strong> Dashboard: new leads, hot prospects and payments overnight.",
             "<strong>10:00 a.m.</strong> Competitor Watch alert on a rival's new offer.",
             "<strong>1:00 p.m.</strong> Payment received via STK push.", "<strong>4:00 p.m.</strong> Autopilot follows up with open proposals.",
             "<strong>7:00 p.m.</strong> Daily summary of sales and pipeline."],
        metrics=["Response time", "Lead conversion", "Pipeline value", "Revenue", "Outstanding payments", "Team performance"],
        dq={"Your leads": ["Where do customers come from?", "How quickly do you respond?", "How many leads become customers?"],
            "Operations": ["Which tasks take most of your team's time?", "Which systems do you use today?"],
            "Payments": ["How do customers pay, and how is payment tracked?"],
            "Competition and growth": ["Who are your competitors?", "What are your growth goals?"],
            "Decision": ["What would success look like?", "Who will make the decision?"]}),
}


def _render(niche, d):
    n = NICHE_BY_SLUG[niche]
    noun = n["noun"]
    stages = " → ".join(f"<strong>{s}</strong>" for s in d["stages"])
    dq = "".join(h3(group) + ol(*qs) for group, qs in d["dq"].items())
    wa = f"Hi BlackCodeLabs, I'd like a demo of the AI ERP with Autopilot for my {noun}."
    body = "".join([
        p(*d["hook"]),
        h2("Does this sound familiar?"), ul(*d["pains"]),
        p(f"None of these problems is about effort. Your team is busy. The problem is that work is spread across phones, "
          f"chats and spreadsheets, and nothing connects. Our AI ERP brings it into one system built for {d['who']}, with "
          f"three engines working together: <strong>Lead Management</strong>, <strong>Competitor Watch</strong> and "
          f"<strong>Autopilot</strong>."),

        h2("1. Lead management and a drag-and-drop pipeline"),
        p("Every enquiry, from every channel, lands in one place automatically: website forms, WhatsApp, Instagram, "
          "Facebook, TikTok, email and calls logged by your team. Duplicates are merged by phone number, and every lead "
          "keeps its full conversation history, so nothing depends on one person's phone."),
        p(f"Leads move through a visual pipeline built around how a {noun} actually sells:"), p(stages),
        ul("<strong>Drag and drop</strong> a lead from one stage to the next, or let Autopilot move it when something happens.",
           "<strong>AI lead scoring</strong>: hot, warm or cold, based on budget, urgency, engagement and behaviour.",
           "<strong>Assignment rules</strong> by area, product, language or round-robin.",
           "<strong>Next actions and reminders</strong> on every lead, so no lead is ever forgotten.",
           "<strong>Lost reasons</strong> recorded, so you learn why deals fail.",
           "<strong>Pipeline value</strong> by stage, owner and source, in real time."),

        h2("2. Competitor Watch: an army of AI monitors on your market"),
        p("Competitor Watch is a team of AI monitors that keeps checking your competitors' public websites and social "
          "media pages, looking for anything that changed, and turns the changes into plain-language insights for you."),
        p("What it tracks for you:"), ul(*d["cw"]),
        table(["Insight", "What you can do"],
              ["A competitor dropped prices", "Decide whether to match, bundle or highlight your value"],
              ["A competitor launched something new", "Respond with your own offer or messaging"],
              ["They reply slower than you", "Use speed as a selling point"],
              ["Their reviews mention a weakness", "Show how you solve it"],
              ["They went quiet on social media", "Increase your visibility while they are absent"]),
        p("You receive a weekly briefing and instant alerts for important changes. Competitor Watch uses publicly "
          "available information only, the same pages any customer can see."),

        h2("3. Autopilot: the AI that sells and follows up for you"),
        p("When Autopilot is switched on, the AI inside the system works your pipeline around the clock. It finds and "
          "organises prospects, replies to enquiries, starts conversations, sends proposals, follows up, moves leads "
          "between stages and prompts customers to pay. You can switch it off, limit it to certain stages or require "
          "approval for specific actions."),
        h3("Where Autopilot finds and engages leads"), ul(*d["sources"]),
        p("Conversations run on the channels your customers use: <strong>WhatsApp</strong>, <strong>Instagram</strong>, "
          "<strong>Facebook Messenger</strong>, <strong>email</strong>, <strong>SMS</strong> and, where the platform's "
          "official API allows it, <strong>TikTok</strong> and <strong>LinkedIn</strong>. Autopilot follows each "
          "platform's rules and Kenya's Data Protection Act: it messages people who contacted you, opted in or are "
          "existing customers, uses approved message templates where required, and honours opt-outs immediately. That "
          "keeps your accounts safe and your brand trusted."),
        h3(f"How Autopilot runs a sale for a {noun}"), ol(*d["auto"]),
        h3("Payments that collect themselves"),
        p("When a customer is ready to buy, Autopilot sends an <strong>M-Pesa STK push</strong> through Safaricom's Daraja "
          "API: the customer simply enters their PIN on their phone. Card and bank payment links are available too. "
          "Payments are matched to the right invoice automatically, receipts are sent and the bot tells you: "
          "<em>“New payment received. Here is what needs your attention.”</em>"),
        h3("You stay in control"),
        ul("Approve or edit proposals before they go out, or let trusted templates send automatically.",
           "Hand any conversation over to a person with one click.", "Set limits on discounts and commitments.",
           "See every message and action in an audit log."),

        cta("What if your business followed up on every lead, every time?",
            "See the AI ERP with Autopilot running on your own leads in a free 20-minute demo.", wa),

        h2(f"Built to run your {noun}, not just your sales"),
        p("Autopilot is powerful because it sits inside a full ERP. The same system runs your operations:"), ul(*d["ops"]),

        h2("A day on autopilot"), ul(*d["day"]),

        h2("The numbers you will see on your dashboard"), ul(*d["metrics"]),
        p("Every morning you know how many leads are hot, how many are waiting, how many were lost and why, how much money "
          "came in and what needs your attention. No more waiting for month-end reports."),

        h2("How we build it for you"),
        table(["Step", "What happens", "Typical time"],
              ["Discovery", "We map your sales process, channels, operations and goals", "1 week"],
              ["Configuration", "Pipeline stages, products, pricing, templates and roles set up", "1–2 weeks"],
              ["Integrations", "WhatsApp Business, social channels, M-Pesa Daraja, website, accounting", "1–2 weeks"],
              ["Data migration", "Existing leads, customers and records imported", "Days"],
              ["Training and launch", "Your team trained; Autopilot switched on gradually", "1 week"],
              ["Optimisation", "We review results and tune Autopilot with you", "Ongoing"]),
        p("Most businesses are live within four to six weeks, starting with the features that bring revenue fastest."),

        h2("Discovery questions"),
        p(f"Before we recommend anything, we ask questions. If you run a {noun}, these are the questions we will go through "
          "together. Thinking about them before our meeting helps you see where the biggest opportunities are."),
        dq,

        h2("Frequently asked questions"),
        h3("Will the AI talk to my customers without my knowledge?"),
        p("Only if you allow it. You choose what Autopilot can do automatically and what needs approval, and every "
          "message is visible in the system."),
        h3("Can it really message people on WhatsApp, Instagram and TikTok?"),
        p("Yes, through each platform's official business tools where they exist. Platforms require that businesses message "
          "people who contacted them or opted in, and we build Autopilot to follow those rules so your accounts stay safe."),
        h3("How does the M-Pesa STK push work?"),
        p("We connect your Paybill or Till number to Safaricom's Daraja API. The system sends a payment prompt to the "
          "customer's phone, they enter their PIN, and the payment is confirmed and matched automatically."),
        h3("Is Competitor Watch legal?"),
        p("Yes. It monitors publicly available websites and social media pages, the same information any visitor can see. "
          "It does not access private accounts or systems."),
        h3("What if we already use other software?"),
        p("We integrate with the tools you keep, such as accounting software, websites and booking platforms, and replace "
          "only what no longer serves you."),
        h3("How much does it cost?"),
        p("It depends on your size, channels and the modules you need. After discovery, you receive a clear proposal with "
          "fixed setup and monthly costs."),

        cta(f"Ready to run your {noun} on autopilot?",
            "Book a free demo. Bring one week of enquiries and we will show you what Autopilot would have done.", wa),
        hub(niche, n["name"]),
    ])
    return {"niche": niche, "service": "ai-erp", "slug": d["slug"], "title": d["title"], "excerpt": d["excerpt"],
            "category": "Enterprise Solutions", "read_minutes": 10, "body": body}


POSTS = [_render(niche, d) for niche, d in D.items()]
