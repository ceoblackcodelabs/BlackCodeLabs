"""Copy for the home page sections (the DOQ-style scroll experience). Edit text here; layout lives in templates/Home/index.html."""

HERO_BOARD = [  # sample rows for the hero "build board" card; shown as a preview, not live data
    ("ERP", "AI ERP for a tour operator", "Mombasa", "12 wks"),
    ("WEB", "Real estate website", "Nairobi", "6 wks"),
    ("APP", "Booking mobile app", "Kisumu", "10 wks"),
    ("API", "M-Pesa payments API", "Nakuru", "4 wks"),
]
HERO_WORDS = ["daily.", "24/7.", "for you.", "online.", "faster."]
HERO_TRUST = ["Based in Nairobi, Kenya", "Fixed project pricing in KES", "M-Pesa native"]

VALUE_TEXT = ("Most businesses do not lose customers because their product is weak. They lose them because a message "
              "waited, a quote was never followed up or a payment was never chased. We build the systems that stop that.")
STEPS = [
    ("Discover", "We learn how you sell and operate, and where leads and time are being lost."),
    ("Design", "Clear flows, a fixed scope and a fixed price in KES before any code is written."),
    ("Build", "Weekly demos on a staging site, so you see real progress and shape it as we go."),
    ("Launch", "Tested, secured and deployed, with your team trained and data imported."),
    ("Grow", "Monitoring, support and improvements as your business and customers grow."),
]
METRICS = [  # (label, headline, description, icons for the three orbs)
    ("Delivered", "{projects}+ projects", "Websites, web apps, mobile apps and APIs shipped for businesses across Kenya and beyond.",
     ("layout", "smartphone", "link")),
    ("Built to last", "99.9% uptime target", "Monitored infrastructure, automatic backups and alerts, so your system stays up.",
     ("shield", "lock", "zap")),
    ("Quick to respond", "Replies in 24 hours", "A real engineer reads every enquiry and replies, usually the same day.",
     ("search", "compass", "trending")),
    ("Made for Kenya", "M-Pesa native", "Daraja STK push, automatic reconciliation and eTIMS invoicing built into what we ship.",
     ("bag", "link", "scale")),
    ("AI-powered", "ERP with Autopilot", "Lead pipeline, Competitor Watch and an Autopilot that follows up, sends proposals and prompts payment.",
     ("grid", "zap", "trending")),
]
DECK_WORD = "BUILT FOR AFRICA"
DECK_ICONS = ["layout", "smartphone", "lock", "zap", "search", "link", "trending"]

POSITIONING = ("We pair senior engineering with the way Kenyan businesses actually sell and operate: WhatsApp, M-Pesa and a "
               "phone in every pocket. Our systems capture every lead, follow up on every quote and run your operations "
               "quietly in the background, so you can focus on growth.")

ABOUT = ("BlackCodeLabs is a Nairobi software studio. We design and build custom websites, web apps, mobile apps, APIs and "
         "AI-powered ERPs for startups and growing businesses, with Django and React Native, secure by default and shipped fast.")
VISION = "Every ambitious business in Africa runs on software that sells, serves and scales for them."
MISSION = ("Turn the tools you already use, WhatsApp, M-Pesa, spreadsheets and phone calls, into one system that captures "
           "every lead, follows up automatically and tells you what to do next.")
VALUES = [
    ("Craft", "Clean, tested code and interfaces people enjoy using."),
    ("Secure by default", "Data protection, backups and access control from day one."),
    ("Transparent pricing", "Fixed project prices in KES, agreed before we start."),
    ("Long-term partnership", "We stay on after launch to support and improve."),
]
STACK = [("Django", "Backend"), ("React Native", "Mobile apps"), ("PostgreSQL", "Data"), ("Redis", "Speed"),
         ("Docker", "Delivery"), ("Daraja API", "M-Pesa payments"), ("WhatsApp API", "Messaging")]

INDUSTRY_TITLE = "Every business loses leads in its own way."
INDUSTRY_P1 = ("A tour company misses a Sunday-night safari enquiry. A school forgets to follow up after a tour. A dealership "
               "never calls back the buyer who test drove. The loss is rarely about effort; it is about work scattered across "
               "phones, chats and spreadsheets.")
INDUSTRY_P2 = ("Our AI ERP brings it together: one pipeline, competitors watched for you, and an Autopilot that follows up, "
               "sends proposals and collects payment by M-Pesa while your team does the work only people can do.")
PILLARS = [
    ("Never miss a lead", "Every enquiry from every channel in one pipeline, scored, assigned and followed up."),
    ("Know your market", "Competitor Watch monitors rivals' sites and socials and tells you what changed."),
    ("Sell on autopilot", "AI starts conversations, sends proposals, moves deals and prompts payment by STK push."),
]

TRACKS = [  # (title, description, link name or URL)
    ("Build a custom system", "A website, web app, mobile app or API, scoped and priced up front.", "contact"),
    ("AI ERP and Autopilot", "Lead pipeline, Competitor Watch and Autopilot for your industry.", "industries"),
    ("Support and retainers", "Monitoring, security, updates and new features after launch.", "contact"),
    ("Affiliate programme", "Introduce businesses that need software and earn when they sign.", "affiliate"),
]

FAQ = [
    ("How long does a project take?",
     "A focused website takes two to four weeks, a web app or ERP module usually six to twelve. You get a timeline "
     "with milestones before we start."),
    ("How much does it cost?",
     "Projects are fixed-price in KES, agreed before we write code. Book a free consultation and we will give you a clear "
     "quote with what is included."),
    ("Can you integrate M-Pesa?",
     "Yes. We build Daraja STK push, paybill and till integrations with automatic reconciliation, receipts and eTIMS invoicing."),
    ("What is the AI ERP and Autopilot?",
     "A system that captures every lead, shows them in a drag-and-drop pipeline, watches competitors and, when switched on, "
     "follows up with prospects, sends proposals and prompts payment, while you stay in control."),
    ("Who owns the code and data?",
     "You do. You get the repository, the hosting accounts and your data, with documentation for handover."),
    ("Do you support us after launch?",
     "Yes. We offer monitoring, security updates, backups and a monthly improvement plan, so the system keeps earning."),
    ("Is the data safe?",
     "We build with encryption, role-based access, backups and the Kenya Data Protection Act in mind, and we only message "
     "people who contacted you or opted in."),
]
MARQUEE = ["Websites", "Web apps", "Mobile apps", "APIs", "AI ERP", "Autopilot", "Competitor Watch", "M-Pesa", "SEO", "Cybersecurity"]
