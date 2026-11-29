from .kit import cta, hub, post, ul

N, NAME = "tourism", "Tourism & Travel"

POSTS = [
    post(N, "ai-erp", "tourism-ai-erp-tour-operators",
         "The AI ERP for Tour Operators and Safari Companies: Enquiries, Bookings, Guides and Payments in One System",
         "Enquiries in five inboxes, quotes in Word, guides on WhatsApp groups and deposits in a spreadsheet. See how "
         "an AI-powered ERP runs a Kenyan tour business from one screen.",
         6,
         "<p>An enquiry from Germany arrives at 2 am Nairobi time. By the time your team builds a quote, checks lodge "
         "availability and sends a PDF, the traveller has booked with someone who answered before breakfast.</p>",
         "<p>Tourism is won on <strong>speed, accuracy and follow-up</strong>. Most operators run all three by hand.</p>",
         "<h2>Be honest. Are you…</h2>",
         ul("<strong>Building every quote from scratch</strong> in Word or Excel?",
            "<strong>Tracking deposits and balances</strong> in a spreadsheet that only one person understands?",
            "<strong>Assigning guides and vehicles</strong> on a WhatsApp group?",
            "<strong>Unsure how many enquiries became bookings</strong> last season, and from which source?",
            "<strong>Losing repeat travellers</strong> because nobody stays in touch after the trip?"),
         "<h2>What the AI ERP does for a tour business</h2>",
         ul("<strong>Every enquiry in one pipeline</strong>: email, WhatsApp, website and agents, from enquiry to quote, "
            "deposit, confirmed and travelled.",
            "<strong>Fast quotes and itineraries</strong> built from your own packages, rates and seasons.",
            "<strong>Deposits and balances</strong>: M-Pesa, card and bank payments tracked against each booking, with "
            "automatic reminders before balances fall due.",
            "<strong>Operations</strong>: guides, drivers and vehicles scheduled per trip, so nobody is double-booked.",
            "<strong>Automatic follow-ups</strong> for travellers who received a quote and went quiet.",
            "<strong>AI lead hunting and competitor watch</strong>: new prospects and competitors' offers in one place.",
            "<strong>Staff and attendance</strong> for office and field teams.",
            "<strong>Alerts that matter</strong>: you hear about confirmed bookings, not every email."),
         cta("What if every enquiry got a quote before the traveller woke up?",
             "See it on your own enquiries in a free 20-minute demo.",
             "Hi BlackCodeLabs, I run a tourism business and I would like to see the AI ERP."),
         "<h2>What if…</h2>",
         "<p>What if your low season was spent following up last year's travellers instead of waiting for the phone? "
         "What if you knew, to the shilling, which source brings your most profitable bookings? That is what a system "
         "gives you that a spreadsheet can't.</p>",
         hub(N, NAME)),

    post(N, "website-revamp", "tourism-website-revamp-direct-bookings",
         "Tourism Website Revamp: Take Direct Bookings Instead of Paying Commission",
         "Every booking that goes through a big booking platform costs you commission. A revamped tourism website with "
         "clear packages, instant quotes and online deposits brings those bookings home.",
         5,
         "<p>Travellers often find you on a booking platform, then search your name on Google. If your own website is "
         "slow, outdated or has no clear way to book, they go back and book through the platform. You pay commission on "
         "a guest who was looking for you.</p>",
         "<h2>Does your website…</h2>",
         ul("<strong>Show prices</strong>, or make travellers email to ask?",
            "<strong>Work well on a phone</strong> with large photos and slow hotel Wi-Fi?",
            "<strong>Let travellers request a quote or book</strong> in a couple of minutes?",
            "<strong>Rank on Google</strong> for searches like “3-day Maasai Mara safari from Nairobi”?",
            "<strong>Show reviews</strong> from real past travellers?"),
         "<h2>What a tourism revamp includes</h2>",
         ul("<strong>Package pages that sell</strong>: day-by-day itineraries, what is included, prices by season and "
            "group size.",
            "<strong>A quote and booking wizard</strong> that captures dates, travellers and preferences, then sends an "
            "instant estimate.",
            "<strong>Online deposits</strong> by card, M-Pesa or bank transfer.",
            "<strong>Multilingual and multi-currency</strong> options for your main markets.",
            "<strong>WhatsApp on every page</strong>, so travellers can ask before they book.",
            "<strong>Destination guides</strong> written to rank on Google and bring in travellers who are still planning."),
         cta("What if your website took bookings directly?",
             "Send us your site and we will show you where bookings are leaking.",
             "Hi BlackCodeLabs, I would like a revamp of my tourism website."),
         "<p>Every booking request from the new site can flow straight into our ERP, so quotes, deposits and follow-ups "
         "start automatically.</p>",
         hub(N, NAME)),

    post(N, "lead-automation", "tourism-ai-lead-follow-up",
         "AI Lead Follow-Up for Tour Operators: Win the Overseas Enquiry Before Morning",
         "Overseas travellers enquire while you sleep and compare several operators. AI lead follow-up answers in "
         "seconds, sends the right package and keeps following up until they book.",
         5,
         "<p>Most of your best enquiries arrive in someone else's daytime. A family in Texas, a couple in Berlin, a "
         "group in Mumbai. They are comparing three or four operators at once. The first clear, friendly answer "
         "usually wins.</p>",
         "<h2>Ask yourself</h2>",
         ul("<strong>What time does your first reply</strong> to an overnight enquiry go out?",
            "<strong>How many quotes went unanswered</strong> last month, and did anyone chase them?",
            "<strong>Do travellers get the same answer</strong> to the same question from every staff member?",
            "<strong>Where do your next enquiries come from</strong> once the season's adverts end?"),
         "<h2>What AI follow-up does</h2>",
         ul("<strong>Replies in seconds</strong> on WhatsApp and email, in the traveller's language, using your approved "
            "packages and prices.",
            "<strong>Asks the right questions</strong>: dates, group size, budget and interests, then suggests the best package.",
            "<strong>Follows up politely</strong> after a quote, a week before the deposit deadline and before the trip.",
            "<strong>Scores enquiries</strong> so your team spends time on travellers who are ready to book.",
            "<strong>Finds new leads</strong> from public travel forums, groups and partners' channels.",
            "<strong>Hands over to a human</strong> for custom requests, VIPs and anything it is unsure about."),
         cta("What if no enquiry ever waited until morning?",
             "We will show you what it would have done with last week's enquiries.",
             "Hi BlackCodeLabs, I want AI follow-up for my tourism business."),
         hub(N, NAME)),

    post(N, "system-integration", "tourism-systems-integration",
         "Connect Your Booking System, Website, M-Pesa and Email: Integration for Tourism Businesses",
         "Bookings typed twice, deposits matched by hand and availability that is never up to date. See how we connect "
         "the systems a tour operator already uses so data flows on its own.",
         4,
         "<p>A booking arrives on the website. Someone forwards it to reservations. Someone else enters it into the "
         "booking system. A third person checks the bank for the deposit. Three people, one booking, and room for mistakes "
         "at every step.</p>",
         "<h2>What we connect</h2>",
         ul("<strong>Website and booking forms</strong> straight into your booking system or our ERP.",
            "<strong>Payments</strong>: M-Pesa STK Push, card and bank confirmations matched to the right booking.",
            "<strong>Email and WhatsApp</strong>: every message saved against the traveller's booking.",
            "<strong>Availability</strong> from lodges, camps or your own fleet, so quotes are always accurate.",
            "<strong>Accounting</strong>: deposits, balances and supplier payments flowing into your books.",
            "<strong>Reports</strong>: bookings, revenue and margins by package and source, without spreadsheets."),
         cta("What if a booking only had to be entered once?",
             "Tell us which systems you use and we will map the integration for free.",
             "Hi BlackCodeLabs, I want to connect my tourism systems."),
         "<p>We integrate with what you already have whenever possible. If a system has an API or even regular exports, "
         "we can usually connect it.</p>",
         hub(N, NAME)),
]
