from .kit import cta, hub, post, ul

N, NAME = "law-firms", "Law Firms"

POSTS = [
    post(N, "ai-erp", "law-firm-ai-erp-kenya",
         "The AI ERP for Law Firms in Kenya: Clients, Matters, Court Dates and Fees in One System",
         "Client files in cabinets, court dates in a diary, billable hours from memory and fee notes chased by phone. See how "
         "an AI-powered practice system runs a Kenyan law firm from one secure screen.",
         6,
         "<p>A prospective client calls about a land dispute on Friday afternoon. The message reaches an advocate on Monday. "
         "By then, the client has instructed another firm that called back the same day.</p>",
         "<p>Law firms rarely lose work on competence. They lose it on <strong>response time, organisation and billing</strong>.</p>",
         "<h2>Be honest. Is your firm…</h2>",
         ul("<strong>Taking days to respond</strong> to new client enquiries?",
            "<strong>Tracking court dates and deadlines</strong> in diaries that only one person checks?",
            "<strong>Recording billable time</strong> at month end, from memory?",
            "<strong>Chasing unpaid fee notes</strong> one client at a time?",
            "<strong>Unable to see every open matter</strong>, its stage and its value on one screen?"),
         "<h2>What the AI practice system does</h2>",
         ul("<strong>Client intake</strong>: enquiries from your website, WhatsApp, email and calls captured, with a conflict "
            "check prompt before you accept the instruction.",
            "<strong>Matter management</strong>: every matter with its stage, responsible advocate, documents and history.",
            "<strong>Court dates and deadlines</strong> in a shared calendar, with reminders to advocates and clients.",
            "<strong>Time and billing</strong>: billable time captured as you work, fee notes generated from it.",
            "<strong>Fee payments by M-Pesa and bank</strong>, matched to the client and the matter automatically.",
            "<strong>Document management</strong>: templates, versions and secure sharing with clients.",
            "<strong>Staff and attendance</strong> for advocates, clerks and support staff.",
            "<strong>Alerts that matter</strong>: new instructions, upcoming hearings and overdue fees."),
         cta("What if no client enquiry waited until Monday?",
             "See it with your own practice areas in a free 20-minute demo.",
             "Hi BlackCodeLabs, I run a law firm and I would like to see the AI practice system."),
         "<h2>Built for confidentiality</h2>",
         "<p>Client information is privileged. Access is limited by role and matter, every action is logged, data is "
         "encrypted, and personal data is handled in line with the Kenya Data Protection Act, 2019. The assistant handles "
         "logistics such as scheduling and intake. It never gives legal advice.</p>",
         hub(N, NAME)),

    post(N, "website-revamp", "law-firm-website-revamp",
         "Law Firm Website Revamp: Build Trust and Make It Easy to Instruct You",
         "People search for an advocate when they have a problem, and they choose the firm that looks credible and easy to "
         "reach. A revamped law firm website shows your expertise and turns visitors into consultations.",
         5,
         "<p>Someone facing a land dispute, a divorce or a business contract searches online, opens three law firm websites "
         "and contacts the one that explains things clearly and makes booking a consultation easy.</p>",
         "<h2>Does your firm's website…</h2>",
         ul("<strong>Explain your practice areas</strong> in plain language a client understands?",
            "<strong>Introduce your advocates</strong> with their experience and areas of focus?",
            "<strong>Let clients book a consultation</strong> online?",
            "<strong>Load fast and look professional</strong> on a phone?",
            "<strong>Appear on Google</strong> for searches like “land lawyer in Nairobi” or “conveyancing advocate Kenya”?"),
         "<h2>What a law firm revamp includes</h2>",
         ul("<strong>Practice area pages</strong> that answer the questions clients actually ask.",
            "<strong>Advocate profiles</strong> that build trust before the first meeting.",
            "<strong>Consultation booking</strong> with a secure enquiry form that goes to the right person.",
            "<strong>Legal guides and articles</strong> that rank on Google and show your expertise.",
            "<strong>WhatsApp and call buttons</strong> on every page.",
            "<strong>Content written to stay within the LSK rules</strong> on advocates' marketing: informative, accurate and "
            "free of exaggerated claims."),
         cta("What if your website brought in consultations every week?",
             "Send us your site and we will show you what we would change.",
             "Hi BlackCodeLabs, I would like a revamp of my law firm website."),
         hub(N, NAME)),

    post(N, "lead-automation", "law-firm-ai-client-intake",
         "AI Client Intake for Law Firms: Respond to Every Enquiry, Book Every Consultation",
         "Clients with urgent legal problems call several firms. AI client intake replies in seconds, collects the facts "
         "your advocates need and books a consultation, without ever giving legal advice.",
         5,
         "<p>Legal problems feel urgent to the person who has them. When someone reaches out about an arrest, an eviction "
         "or a contract dispute, the firm that responds first, calmly and clearly, is usually the one they instruct.</p>",
         "<h2>Ask yourself</h2>",
         ul("<strong>How long does a new enquiry wait</strong> for a response from your firm?",
            "<strong>Do advocates spend time</strong> on enquiries outside your practice areas?",
            "<strong>Who follows up</strong> with people who enquired but never booked?",
            "<strong>Do past clients hear from you</strong> when they might need you again?"),
         "<h2>What AI client intake does</h2>",
         ul("<strong>Replies in seconds</strong> on WhatsApp and email, day and night, in English and Swahili.",
            "<strong>Collects the key facts</strong>: the type of matter, dates, parties and urgency, so your advocate is "
            "prepared.",
            "<strong>Books consultations</strong> into the right advocate's calendar, with reminders.",
            "<strong>Routes enquiries</strong> outside your practice areas politely, so your time is not wasted.",
            "<strong>Never gives legal advice</strong>: anything substantive goes to an advocate.",
            "<strong>Keeps everything confidential</strong>, logged and protected under the Kenya Data Protection Act, 2019."),
         cta("What if every enquiry became a booked consultation?",
             "We will show you what it would have done with last month's enquiries.",
             "Hi BlackCodeLabs, I want AI client intake for my law firm."),
         hub(N, NAME)),

    post(N, "system-integration", "law-firm-systems-integration",
         "Connect Your Law Firm's Systems: Matters, Calendars, Billing, M-Pesa and Accounts",
         "Client details typed into several systems, court dates copied between calendars and fee payments reconciled by "
         "hand. See how we connect a law firm's systems so information is entered once, securely.",
         4,
         "<p>A new client is opened in the practice system, the matter in a spreadsheet, the court date in an advocate's "
         "phone and the fee note in accounting. Every duplicate is time that cannot be billed, and a risk of a missed date.</p>",
         "<h2>What we connect</h2>",
         ul("<strong>Website and WhatsApp enquiries</strong> straight into client intake.",
            "<strong>Shared calendars</strong>: court dates and deadlines synced to every advocate's phone.",
            "<strong>Time records</strong> flowing into fee notes without retyping.",
            "<strong>M-Pesa and bank payments</strong> matched to the right client and matter.",
            "<strong>Accounting</strong>: fees, disbursements and client account entries posted automatically.",
            "<strong>Documents</strong>: templates filled from the matter record, stored with version history."),
         cta("What if client details only had to be entered once?",
             "Tell us what you use today and we will map the connections for free.",
             "Hi BlackCodeLabs, I want to connect my law firm's systems."),
         "<p>Every connection is encrypted and access is limited by role and matter, because privileged information "
         "deserves the highest care.</p>",
         hub(N, NAME)),
]
