"""Fourteen Kenya-focused commercial-intent articles (seeded by `manage.py seed_seo_batch2`).

Rules: plain HTML, no technology names, no invented statistics, internal links to live pages only.
"""
from .kit import cta

S = "/solutions/"


def _post(slug, title, category, excerpt, short, sections, faq, links, wa):
    body = [f"<p><strong>Short answer:</strong> {short}</p>"]
    for h, paras in sections:
        body.append(f"<h2>{h}</h2>")
        for p in paras:
            body.append(p if p.startswith("<") else f"<p>{p}</p>")
    body.append(cta("Want this built for your business?",
                    "Tell us what you need and get a fixed quote in KES with a clear timeline.", wa))
    body.append('<p><strong>Related:</strong> ' + " · ".join(f'<a href="{u}">{t}</a>' for u, t in links) + "</p>")
    body.append("<h2>Frequently asked questions</h2>")
    for q, a in faq:
        body.append(f"<h3>{q}</h3><p>{a}</p>")
    return dict(slug=slug, title=title, category=category, excerpt=excerpt, body="".join(body))


POSTS = [
    _post(
        "school-management-system-kenya",
        "School Management System in Kenya: What to Look For (and What It Costs)",
        "Enterprise Solutions",
        "A practical guide for Kenyan school owners and principals: the modules that matter, M-Pesa fee collection, parent communication and how to choose a system you will actually use.",
        "a good school management system in Kenya handles admissions, fee collection by M-Pesa, class and exam records, parent messaging and reports in one place, runs on any phone, and is set up around your school's own fee structure and report forms.",
        [
            ("What a school system should cover", [
                "<ul><li><strong>Admissions and student records:</strong> one profile per learner with guardians, class, medical notes and history.</li>"
                "<li><strong>Fees:</strong> fee structures per class and term, balances, receipts and arrears reports.</li>"
                "<li><strong>Academics:</strong> timetables, marks entry, report forms and class rankings.</li>"
                "<li><strong>Communication:</strong> SMS or WhatsApp notices to parents, with fee reminders sent automatically.</li>"
                "<li><strong>Staff:</strong> attendance, payroll inputs and role-based access so a teacher sees only their own classes.</li></ul>"]),
            ("Fee collection with M-Pesa", [
                "Most school bursars still match payments by reading M-Pesa statements. A system connected to your Paybill posts each payment to the right learner automatically, using the admission number as the account reference, and sends the parent a receipt. That alone usually saves several hours every week at the start of term. See our guide to <a href=\"/blogs/post/mpesa-payments-business-system/\">M-Pesa payments in a business system</a>."]),
            ("Features that look good but get ignored", [
                "Long feature lists are not the goal. Ask the principal, the bursar and one class teacher what they do on a normal Monday, and make sure the system makes exactly those tasks faster. If a teacher needs a training day to enter marks, adoption will fail."]),
            ("Custom or ready-made?", [
                "Ready-made systems are cheaper to start but rarely match your report-form layout, fee structure or CBC assessment format. A custom system is built around how your school already works, and you own it. Many schools start with the modules that hurt most (fees and parent communication) and add the rest later."]),
            ("A day in the life: how it feels once it is running", [
                "On the first day of term, the bursar no longer opens a bank statement. Parents pay to the school Paybill using the admission number, each payment lands on the right learner within seconds, and the parent receives a receipt by SMS. The principal opens a dashboard and sees collection so far against the term target, by class. On the same screen, the class teacher sees only their own learners and enters marks from a phone between lessons. By the end of the term, report forms are generated from those marks instead of being typed again by hand."]),
            ("Rolling it out without chaos", [
                "<ol><li><strong>Start with one pain point.</strong> Fees and parent messages are the usual first step, because the payback is visible within a month.</li>"
                "<li><strong>Clean your data first.</strong> Agree a single admission number format, correct guardian phone numbers and settle opening fee balances before you import anything.</li>"
                "<li><strong>Train by role.</strong> A short session for the bursar, another for teachers, a one-page guide for parents.</li>"
                "<li><strong>Run in parallel for a few weeks.</strong> Keep the old records going until the new totals match, then switch off the old process.</li>"
                "<li><strong>Add modules term by term.</strong> Timetables, library, transport and boarding can follow once the core is trusted.</li></ol>"]),
            ("Protecting learner data", [
                "Records of children are among the most sensitive personal data a school holds. Make sure the system uses individual logins (never a shared teacher password), limits each role to what it needs, keeps backups, and lets you remove access the day a staff member leaves. Parents should be told what you collect and why, which is part of your duties under the Data Protection Act, 2019. Our <a href=\"/blogs/post/odpc-registration-data-protection-kenya-business/\">ODPC guide</a> explains the basics."]),
            ("Typical mistakes to avoid", [
                "<ul><li>Buying on a demo that used perfect sample data, then discovering your fee structure does not fit.</li>"
                "<li>Letting one person hold the only admin login.</li>"
                "<li>Skipping the parent communication plan, so parents keep paying by old habits.</li>"
                "<li>Choosing a system that only works on a desktop in the office.</li></ul>"]),
            ("How to choose, in five questions", [
                "<ol><li>Can I see it running at another school?</li><li>Does it work well on a phone with a weak connection?</li>"
                "<li>Can it post M-Pesa payments automatically?</li><li>Who owns the data if we stop paying?</li><li>What does support look like in term-opening week?</li></ol>"]),
        ],
        [
            ("How much does a school management system cost in Kenya?", "It depends on the modules and the number of learners. Custom systems are quoted as a one-time build fee plus a monthly fee for hosting, security and support. We give a fixed quote after a short free demo."),
            ("Can parents pay school fees by M-Pesa directly into the system?", "Yes. With a Paybill connected to the system, payments are matched to the learner and a receipt is sent immediately."),
            ("Does it handle the Competency Based Curriculum?", "A custom system can be set up with your own assessment format and report forms, including CBC-style competency reports."),
            ("How long does it take to move from Excel to a school system?", "A school with clean records can be running fees and parent messaging within a few weeks. Data cleaning is usually the slowest part, so start tidying admission numbers and guardian contacts early."),
            ("Can several branches or campuses use one system?", "Yes. Each campus can have its own classes and fee structure while the owner sees combined totals."),
            ("Is student data safe?", "Student records are personal data under the Data Protection Act, 2019. A proper system uses encrypted connections, role-based access and regular backups."),
        ],
        [("/industries/schools/", "What we build for schools"), (S + "development/", "Custom development"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your school management system guide and would like a quote."),
    _post(
        "hotel-booking-system-nairobi",
        "Hotel and Guest House Booking System in Nairobi: Get Direct Bookings",
        "Web Development",
        "How Nairobi hotels, lodges and guest houses can take direct bookings with M-Pesa and cards, stop double-bookings and rely less on commission-heavy platforms.",
        "a hotel booking system lets guests check availability, book and pay on your own website, blocks double-bookings automatically, and sends confirmations by email and WhatsApp, so more of your revenue comes direct instead of through commission platforms.",
        [
            ("Why direct bookings matter", [
                "Booking platforms bring guests but take a commission on every stay and own the guest relationship. A direct booking engine on your own site keeps the full rate and gives you the guest's contact details for repeat business."]),
            ("What the system should do", [
                "<ul><li>Live room availability and rates by date, including seasonal and weekday pricing.</li>"
                "<li>Booking with M-Pesa, card or a deposit, and automatic receipts.</li>"
                "<li>Automatic blocking so one room cannot be sold twice.</li>"
                "<li>Confirmation and reminder messages by email and WhatsApp.</li>"
                "<li>A simple admin view for reception: arrivals, departures, notes and cancellations.</li></ul>"]),
            ('What guests expect from a booking page', ['Travellers decide in seconds. They want to see real photos of the room, the price per night, what is included (breakfast, Wi-Fi, parking), cancellation rules and the exact location before they commit. A page that hides the total price until the last step loses people. Show the full cost, taxes included, as early as you can, and keep the booking form to the minimum: dates, number of guests, name, phone and email.']),
            ('Rates, seasons and offers', ['Nairobi demand shifts between weekdays and weekends, school holidays, conferences and festive periods. A good system lets you set a base rate and then adjust by date range, add minimum stays for busy weekends, and publish offers such as a weekday corporate rate or a weekend package. You change a price once and it is live on the site immediately, instead of editing several listings by hand.']),
            ('Running reception on the same system', ["Reception sees today's arrivals and departures, guest notes (late arrival, airport pickup, dietary needs) and payment status in one screen. When a guest pays a deposit by M-Pesa, the booking is marked as deposit received, and the balance due at check-in is shown clearly. Housekeeping lists can be generated from the same data so rooms are prepared in the right order."]),
            ('Measuring what works', ['Track where bookings come from (Google, social media, repeat guests, referrals), which room types sell first and which dates stay empty. With that, you can adjust pricing and spend your marketing budget where it pays back. Collect guest emails with consent and send a polite offer before the quiet season.']),
            ("Connecting to other channels", [
                "If you also list on other platforms, the system can keep calendars in sync so a booking on one side closes the room on the other. We scope this honestly: some channels allow it, some do not."]),
            ("Make the website sell", [
                "The booking form is only half of it. Fast pages on mobile, real photos, clear rates, a map and directions, and good local search listings are what turn a visitor into a booking. See our <a href=\"/blogs/post/local-seo-nairobi-google-business-profile-guide/\">Nairobi local SEO guide</a>."]),
        ],
        [
            ('Can I show my rooms in both English and Swahili?', 'Yes. Content can be shown in more than one language if your guests need it.'),
            ('What if a guest cancels?', 'You set the cancellation rules once, such as free cancellation until a date or a deposit that is non-refundable, and the system applies them and records every change.'),
            ("Can guests pay a deposit by M-Pesa when booking?", "Yes. You can require a deposit or full payment, and the booking is confirmed automatically once the payment is received."),
            ("Will it stop double-bookings?", "Yes. Each room date is reserved the moment it is booked, so it cannot be sold again."),
            ("Does it work for tour operators and lodges too?", "Yes. The same approach works for packages, tours and lodge stays. See our tourism page for examples."),
            ("How long does it take to build?", "A focused booking website usually takes a few weeks, depending on the number of room types and integrations."),
        ],
        [("/industries/tourism/", "What we build for tourism"), (S + "development/", "Custom development"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your hotel booking system guide and would like a quote."),
    _post(
        "mpesa-paybill-vs-till-number-business-kenya",
        "Paybill vs Till Number: Which M-Pesa Option Is Right for Your Business?",
        "Business & Strategy",
        "Paybill or Buy Goods Till? A plain comparison for Kenyan business owners, including which one suits automation, reconciliation and online payments.",
        "use a Till (Buy Goods) for simple in-person sales, and a Paybill when you need account numbers, bulk reconciliation or to connect payments to a website or system; if you plan any automation, a Paybill is usually the more flexible choice.",
        [
            ("How they differ", [
                "<ul><li><strong>Till number (Buy Goods):</strong> customers enter the till and the amount. Simple and quick, ideal for shops, salons and restaurants.</li>"
                "<li><strong>Paybill:</strong> customers enter the business number, an account number and the amount. The account number lets you tell customers or invoices apart.</li></ul>"]),
            ("When a Till is enough", [
                "If you sell over the counter and reconcile by looking at the day's statement, a Till is easy and familiar to customers."]),
            ("When you need a Paybill", [
                "Rent, school fees, subscriptions, utilities, loan repayments and any case where many customers pay regular amounts against a reference. The account number is what makes automatic matching possible."]),
            ("Online payments and automation", [
                "To accept payments on a website or app, or to post payments into a system automatically, you connect through Safaricom's Daraja platform using STK Push and payment notifications. This works with business shortcodes and needs the right set-up and approvals. Our <a href=\"/blogs/post/mpesa-daraja-stk-push-integration-guide/\">STK Push integration guide</a> explains the flow."]),
            ("A worked example", [
                "Take a small private school collecting fees. With a Till, a parent pays KES 15,000 and the school sees only a name and amount on the statement, so the bursar must guess which learner it was for. With a Paybill, the parent enters the admission number as the account, and the payment is matched to that learner automatically. The same logic applies to a landlord with twenty units, a gym with monthly members or a water vendor with regular customers: whenever you need to know who paid for what, the account reference is the feature that saves you hours."]),
            ("Quick decision guide", [
                "<ul><li><strong>Walk-in customers, one-off purchases, no system:</strong> Till.</li>"
                "<li><strong>Recurring payments or invoices with references:</strong> Paybill.</li>"
                "<li><strong>You want payments posted into software automatically:</strong> Paybill, connected through Daraja.</li>"
                "<li><strong>You want customers to pay from your website with a phone prompt:</strong> a shortcode connected through Daraja, set up and approved correctly.</li></ul>"]),
            ("Mistakes we see", [
                "<ul><li>Choosing a Till, then needing account references six months later and having to change numbers and re-educate customers.</li>"
                "<li>Giving customers the wrong shortcode type in invoices.</li>"
                "<li>Reconciling by scrolling through statements instead of automating the match.</li>"
                "<li>Keeping the shortcode manager role on one person's phone with no backup.</li></ul>"]),
            ("Reconciliation: the hidden cost", [
                "The real cost of payments is not the transaction fee, it is staff time spent matching money to customers. Automated matching removes that time and the errors that come with it. It also gives you real-time reports on who has paid and who has not, so follow-ups can start the same day instead of at month end."]),
            ("Fees and registration", [
                "Charges and requirements change, so check Safaricom's current tariff and the documents they ask for before you apply. We do not quote fees here because they are updated by Safaricom from time to time."]),
        ],
        [
            ("Can I connect a Till to my website?", "Options depend on the shortcode type and Safaricom's current rules. We assess your shortcode first and tell you honestly what is possible."),
            ("Which is better for reconciliation?", "A Paybill, because every payment carries an account reference you can match to a customer or invoice."),
            ("What do I need to apply for a business shortcode?", "Safaricom sets the requirements and they change over time, usually including business registration documents and identification. Check the current list on Safaricom's business pages before you apply."),
            ("Can customers pay without typing the account number?", "Yes, when payment is started from your website or app with STK Push, the customer only confirms on their phone and the reference is filled in for them."),
            ("Can I have both?", "Yes. Some businesses use a Till at the counter and a Paybill for online or recurring payments."),
        ],
        [(S + "api/", "API and payment integrations"), ("/blogs/post/mpesa-payments-business-system/", "M-Pesa in a business system"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your Paybill vs Till guide and need M-Pesa set up for my business."),
    _post(
        "whatsapp-business-api-kenya-guide",
        "WhatsApp Business API in Kenya: Automate Customer Replies and Follow-Ups",
        "Business & Strategy",
        "What the WhatsApp Business Platform is, how it differs from the free app, and how Kenyan businesses use it for quotes, bookings, reminders and support.",
        "the WhatsApp Business app is fine for one phone, but the WhatsApp Business Platform (API) lets several staff share one number, send approved templates and connect to your CRM or booking system so replies and follow-ups can be automated.",
        [
            ("App vs platform", [
                "The free WhatsApp Business app has labels, quick replies and catalogues, but it lives on one device. The platform connects your number to software, so a team can reply from a shared inbox and systems can send messages automatically."]),
            ("What businesses automate", [
                "<ul><li>Instant replies to common questions, with a handover to a person when needed.</li>"
                "<li>Booking and appointment confirmations and reminders.</li>"
                "<li>Order updates and payment receipts after an M-Pesa payment.</li>"
                "<li>Follow-ups to quotes that have gone quiet.</li></ul>"]),
            ("The rules you must follow", [
                "Messages that start a conversation outside the 24-hour window must use pre-approved templates, and customers must have agreed to hear from you. Keep messages useful and let people opt out. Respecting consent also keeps you aligned with the Data Protection Act, 2019."]),
            ('A typical customer journey', ['A customer messages your number asking about a service. The system replies immediately with a greeting and asks what they need. For common questions it answers straight away from your approved information. If the customer wants a quote, the system collects the details (what, where, when), creates a lead in your CRM and notifies the right salesperson. If the quote goes quiet for two days, an approved template reminds the customer politely. When they pay by M-Pesa, a receipt is sent automatically. At every step a person can take over.']),
            ('Shared inbox for your team', ['Instead of one phone passed between staff, everyone replies from a shared inbox. You can assign conversations, add internal notes, see who replied last and avoid two people answering the same customer. Managers can see response times and spot messages that have waited too long.']),
            ('Getting started in four steps', ['First list the ten questions your team answers most. Second, write the answers in your own voice. Third, connect your number and set up approved templates for reminders and confirmations. Fourth, test with real staff messages for a week, adjust, and then open it to customers. Starting small and improving each week works better than trying to automate everything at once.']),
            ('What not to do', ['Do not message people who have not agreed to hear from you, do not send long promotional blasts, and do not let a bot argue with an upset customer. Quality of conversations matters more than volume, and Meta can restrict numbers that get many complaints.']),
            ("Keep it human", [
                "A good set-up answers the routine questions quickly and hands the rest to a person with the full conversation history. It never invents prices or promises."]),
        ],
        [
            ('Can I still use the WhatsApp Business app on my phone?', 'Depending on the set-up, the same number may not be usable in both places at once. We explain the options before connecting.'),
            ('Can I send promotional messages to my customer list?', 'Only to people who have opted in, and using approved templates. We help you set up consent properly.'),
            ("Do I need a new number?", "Usually you register a number for the platform. We advise on whether to use a new number or migrate an existing one."),
            ("Does it cost per message?", "Meta charges per conversation depending on the type, and rates change, so check their current pricing. We include the running cost in your monthly plan estimate."),
            ("Can it connect to M-Pesa and my CRM?", "Yes. Payments and customer records can trigger messages automatically."),
        ],
        [(S + "automation/", "Business automation"), (S + "chatbots/", "AI chatbots"), ("/blogs/post/automated-follow-ups-whatsapp-email/", "Automated follow-ups"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your WhatsApp Business API guide and want to automate my customer replies."),
    _post(
        "ecommerce-website-kenya-mpesa-checkout",
        "How to Build an Online Store in Kenya With M-Pesa Checkout",
        "Web Development",
        "Planning an online shop in Kenya? The features, delivery set-up and M-Pesa checkout steps that turn browsers into paying customers.",
        "a Kenyan online store needs fast mobile pages, clear product photos, M-Pesa (and card) checkout, delivery options by area, and automatic order confirmations; start with a small catalogue and grow it once orders flow.",
        [
            ("Start with the customer's phone", [
                "Most Kenyan shoppers browse on mobile, often on a weak connection. Keep pages light, show the price early, and make the buy button easy to reach with one thumb."]),
            ("Checkout that Kenyans actually use", [
                "Offer M-Pesa STK Push so the customer confirms on their phone without typing a paybill number, plus card payment for those who prefer it. Confirm the order the moment payment lands. See our <a href=\"/blogs/post/checkout-ux-mpesa/\">M-Pesa checkout design guide</a>."]),
            ("Delivery and returns", [
                "Set delivery fees by area (Nairobi, major towns, upcountry), show an estimated delivery time, and state your returns policy in plain words. Unclear delivery cost is a top reason baskets are abandoned."]),
            ('What to put on a product page', ['Product pages sell the product. Include several clear photos, a short description in plain words, the price, sizes or variants, delivery information and stock status. Add reviews from real customers when you have them. Photos shot on a phone in good light, on a plain background, beat stock images every time.']),
            ('Trust signals for first-time buyers', ['Many Kenyan shoppers have been burned by fake online sellers. Show your physical address, phone number and WhatsApp link, display your business name and registration where relevant, offer cash or pay-on-delivery in areas where you can manage it, and make your returns policy easy to find. These small details lift conversion more than a fancy design.']),
            ('Launch checklist', ['Test checkout on a low-end phone and slow connection. Place a real test order and pay with M-Pesa. Confirm order emails and messages arrive. Check that delivery fees calculate correctly for each area. Add your site to Google Search Console and create a Google Business Profile for your shop. Then start with a small advertising or social media push and watch what happens.']),
            ('Growing after launch', ['Once orders flow, add abandoned-cart reminders by WhatsApp, a loyalty discount for repeat customers, and bundles that raise the average order. Review which products sell and which pages customers leave, and improve those first.']),
            ("Stock and orders", [
                "Connect stock to orders so you never sell what you do not have, and give your team a simple order screen with status updates that notify the customer by SMS or WhatsApp."]),
            ("Get found", [
                "Write unique product descriptions, use clear category pages and add your shop to Google Business Profile so local buyers can find you."]),
        ],
        [
            ('Do I need a separate app for my shop?', 'No. A fast mobile-friendly store works for most businesses, and an app can come later if repeat customers justify it.'),
            ('Can I sell on social media and my website together?', 'Yes. Stock and orders can be kept in one system so you never oversell.'),
            ("How much does an online store cost in Kenya?", "Our custom web platform or online store with M-Pesa starts from KES 150,000. A smaller catalogue site costs less. See the pricing page for current figures."),
            ("Can I manage products myself?", "Yes. You get an admin area to add products, change prices and process orders."),
            ("Do I need a business registration to accept M-Pesa online?", "You need a Safaricom business shortcode, which has its own requirements. We guide you through it."),
        ],
        [("/industries/retail/", "What we build for retail"), (S + "development/", "Custom development"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your online store guide and want a shop with M-Pesa checkout."),
    _post(
        "kra-etims-invoicing-software-kenya",
        "KRA eTIMS and Your Business Software: What to Check",
        "Business & Strategy",
        "Using eTIMS for tax invoices? What Kenyan businesses should check in their billing or POS software so invoices stay compliant and bookkeeping stays simple.",
        "if your business issues invoices in Kenya, check that your billing or point-of-sale software can issue eTIMS-compliant invoices or connect to KRA's system, so you do not retype sales and your records match what KRA sees.",
        [
            ("Why it matters", [
                "KRA's electronic tax invoice management system is how many businesses now issue and report invoices. Doing it by hand duplicates work and invites mistakes."]),
            ("What to ask your software", [
                "<ul><li>Can it issue invoices that meet the current KRA requirements?</li>"
                "<li>Does it keep your customers' PINs and item codes correctly?</li>"
                "<li>Can it export clean sales reports for your accountant?</li>"
                "<li>Does it link to M-Pesa so paid invoices are marked paid automatically?</li></ul>"]),
            ("Check the official rules", [
                "Requirements and deadlines are set by KRA and can change. Always confirm the current rules on KRA's website or with your tax adviser. We build the software integration; we do not give tax advice."]),
            ('The problem with double entry', ['Many businesses record the sale in one tool, then retype it into another to issue the tax invoice. That doubles the work and creates mismatches between what you sold, what you invoiced and what you banked. Over a month, those mismatches become hours of reconciliation, and over a year they become questions from your accountant.']),
            ('What a connected flow looks like', ['A sale is recorded once at the till or in your billing screen. The invoice is generated with the right customer details and item information. A customer paying by M-Pesa is matched automatically and the invoice is marked paid. At month end, your accountant receives a clean export. Fewer manual steps means fewer errors.']),
            ('Preparing your business', ['Before choosing software, clean your item list (names, units, tax classification), make sure customer PINs are correct for business buyers, and decide who in your team can issue, correct or cancel an invoice. Keep a record of every change so you can explain it later.']),
            ('Work with your accountant', ["Tax rules are your accountant's territory. Ask them which invoice details and reports they need, then make sure the software produces exactly that. We can build the integration and the reports around those requirements."]),
            ("Integrate once, save every month", [
                "When sales, payments and invoices live in one system, month-end becomes a report instead of a week of reconciliation."]),
        ],
        [
            ('Will my current POS work?', 'Some do and some do not. We check what yours supports before recommending a change.'),
            ('What happens if KRA changes the rules?', 'Systems should be updated when requirements change. A maintenance plan covers this so you are not caught off guard.'),
            ("Can you integrate my system with eTIMS?", "We assess your current system and the available KRA options first, then tell you honestly what can be connected."),
            ("Do small businesses need this?", "Obligations depend on your registration and turnover. Confirm with KRA or your accountant."),
        ],
        [(S + "api/", "API integrations"), ("/blogs/post/mpesa-payments-business-system/", "M-Pesa in a business system"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your eTIMS guide and need my billing software checked."),
    _post(
        "odpc-registration-data-protection-kenya-business",
        "ODPC Registration and the Data Protection Act: A Simple Guide for Kenyan Businesses",
        "Security & Bug Bounty",
        "Do you need to register with the Office of the Data Protection Commissioner? A plain-language checklist of what Kenyan businesses should do with customer data.",
        "if your business collects personal data such as names, phone numbers or ID details, the Data Protection Act, 2019 applies to you; check whether you must register with the ODPC, keep a clear privacy notice, secure the data and respond to people's requests.",
        [
            ("What counts as personal data", [
                "Names, phone numbers, emails, ID numbers, photos, location, employee and customer records. If you can identify a person from it, treat it as personal data."]),
            ("A practical checklist", [
                "<ol><li>Find out if you must register as a data controller or processor, using the ODPC's guidance.</li>"
                "<li>Publish a privacy notice that says what you collect and why.</li>"
                "<li>Collect only what you need and get consent where required.</li>"
                "<li>Protect the data: strong passwords, access limits, backups and encryption.</li>"
                "<li>Have a way to handle requests to see or delete someone's data.</li>"
                "<li>Know what to do if there is a breach, including who to notify.</li></ol>"]),
            ("Your rights and your customers' rights", ['People whose data you hold have rights, including to know what you hold about them, to correct it and in some cases to ask you to delete it. Decide now who receives such requests, how you verify the person, and how quickly you will respond. Writing a one-page procedure is enough to start.']),
            ('Common gaps in small businesses', ['Customer lists in personal WhatsApp groups, spreadsheets emailed to many people, CCTV footage with no retention rule, staff laptops without a password, website contact forms that send data without encryption, and no record of who has access to what. Fixing these does not need expensive tools, only decisions and discipline.']),
            ('When something goes wrong', ['Prepare a simple response plan: who takes charge, how to contain the problem (change passwords, disconnect affected systems), how to find out what data was affected, and who must be told, including the regulator and the people affected where the law requires. Practising this once a year is better than inventing it during a crisis.']),
            ('A 30-day starter plan', ['Week one: list what personal data you hold and where. Week two: publish a privacy notice and tidy access. Week three: fix passwords, enable two-step login and set up backups. Week four: write your request and breach procedures and train your staff. After that, review every few months.']),
            ("Where systems come in", [
                "Many breaches come from weak website forms, shared passwords and unencrypted backups. A security audit finds these before someone else does."]),
            ("Check the source", [
                "Requirements, fees and deadlines come from the ODPC and the Act. Confirm the details on the ODPC website. This guide is general information, not legal advice."]),
        ],
        [
            ('Does the Act apply to a small shop?', 'It can, if you handle personal data. The obligations are lighter for smaller operations, but the basics still apply.'),
            ('Is CCTV footage personal data?', 'Footage that identifies people is generally personal data, so use signs, limit access and set a retention period.'),
            ("Do I need to register with the ODPC?", "It depends on what data you handle and your size. Use the ODPC's guidance or ask a lawyer to confirm."),
            ("Can you help us comply?", "We run security audits and fix the technical gaps. For legal interpretation, speak to a qualified advocate."),
            ("What are the risks of ignoring it?", "Penalties are possible, and a breach damages customer trust. Prevention is cheaper."),
        ],
        [(S + "security/", "Cybersecurity services"), ("/blogs/post/startup-compliance-kenya/", "Startup compliance in Kenya"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your ODPC guide and would like a security and compliance audit."),
    _post(
        "cctv-installation-nairobi-business-guide",
        "CCTV Installation in Nairobi: A Buyer's Guide for Shops, Offices and Estates",
        "Security & Bug Bounty",
        "How to plan CCTV for your Nairobi premises: camera types, coverage, storage, remote viewing and what to ask an installer before you pay.",
        "good CCTV starts with a site survey, not a camera count: decide what you must see (entrances, tills, stock, parking), choose camera types for day and night, size the storage, and make sure you can view it from your phone.",
        [
            ("Plan coverage first", [
                "List the points that matter: entrances and exits, cash points, stores, loading areas and perimeter. Place cameras so faces and number plates are readable, not just a wide view."]),
            ("Choosing cameras", [
                "<ul><li><strong>Day and night:</strong> check low-light and infrared performance.</li>"
                "<li><strong>Resolution:</strong> higher is better only where you need detail.</li>"
                "<li><strong>Weather protection:</strong> outdoor units must be rated for rain and dust.</li></ul>"]),
            ("Storage and remote viewing", [
                "Decide how many days of footage you must keep and size the recorder to match. Set up phone viewing with strong passwords, and keep the recorder on a protected network so it cannot be reached by strangers."]),
            ('Cameras for different places', ['A shop floor needs wide coverage and clear faces at the door. A parking area needs cameras that read number plates at the angles cars arrive. A stockroom needs coverage of shelves and the entrance. An estate gate needs night performance and a view of both vehicles and the driver. One camera type rarely suits every location, which is why a site survey matters.']),
            ('Cabling and network', ['Neat cabling and a properly protected network are what make a system reliable. Cheap installations often fail because of poor connections or water getting into outdoor joints. Ask how cables are protected, how cameras are powered and whether the recorder sits in a secure, ventilated place.']),
            ('Privacy and signage', ["Cameras capture personal data. Put clear signs where recording takes place, avoid pointing cameras at private areas such as toilets or neighbours' homes, restrict who can view footage, and decide how long you keep it. This protects people and protects you."]),
            ('Maintenance', ['Lenses get dusty, disks wear out and settings drift. Schedule a check at least twice a year, test that recordings can actually be played back, and confirm the clock is correct so footage can be used as evidence if needed.']),
            ("Power and uptime", [
                "Backup power keeps cameras recording during outages, which is when incidents often happen."]),
            ("Ask the installer", [
                "Request a site survey, a written quote listing every item, warranty terms and who maintains the system after installation."]),
        ],
        [
            ('How many cameras do I need?', 'It depends on the site, not a formula. A survey identifies the points that must be covered and the number follows.'),
            ('Can CCTV link to an alarm or access control?', 'Yes, systems can be combined so an event triggers an alert or a recording.'),
            ("How much does CCTV installation cost?", "It depends on the number of cameras, cable runs and storage. We quote after a site visit."),
            ("Can I watch the cameras on my phone?", "Yes. Remote viewing is standard, set up securely."),
            ("Do you also do access control?", "Yes. We install access control and can link it to your wider security set-up."),
        ],
        [(S + "cctv-surveillance/", "CCTV and surveillance"), (S + "access-control/", "Access control"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your CCTV guide and would like a site survey and quote."),
    _post(
        "pos-system-kenya-small-business",
        "Choosing a POS System for a Small Business in Kenya",
        "Business & Strategy",
        "What a point-of-sale system should do for a Kenyan shop, salon or restaurant: M-Pesa, stock, receipts, multiple branches and working when the internet drops.",
        "a good Kenyan POS records every sale, takes M-Pesa and cash, tracks stock, prints or sends receipts, works when the internet drops, and gives you daily sales reports you can read on your phone.",
        [
            ("Must-have features", [
                "<ul><li>Fast sales screen your staff can learn in minutes.</li><li>M-Pesa and cash in one till report.</li>"
                "<li>Stock levels that drop with each sale and alert you on low items.</li>"
                "<li>Staff logins so you can see who sold what.</li>"
                "<li>Reports by day, product and branch.</li></ul>"]),
            ("Offline matters", [
                "Internet cuts should not stop sales. Ask whether the system keeps working offline and syncs later."]),
            ('Choosing by how you sell', ['A salon books appointments and sells services and products. A restaurant needs tables, orders to the kitchen and split bills. A hardware shop has thousands of items with different units. A mini-supermarket needs barcode scanning. Make a list of how you actually sell, then check that the system handles each case without tricks.']),
            ('Stock control that works', ['Record deliveries when they arrive, count stock regularly and compare the count with the system. The difference shows loss, mistakes or theft. Set minimum levels for fast movers so you reorder before you run out, and look at slow movers so cash is not trapped on shelves.']),
            ('End of day routine', ["Close the till, compare the cash and M-Pesa totals with the system, and review the day's report. Doing this daily takes minutes and catches problems when they are still small, instead of at month end."]),
            ('Training your staff', ['Keep the sales screen simple, give each person their own login, and run a short practice session with real products before going live. A system staff understand is a system staff use.']),
            ("Multiple branches", [
                "If you plan to grow, pick a system that shows all branches in one dashboard instead of separate spreadsheets."]),
            ("Off-the-shelf or custom", [
                "Off-the-shelf POS is quick to start. Custom makes sense when you have unusual pricing, bundles, loyalty rules or need links to accounting and delivery."]),
        ],
        [
            ('Can I print receipts or send them by SMS?', 'Yes, receipts can be printed or sent digitally depending on your set-up.'),
            ('What if the power goes out?', 'With a battery backup and offline mode, you can keep selling and sync later.'),
            ("Can the POS reduce stock theft?", "It does not stop it, but staff logins, stock counts and variance reports make losses visible quickly."),
            ("Does it work on a phone or tablet?", "Yes, a good system runs on phones, tablets and a normal computer."),
            ("Can it connect to my online store?", "Yes. One stock count can serve both the shop and the website."),
        ],
        [("/industries/retail/", "What we build for retail"), (S + "development/", "Custom development"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your POS guide and would like a quote for my shop."),
    _post(
        "sacco-management-software-kenya",
        "SACCO Management Software in Kenya: Members, Loans and M-Pesa in One System",
        "Enterprise Solutions",
        "What a SACCO or chama needs from software: member records, contributions, loans, statements and M-Pesa deposits that post automatically.",
        "SACCO software should keep member records, post contributions and loan repayments automatically from M-Pesa, calculate interest and balances correctly, and give members statements they can view on their phones.",
        [
            ("Core modules", [
                "<ul><li>Member registration with next of kin and documents.</li><li>Contributions and shares with automatic posting from M-Pesa.</li>"
                "<li>Loan applications, approvals, schedules and repayment tracking.</li>"
                "<li>Statements and balances for each member.</li>"
                "<li>Reports for the committee and for audit.</li></ul>"]),
            ('Loans done properly', ['The system should hold your loan products (interest method, maximum amounts relative to savings, repayment period), guide an application through the approval steps, produce a repayment schedule and update balances as each payment arrives. It should also flag members falling behind early so the committee can act before arrears grow.']),
            ('Dividends and interest on deposits', ['At year end, calculating dividends manually is slow and error-prone. Automated calculation from the contribution history, using the rules your members have approved, saves days of work and gives each member a clear breakdown.']),
            ('Controls for the committee', ['Different people should prepare, approve and review transactions. The system should record who did what and when, and prevent anyone from quietly editing history. This protects the SACCO, its officials and its members.']),
            ('Moving from paper or Excel', ['Plan the migration carefully. Agree the cut-off date, import member balances and loans, have the committee verify a sample, and run both systems briefly in parallel. A smooth start builds trust in the new system.']),
            ("Trust is the product", [
                "Members must see that their money is recorded correctly. Clear statements and an audit trail of every change build confidence and reduce disputes."]),
            ("Rules and regulation", [
                "Regulated SACCOs have supervisory and reporting requirements. Confirm what applies to you with the regulator, and we will build reports to match."]),
            ("Chama and smaller groups", [
                "A lighter system suits informal groups: contributions, rotating payouts and reminders by WhatsApp."]),
        ],
        [
            ('Can it send SMS or WhatsApp reminders for loan repayments?', 'Yes, automatic reminders reduce arrears and save staff time.'),
            ('Can members apply for loans online?', 'Yes, applications can be submitted online and routed through your approval process.'),
            ("Can members check balances on their phones?", "Yes, through a secure web page or mobile app, with each member seeing only their own account."),
            ("Does it post M-Pesa deposits automatically?", "Yes, when connected to your Paybill."),
            ("Can you migrate our existing Excel records?", "Yes. We clean and import member and loan history, then agree the opening balances with you."),
        ],
        [(S + "development/", "Custom development"), (S + "api/", "M-Pesa and API integrations"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your SACCO software guide and would like a quote."),
    _post(
        "mobile-app-development-cost-kenya",
        "How Much Does a Mobile App Cost in Kenya? (2026 Price Guide)",
        "Mobile Development",
        "What drives the price of an Android and iOS app in Kenya, typical ranges, hidden costs to plan for and how to start small.",
        "a simple business app can start in the low hundreds of thousands of shillings, and a full app with a backend, payments and admin panel costs more; our mobile app with backend starts from KES 450,000, and the final price depends on features, screens and integrations.",
        [
            ("What drives the cost", [
                "<ul><li>Number of screens and features.</li><li>User accounts and an admin panel.</li>"
                "<li>M-Pesa, maps, notifications and other integrations.</li>"
                "<li>Whether you need both Android and iOS.</li>"
                "<li>Design effort and testing time.</li></ul>"]),
            ("Costs people forget", [
                "Store developer accounts, hosting for the backend, SMS or notification charges, security updates and fixes after each phone system update. Budget for these every year."]),
            ("Start small", [
                "Build a first version that does one job well, put it in front of real users, then add features based on what they use. This is usually cheaper and safer than building everything at once."]),
            ("Indicative price bands", [
                "Prices vary by project, so treat these as a planning guide rather than a quote. A small app with a handful of screens and no accounts sits at the lower end. An app with user accounts, an admin panel, notifications and one or two integrations such as M-Pesa sits in the middle, and this is where our own mobile app with backend starts, from KES 450,000. Larger apps with several user roles, maps, live tracking, payments and reporting cost more because there is simply more to design, build and test. The fastest way to a real number is a short scoping call and a written fixed quote."]),
            ("What is included in a proper quote", [
                "<ul><li>Design of the key screens and a clickable preview before coding starts.</li>"
                "<li>Android and, if agreed, iOS builds.</li>"
                "<li>A backend and admin panel to manage users, content and orders.</li>"
                "<li>Testing on real phones, including low-end Android devices.</li>"
                "<li>Publishing to the stores and handover of accounts and code.</li></ul>"]),
            ("Ways to lower the cost without lowering quality", [
                "<ul><li>Launch with the three features users cannot live without.</li>"
                "<li>Reuse your existing website's login, content and payments where possible.</li>"
                "<li>Prepare content, logos and text before development starts, since waiting for materials stretches timelines.</li>"
                "<li>Decide on one platform first if your customers mostly use one type of phone.</li></ul>"]),
            ("Questions to ask any developer", [
                "<ol><li>Is the price fixed, and what exactly is included?</li><li>Who owns the code and the store accounts?</li>"
                "<li>What does monthly hosting and maintenance cost?</li><li>How will you test on low-end phones and slow networks?</li>"
                "<li>What happens if I want to move to another developer later?</li></ol>"]),
            ("App or website?", [
                "If users only need to browse or book, a fast mobile website may be enough. Read our guide on <a href=\"/blogs/post/website-vs-web-app-vs-mobile-app-for-your-kenyan-business/\">website vs web app vs mobile app</a>."]),
        ],
        [
            ("How long does it take to build an app?", "Most apps take a few months from design to store release, depending on scope and feedback speed."),
            ("Do I need an app, or is a mobile website enough?", "If customers mainly browse, enquire or book occasionally, a fast mobile website often does the job for less. Apps pay off when people use the product often, need notifications, or you need features like offline use or the camera."),
            ("Why do app prices vary so much between developers?", "Scope, experience and what is included differ. A low quote may exclude the backend, testing, store publishing or support. Always compare written scopes, not just totals."),
            ("Who owns the app?", "You do. The code, designs and store accounts should be in your name."),
            ("Can you maintain it after launch?", "Yes. We offer maintenance plans for updates, fixes and hosting."),
        ],
        [(S + "development/", "App development"), ("/pricing/", "Pricing"), ("/blogs/post/how-much-does-a-website-cost-in-kenya/", "Website cost guide"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your app cost guide and would like a quote for my app idea."),
    _post(
        "ai-chatbot-for-kenyan-business",
        "AI Chatbot for Your Kenyan Business: Use Cases, Limits and Costs",
        "Business & Strategy",
        "How an AI chatbot answers customers on your website and WhatsApp, what it is good at, where it needs a human, and how to start safely.",
        "an AI chatbot can answer routine questions on your website and WhatsApp around the clock using your own approved information, capture leads, and hand complex cases to your team, but it must be trained on your content and tested before it talks to customers.",
        [
            ("Good use cases", [
                "<ul><li>Prices, opening hours, locations and delivery questions.</li><li>Booking requests and appointment reminders.</li>"
                "<li>Collecting customer details for a salesperson to follow up.</li>"
                "<li>After-hours replies so no enquiry waits until morning.</li></ul>"]),
            ('What you need before you start', ['Gather your price lists, service descriptions, frequently asked questions, opening hours, location details and policies on delivery and refunds. A chatbot is only as good as the information behind it. Put the information in one place and keep it up to date.']),
            ('Testing and safety', ['Before launch, test with fifty or more real customer questions, including awkward and mistaken ones. Set rules: never quote a price that is not in the list, never promise a delivery date unless confirmed, and always offer a human when the customer asks. Review conversations weekly in the first month and fix gaps.']),
            ('Measuring results', ["Count conversations handled, enquiries turned into leads, handovers to staff, and customer ratings. If after-hours enquiries are now answered within seconds, that is a clear improvement. If many people ask the same unanswered question, add it to the bot's knowledge."]),
            ('Costs to plan for', ['Expect a set-up fee, then a monthly cost covering hosting, the AI service and maintenance. Messaging costs on WhatsApp depend on volume. We give you an estimate once we know your channels and expected volume.']),
            ("Where it needs a person", [
                "Complaints, negotiations and anything involving money decisions should go to a human. A good bot says so and passes the conversation on with the history."]),
            ("Keep answers accurate", [
                "The bot should answer from your documents and price lists, not guess. We test it against real customer questions and set rules for what it must never say."]),
            ("Language", [
                "Customers write in English, Swahili and Sheng. Plan for mixed language and test with real messages."]),
        ],
        [
            ('Will the bot make up answers?', 'It is configured to answer only from your approved information and to say when it does not know.'),
            ('Can I see the conversations?', 'Yes. You can review transcripts to improve answers and follow up on leads.'),
            ("Will it replace my staff?", "No. It handles repetitive questions so your team can focus on customers who need real attention."),
            ("Can it work on WhatsApp?", "Yes, through the official WhatsApp Business Platform."),
            ("How long does set-up take?", "A first version can be live in a couple of weeks once your content is ready."),
        ],
        [(S + "chatbots/", "AI chatbots"), (S + "automation/", "Business automation"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your AI chatbot guide and would like one for my business."),
    _post(
        "cybersecurity-audit-kenya-sme",
        "Cybersecurity Audit for Kenyan SMEs: What It Covers and Why It Pays Off",
        "Security & Bug Bounty",
        "What happens in a security audit, the common weaknesses we see in small business websites and systems, and how to prioritise fixes.",
        "a cybersecurity audit tests your website, servers, accounts and staff habits for weaknesses, then gives you a ranked list of fixes; for most SMEs the biggest wins are strong passwords, two-step login, updates, backups and locking down admin access.",
        [
            ("What we check", [
                "<ul><li>Website and web application for common attack paths.</li><li>Server and hosting configuration.</li>"
                "<li>Email security, including spoofing protection.</li><li>Account security and access rights.</li>"
                "<li>Backups and how fast you could recover.</li></ul>"]),
            ("Common problems", [
                "Shared admin passwords, outdated plug-ins, no two-step login, backups stored on the same server, and former staff who still have access."]),
            ('Quick wins you can do today', ['Turn on two-step login for email, banking and your website admin. Use a password manager and unique passwords. Remove accounts of former staff. Update your website software and plug-ins. Make a backup and, importantly, test restoring it. These steps close the doors attackers use most often.']),
            ('Phishing and the human factor', ['Many attacks begin with a convincing message asking someone to click a link, send money or share a code. Train staff to pause and verify, especially when an email or WhatsApp message asks for urgent payment or changes bank details. Agree a rule that payment detail changes are confirmed by phone with a known number.']),
            ('Email protection', ['Fraudsters often send mail pretending to be your domain. Proper email authentication settings make it harder, and help your genuine mail reach inboxes. It is a small technical change with a large benefit.']),
            ('After the audit', ['Fix the highest risks first, set a date to re-test, and keep a short security routine: monthly updates, quarterly access review, and yearly audit. Security is a habit, not a one-off project.']),
            ("The report", [
                "You get findings ranked by risk, explained in plain language, with clear steps to fix each one. We can fix them for you or hand the list to your own team."]),
            ("Link to compliance", [
                "A good audit supports your duties under the Data Protection Act, 2019. See our <a href=\"/blogs/post/odpc-registration-data-protection-kenya-business/\">ODPC guide</a>."]),
        ],
        [
            ('Is penetration testing different from an audit?', 'A penetration test actively tries to break in to prove what is exploitable, while an audit also reviews settings, policies and practices. Many engagements combine both.'),
            ('Do you test mobile apps too?', 'Yes. Apps and the services behind them can be included in scope.'),
            ("How long does an audit take?", "A small business audit usually takes days, not weeks, depending on the number of systems."),
            ("Will testing disrupt my business?", "We agree scope and timing in writing and avoid risky tests on live systems."),
            ("Do I need an audit if I use a website builder?", "Your accounts, email and payment links still need checking."),
        ],
        [(S + "security/", "Cybersecurity services"), ("/blogs/post/startup-security-basics/", "Security basics"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your cybersecurity audit guide and want an audit for my business."),
    _post(
        "property-management-software-kenya",
        "Property Management Software in Kenya: Rent Collection, Tenants and Statements",
        "Enterprise Solutions",
        "How landlords and agents can collect rent by M-Pesa, track arrears, manage tenants and maintenance, and send owners clear monthly statements.",
        "property management software lets you collect rent by M-Pesa with each payment matched to the right unit, track arrears, log maintenance, and send landlords statements automatically, replacing notebooks and spreadsheets.",
        [
            ("What it should handle", [
                "<ul><li>Properties, units and tenants with lease dates.</li><li>Rent invoices and M-Pesa payments posted by unit.</li>"
                "<li>Arrears reminders by SMS or WhatsApp.</li><li>Maintenance requests with status updates.</li>"
                "<li>Owner statements and agent commission reports.</li></ul>"]),
            ('Tenant lifecycle', ['Record the application, deposit, lease dates and agreed rent. Generate monthly invoices automatically, track payments, apply late fees only if your lease allows, and handle notice and move-out with a checklist. Each step is logged so there is a clear history if a dispute arises.']),
            ('Maintenance without chaos', ['Tenants report a problem by form or message. The request is logged with photos, assigned to a technician, and updated as it progresses. The tenant is notified when it is fixed. Landlords can see costs per property, which helps decide when repairs or upgrades are worthwhile.']),
            ('Statements landlords trust', ['A monthly statement shows rent collected, arrears, expenses, your commission and the amount remitted. When landlords can see the detail without asking, calls and doubts drop and relationships improve.']),
            ('Reducing arrears', ['Send a friendly reminder before rent is due, a second one on the due date and a firmer one after a few days. Automatic reminders are consistent and never forgotten, which gets many tenants paying on time.']),
            ("Rent by M-Pesa", [
                "Using the unit number as the account reference, payments are matched without manual checking, and the tenant gets a receipt straight away."]),
            ("For agents managing many landlords", [
                "Separate each landlord's income and expenses so statements are accurate and disputes are rare."]),
            ("Beyond rent", [
                "Pair the system with a listing website so vacant units are advertised and enquiries are captured automatically."]),
        ],
        [
            ('Can I manage several landlords?', "Yes. Each landlord's properties and money are kept separate, with their own statements."),
            ('Can I upload lease documents?', 'Yes, documents can be stored against the tenant or unit.'),
            ("Can tenants see their rent balance?", "Yes, through a simple web page or message request."),
            ("Does it work for a few units?", "Yes. It scales from a single building to hundreds of units."),
            ("Can it connect to a listings website?", "Yes. Vacancies can be published automatically."),
        ],
        [("/industries/real-estate/", "What we build for real estate"), (S + "development/", "Custom development"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your property management guide and would like a quote."),
    _post(
        "custom-software-vs-off-the-shelf-kenya",
        "Custom Software or Off-the-Shelf? How Kenyan Businesses Should Decide",
        "Software Development",
        "A simple decision guide: when ready-made software is enough, when custom pays off, and how to avoid paying for features you never use.",
        "buy off-the-shelf software when your process is standard and speed matters, and build custom when your process is your advantage, you need links to M-Pesa and other systems, or you are paying for many licences you barely use.",
        [
            ("Choose off-the-shelf when", [
                "<ul><li>Your process is common (basic accounting, email, payroll).</li><li>You need to start this week.</li>"
                "<li>The monthly fee is small and the features fit.</li></ul>"]),
            ("Choose custom when", [
                "<ul><li>Your process is unusual and the product keeps forcing workarounds.</li>"
                "<li>You need deep links to M-Pesa, WhatsApp, KRA or your own systems.</li>"
                "<li>Per-user licences are getting expensive.</li>"
                "<li>You want to own the system and its data.</li></ul>"]),
            ('Hidden costs of off-the-shelf', ['The sticker price is only the start. Add per-user fees as you hire, add-ons you need to unlock features, time spent working around gaps, copy-pasting between systems and data stuck in a format you cannot export. Many businesses discover that the cheap tool is the expensive one after two or three years.']),
            ('Hidden costs of custom', ['Custom software also has running costs: hosting, security updates, small changes and support. It can also go wrong if the scope is vague or the developer disappears. Choose a partner who documents the system, hands over the code and offers a maintenance plan.']),
            ('A simple scoring exercise', ['List your top ten requirements. Score each option from zero to two on how well it meets each one. Add the three-year cost. If an off-the-shelf tool scores high and costs less, buy it. If it scores low on the requirements that matter most, build.']),
            ('How to start a custom project safely', ['Begin with a small phase that proves value in weeks, not months. Agree a fixed price for that phase, measure results, then decide on the next. This keeps risk low and lets you change direction based on real use.']),
            ("A middle path", [
                "Many businesses keep standard tools for accounting and email and build custom software only for the part that makes them different, such as booking, dispatch or customer onboarding."]),
            ("Count the whole cost", [
                "Compare three years of licences, workarounds and staff time against a one-time build plus support. Our <a href=\"/blogs/post/saas-vs-self-hosted-software/\">SaaS vs self-hosted guide</a> goes deeper."]),
        ],
        [
            ('Can custom software replace several tools at once?', 'Often yes, if those tools overlap, but it is wise to replace them in steps.'),
            ('What if my needs change?', 'Custom software can be changed, and you decide the priorities. With off-the-shelf you wait for the vendor.'),
            ("Is custom software always more expensive?", "Upfront, usually yes. Over several years it can be cheaper if you avoid growing licence fees and manual work."),
            ("Can we start small?", "Yes. Build the most painful workflow first, then extend."),
            ("Who owns custom software?", "You do, when the contract says so. We hand over code, domain and hosting access."),
        ],
        [(S + "development/", "Custom development"), ("/blogs/post/how-to-choose-a-software-development-company-in-kenya/", "Choosing a software company"), ("/pricing/", "Pricing"), ("/contact/", "Contact us")],
        "Hi BlackCodeLabs, I read your custom vs off-the-shelf guide and want advice on my project."),
]
