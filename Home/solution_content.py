"""Extra, page-specific copy for each solution page (who it is for, how we work, FAQs).

Rendered on the server in templates/Home/solutions_detail.html and mirrored into FAQPage structured data.
Solutions that are not listed here simply show the standard overview.
"""

SOLUTION_EXTRAS = {
    "development": {
        "who": "Businesses that need a website, web platform, online store or mobile app that fits how they actually sell and operate in Kenya: M-Pesa checkout, WhatsApp enquiries, KRA-ready invoicing and a site that loads fast on a phone.",
        "steps": [
            ("Discover", "A free call to understand your customers, your sales process and what the system must do on day one."),
            ("Scope and price", "A written scope with milestones and a fixed price in KES, agreed before any code is written."),
            ("Build and review", "We build in short cycles and show you working screens, so you correct course early."),
            ("Launch and support", "We deploy, train your team, hand over the code and keep the system updated and backed up."),
        ],
        "faq": [
            ("How long does a website or web app take?", "A focused business website usually takes two to four weeks. A custom web platform or store with M-Pesa takes six to twelve weeks, depending on the number of features."),
            ("Will I own the source code?", "Yes. You receive the repository, the hosting accounts and your data, with documentation for handover."),
            ("Can you build for both iPhone and Android?", "Yes. We build mobile apps for iOS and Android from one codebase with React Native, connected to a secure backend."),
        ],
    },
    "automation": {
        "who": "Teams that lose hours every week to copying data between spreadsheets, chasing approvals, sending the same follow-ups or re-typing orders. If a task repeats, we can usually automate it.",
        "steps": [
            ("Map the process", "We follow one task from start to finish and list every manual step, delay and hand-off."),
            ("Pick the quick wins", "We automate the steps that save the most time first, so you see results early."),
            ("Connect your tools", "WhatsApp, email, M-Pesa, spreadsheets, your CRM or accounting software are linked with reliable integrations."),
            ("Monitor and improve", "Alerts tell you when something fails, and we refine the workflow as your business changes."),
        ],
        "faq": [
            ("Which tasks are worth automating?", "Repeating work with clear rules: lead follow-ups, invoice reminders, order confirmations, reports, data entry and approvals."),
            ("Will automation replace my staff?", "No. It removes repetitive work so your team can spend time on customers and decisions that need a person."),
            ("Can it work with the tools we already use?", "Usually yes. We connect to systems with an API, and use scheduled imports or exports when there isn't one."),
        ],
    },
    "data": {
        "who": "Owners and managers who have data in spreadsheets, forms, M-Pesa statements or an app, and want clear answers about sales, customers and costs without waiting for a monthly report.",
        "steps": [
            ("Collect", "We pull data from your systems, files and the web into one clean, secure place."),
            ("Clean and organise", "Duplicates, gaps and inconsistent formats are fixed so the numbers can be trusted."),
            ("Analyse", "We look for the patterns that matter: best customers, slow products, seasonal peaks and risks."),
            ("Show it simply", "Dashboards and reports that update by themselves and read at a glance on a phone."),
        ],
        "faq": [
            ("Do I need a lot of data to start?", "No. Useful dashboards can come from a single sales sheet. More data makes predictions more accurate over time."),
            ("Can you collect data from websites?", "Yes, where it is allowed. We build scrapers and scheduled collectors for public data such as prices, listings and tenders."),
            ("Is my data kept private?", "Yes. Data is stored with access controls and backups, and handled with the Kenya Data Protection Act in mind."),
        ],
    },
    "chatbots": {
        "who": "Businesses that get the same questions all day on WhatsApp, their website or social media, and want instant, accurate replies, order taking and lead capture even outside office hours.",
        "steps": [
            ("List the questions", "We gather the questions customers really ask and the answers your team gives."),
            ("Design the conversation", "Menus, free-text answers and hand-over rules so the bot knows when to bring in a person."),
            ("Connect it", "WhatsApp, your website chat, your product list, bookings and payments."),
            ("Train and tune", "We review real conversations and improve the answers every month."),
        ],
        "faq": [
            ("Can the chatbot work on WhatsApp?", "Yes. We build chatbots on the WhatsApp Business platform, and on your website, with a clear hand-over to your team."),
            ("Can it take orders or bookings?", "Yes. It can collect details, confirm availability, and send an M-Pesa payment request."),
            ("What if the bot can't answer?", "It passes the chat to a person, with the conversation history, so the customer never has to repeat themselves."),
        ],
    },
    "security": {
        "who": "Businesses that handle customer data or M-Pesa payments, run a website or app that attackers could target, or need to show clients and regulators that their data is protected under the Kenya Data Protection Act.",
        "steps": [
            ("Scope", "We agree what is tested (website, API, app, servers) and the rules for testing."),
            ("Test", "Manual testing and scanning against the OWASP Top 10, plus a review of payment and login flows."),
            ("Report", "A plain-language report that ranks each issue by risk and explains how to fix it."),
            ("Fix and retest", "We help fix the findings, then retest to confirm they are closed."),
        ],
        "faq": [
            ("Do you help with ODPC registration and compliance?", "Yes. We review how you collect and store personal data and help you meet Kenya Data Protection Act requirements, including privacy notices and security measures."),
            ("Is testing safe for my live site?", "Yes. We agree the scope and timing first and use careful methods, with a backup in place before we begin."),
            ("Can you review our M-Pesa integration?", "Yes. We review Daraja callbacks, credential storage and transaction checks, which are common weak points."),
        ],
    },
    "infrastructure": {
        "who": "Offices, shops, schools and estates that need networks, structured cabling, POS systems and servers installed properly and supported by the same team that builds software.",
        "steps": [
            ("Site visit", "We inspect the building, the equipment and your needs."),
            ("Design and quote", "A clear layout and itemised price for equipment and labour."),
            ("Install", "Neat cabling, labelled ports, tested connections and documented passwords."),
            ("Support", "Maintenance and call-out support after installation."),
        ],
        "faq": [
            ("Do you supply the equipment?", "Yes, or we install equipment you already own. We quote both ways so you can compare."),
            ("Can you connect a POS to our software?", "Yes. We connect POS and inventory systems to your accounting and reporting."),
            ("Do you work outside Nairobi?", "Yes, by arrangement. Remote support covers most issues wherever you are."),
        ],
    },
    "api": {
        "who": "Companies that need their systems to talk to each other: an app to a backend, a website to M-Pesa or an ERP, or a partner needing safe access to your data.",
        "steps": [
            ("Define the contract", "We agree the endpoints, data formats and who may call them."),
            ("Build securely", "Authentication, rate limits and validation are part of the first version, not an afterthought."),
            ("Document", "Clear documentation and examples so other developers can use the API quickly."),
            ("Monitor", "Logging and alerts show errors and slow requests before users notice."),
        ],
        "faq": [
            ("REST or GraphQL?", "REST suits most business systems. We use GraphQL when many different screens need different slices of the same data."),
            ("Can you integrate third-party APIs?", "Yes: M-Pesa Daraja, payment gateways, SMS, WhatsApp, maps, accounting and courier services."),
            ("How do you keep an API secure?", "Token or key authentication, permission checks, input validation, rate limiting and encrypted connections."),
        ],
    },
    "training": {
        "who": "Teams and individuals who want practical skills in web development, data, automation or cybersecurity, taught on real projects rather than slides.",
        "steps": [
            ("Assess", "We find out what your team already knows and what the job needs."),
            ("Plan the course", "A schedule and outline built around your tools and goals."),
            ("Teach by doing", "Hands-on exercises on real, working examples."),
            ("Follow up", "Assignments, feedback and Q&A support after the sessions."),
        ],
        "faq": [
            ("Do you train companies on-site?", "Yes, at your office in Nairobi or online, for one team or several."),
            ("Do I need prior experience?", "No. We run beginner and intermediate tracks and adjust the pace to the group."),
            ("Will we get materials to keep?", "Yes. You keep the exercises, code and notes from the course."),
        ],
    },
    "cctv-surveillance": {
        "who": "Homes, offices, shops, schools and estates that want cameras installed properly, with recordings that are easy to find and live viewing on a phone.",
        "steps": [
            ("Free site survey", "We walk the property and mark where cameras give the best coverage."),
            ("Quote", "An itemised price for cameras, recorder, storage, cabling and installation."),
            ("Install", "Neat, weatherproof cabling with power backup and a tested recorder."),
            ("Handover", "We set up phone access, show you how to search recordings and offer maintenance."),
        ],
        "faq": [
            ("Can I watch the cameras from my phone?", "Yes. We set up secure live viewing on mobile and PC, including when you are away."),
            ("How long are recordings kept?", "It depends on the storage size. We size the disk for the number of days you want and tell you the result before you buy."),
            ("What if the power goes off?", "We can add a UPS or battery backup so the cameras and recorder keep working."),
        ],
    },
    "access-control": {
        "who": "Offices, clinics, schools, apartment blocks and warehouses that want to control who enters, record attendance and stop shared keys or badges.",
        "steps": [
            ("Plan the doors", "We decide which doors need control and who should have access."),
            ("Choose the readers", "Fingerprint, face, card or PIN, matched to the door and the number of users."),
            ("Install and connect", "Locks, readers and controllers are fitted and linked to your system."),
            ("Enrol and train", "We register your users and show you the reports."),
        ],
        "faq": [
            ("Can it track staff attendance?", "Yes. Entries become time and attendance reports you can export for payroll."),
            ("Can it work with CCTV?", "Yes. Access events can link to camera footage so you can see who entered."),
            ("What happens in a power cut?", "Locks can be set to fail safe or fail secure, and a battery backup keeps readers running."),
        ],
    },
    "graphic-design": {
        "who": "New and growing businesses that need a logo, a consistent brand and professional materials for social media, print and their website.",
        "steps": [
            ("Brief", "We learn about your business, customers and the feeling the brand should give."),
            ("Concepts", "You see design directions and choose the one that fits."),
            ("Refine", "We adjust colours, type and layout until it is right."),
            ("Deliver", "Final files for print and digital, with editable sources."),
        ],
        "faq": [
            ("Do I get the editable files?", "Yes. You receive the source files together with ready-to-use exports."),
            ("How many revisions are included?", "Each package lists its revision rounds. We agree them with you before starting."),
            ("Can you design for my website too?", "Yes. We design the interface, so the brand looks the same online and in print."),
        ],
    },
    "it-support": {
        "who": "Small businesses without an IT department that need reliable Wi-Fi, working computers and printers, POS systems and someone to call when something breaks.",
        "steps": [
            ("Audit", "We check your network, devices and licences and list the risks."),
            ("Fix and tidy", "Slow Wi-Fi, old software and loose cabling are put right."),
            ("Set up support", "A simple plan for on-site visits, remote help and equipment purchases."),
            ("Review", "A regular check-up so small problems don't turn into downtime."),
        ],
        "faq": [
            ("Do you sell computers and printers?", "Yes. We supply, set up and support business hardware, or support equipment you already own."),
            ("Can you fix problems remotely?", "Most software and network issues, yes. We visit on-site for hardware and cabling."),
            ("Can you set up POS for my shop or restaurant?", "Yes. We install the terminals, printers and software, and train your staff."),
        ],
    },
}
