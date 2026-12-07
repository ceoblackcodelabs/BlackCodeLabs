from .kit import gpost, ol, table, ul

C = "Data & Analytics"


def p(*xs):
    return "".join(f"<p>{x}</p>" for x in xs)


def h(x):
    return f"<h2>{x}</h2>"


def key(*xs):
    return "<h2>Key takeaways</h2>" + ul(*xs)


POSTS = [
    gpost(C, "business-dashboard-kpis",
          "Business Dashboards That Get Used: Choosing the Right KPIs and Designing for Decisions",
          "Most dashboards are opened once and forgotten. Learn how to choose KPIs that drive decisions, design dashboards "
          "people actually use, and avoid vanity metrics.",
          p("Dashboards fail for a simple reason: they show what is easy to measure rather than what people need to decide. "
            "A wall of charts looks impressive in a demo and is ignored by Monday. A good dashboard answers a small number "
            "of questions, for a specific person, at the moment they need to act."),
          h("Start with decisions, not data"),
          p("Before choosing a single chart, ask each audience what decisions they make weekly. A sales manager decides "
            "where to focus the team. A finance lead decides what to chase. A founder decides where to invest. Each "
            "decision suggests the few numbers that matter."),
          table(["Audience", "Decision", "KPIs that help"],
                ["Owner / CEO", "Are we growing profitably?", "Revenue, gross margin, cash position, new customers"],
                ["Sales manager", "Where should the team focus?", "Pipeline by stage, conversion rate, follow-ups overdue"],
                ["Operations", "Are we delivering on time?", "Orders fulfilled, delays, backlog"],
                ["Finance", "What needs collecting?", "Receivables by age, payments received, overdue invoices"],
                ["Marketing", "Which channels work?", "Leads and customers by source, cost per lead"]),
          h("Leading vs lagging indicators"),
          p("Revenue tells you what already happened. Leading indicators, such as new enquiries, demos booked or quotes "
            "sent, tell you what is about to happen while you can still change it. Every dashboard should mix both."),
          h("Design principles"),
          ol("<strong>Five to seven numbers per view.</strong> More than that and nothing stands out.",
             "<strong>Compare to something:</strong> last month, the same month last year, or a target. A number alone means little.",
             "<strong>Put the most important number top-left</strong>, where eyes land first.",
             "<strong>Use the right chart:</strong> lines for trends, bars for comparisons, tables for detail. Avoid pie charts "
             "with many slices and 3D effects.",
             "<strong>Show freshness:</strong> “Updated 10 minutes ago” builds trust.",
             "<strong>Make every number drillable</strong> to the records behind it."),
          h("Avoid vanity metrics"),
          p("Page views, follower counts and total registered users feel good but rarely drive decisions. Ask of each "
            "metric: if this number doubled or halved, what would we do differently? If the answer is nothing, remove it."),
          h("Get the data right first"),
          p("A dashboard is only as trustworthy as its data. Agree on definitions, such as what counts as an active "
            "customer or when revenue is recognised, and write them down. One wrong number destroys confidence in all the others."),
          key("Design each dashboard for one audience and their decisions.", "Mix leading and lagging indicators.",
              "Always show comparisons and data freshness.", "Remove metrics that do not change behaviour."),
          faqs=[("Which tool should we use for dashboards?",
                 "Tools like Metabase, Power BI, Looker Studio or a custom dashboard in your system all work. Data quality "
                 "and design matter more than the tool."),
                ("How often should dashboards update?",
                 "As often as decisions are made. Daily is enough for most; operations may need near real time."),
                ("Can dashboards pull from M-Pesa and our accounting system?",
                 "Yes, with integrations that bring data into one place first.")]),

    gpost(C, "data-driven-decisions-sme",
          "How Small Businesses Can Become Data-Driven Without a Data Team",
          "You do not need data scientists to make better decisions. A practical path for SMEs: collect the right data, "
          "keep it clean, build simple reports and create a weekly habit of using them.",
          p("“Data-driven” sounds like something for banks and tech giants. In reality, small businesses often have the "
            "most to gain: a single insight about which product earns money, which customers churn or which salesperson "
            "converts best can change the whole year. And you can get there without hiring a data team."),
          h("Step 1: Capture data where work happens"),
          p("Most SMEs lose data because it lives in WhatsApp chats, notebooks and memory. Move key activities into "
            "systems that record them automatically: a CRM for enquiries, a POS or ERP for sales, accounting software for "
            "money. Every sale, enquiry and payment should leave a trace."),
          h("Step 2: Keep it clean"),
          ul("Use dropdowns instead of free text for things like product, branch and lead source.",
             "Make important fields required.", "Use one customer record per customer, matched by phone number.",
             "Review and fix data monthly; small errors compound."),
          h("Step 3: Start with five questions"),
          ol("Which products or services make the most profit, not just revenue?",
             "Where do our best customers come from?",
             "How many enquiries become customers, and how fast?",
             "Who owes us money, and for how long?",
             "Which customers have stopped buying?"),
          h("Step 4: Build simple, automatic reports"),
          p("A weekly email with five numbers is more valuable than a sophisticated dashboard nobody opens. Automate the "
            "reports so they arrive without anyone preparing them, which removes the excuse to skip them."),
          h("Step 5: Make it a habit"),
          p("Hold a 30-minute weekly review: look at the numbers, ask what changed and why, and agree on one action. Over "
            "a few months, decisions shift from gut feeling to evidence, and the team starts asking for better data themselves."),
          h("What it looks like in practice"),
          table(["Business", "Insight", "Action"],
                ["Retail shop", "Two product lines earn most of the profit", "Give them more shelf space and promotion"],
                ["Tour company", "Quotes followed up within an hour convert far better", "Automate instant follow-ups"],
                ["School", "Most enrolments come from referrals", "Start a parent referral programme"],
                ["Clinic", "Many first-time patients never return", "Add follow-up reminders"]),
          key("Capture data automatically where work happens.", "Keep data clean with structure and regular checks.",
              "Start with a few high-value questions.", "Automate reports and review them weekly."),
          faqs=[("Do we need expensive software?",
                 "No. Many businesses start with their existing systems and a simple reporting tool."),
                ("How long until we see value?",
                 "Often within the first month, as soon as you can see numbers that were invisible before."),
                ("Can you connect our systems for reporting?",
                 "Yes. We integrate POS, accounting, M-Pesa and CRM data into one reporting view.")]),

    gpost(C, "data-warehouse-explained",
          "Data Warehouses Explained: Bringing All Your Business Data Into One Place",
          "A data warehouse combines data from sales, finance, marketing and operations so you can report across all of "
          "it. Learn how warehouses work, ETL vs ELT, and when your business needs one.",
          p("As businesses grow, data scatters across systems: the POS, the accounting software, the CRM, M-Pesa "
            "statements, spreadsheets and marketing tools. Each has its own reports, and none can answer questions that "
            "span them, like “what is the lifetime value of customers who came from Facebook ads?” A data warehouse solves "
            "this by bringing everything together."),
          h("What a data warehouse is"),
          p("A data warehouse is a database designed for analysis rather than day-to-day transactions. It stores history, "
            "combines data from many sources and is optimised for large queries. Popular options include BigQuery, "
            "Snowflake, Amazon Redshift and, for smaller volumes, a well-designed PostgreSQL database."),
          h("How data gets there: ETL and ELT"),
          ul("<strong>ETL</strong> (extract, transform, load): data is cleaned and reshaped before loading.",
             "<strong>ELT</strong> (extract, load, transform): raw data is loaded first, then transformed inside the "
             "warehouse with SQL. This is now the most common approach because warehouses are powerful and raw data stays "
             "available for new questions."),
          h("A typical modern setup"),
          ol("<strong>Connectors</strong> copy data from each source on a schedule.",
             "<strong>Raw tables</strong> keep an untouched copy.",
             "<strong>Transformation models</strong> (often written in SQL with a tool like dbt) clean, join and define metrics.",
             "<strong>BI tools</strong> such as Metabase, Power BI or Looker Studio sit on top for dashboards and exploration."),
          h("Design for analysis"),
          p("Warehouses are usually organised around facts (events such as sales or payments) and dimensions (descriptions "
            "such as customer, product, date and branch). This “star schema” makes questions easy to ask and fast to answer."),
          h("Do you need one yet?"),
          table(["Sign", "Meaning"],
                ["Reports require exporting and merging spreadsheets", "Yes, time to centralise"],
                ["Different teams report different numbers", "Yes, you need one source of truth"],
                ["Reports slow down your live system", "Yes, separate analytics from operations"],
                ["One system holds almost all your data", "Probably not yet; use its reporting"]),
          key("A warehouse combines data from all your systems for analysis.", "ELT with SQL transformations is today's standard.",
              "Organise data into facts and dimensions.", "Start when spreadsheets and conflicting numbers slow you down."),
          faqs=[("Is a data warehouse expensive?",
                 "Cloud warehouses charge for storage and queries; for small and medium volumes, costs are usually modest."),
                ("How is it different from a data lake?",
                 "A lake stores raw files of any type cheaply; a warehouse stores structured data ready for analysis. Many "
                 "setups use both."),
                ("How long does it take to set up?",
                 "A first version with a few key sources can often be built in a few weeks.")]),

    gpost(C, "data-quality-guide",
          "Data Quality: Why Your Reports Don't Match and How to Fix It",
          "Duplicate customers, missing fields and conflicting numbers undermine every report. Learn the dimensions of "
          "data quality and a practical process to clean up and stay clean.",
          p("If your team argues about whose numbers are right, you have a data quality problem. It is one of the most "
            "common and costly issues in business systems: bad data leads to wrong decisions, wasted marketing, unhappy "
            "customers and reports nobody trusts."),
          h("The six dimensions of data quality"),
          table(["Dimension", "Question", "Example problem"],
                ["Accuracy", "Is it correct?", "Wrong phone number"],
                ["Completeness", "Is anything missing?", "Sales without a branch"],
                ["Consistency", "Does it match across systems?", "Different totals in CRM and accounts"],
                ["Uniqueness", "Are there duplicates?", "Same customer entered three times"],
                ["Timeliness", "Is it up to date?", "Stock levels from last week"],
                ["Validity", "Does it follow the rules?", "Dates in the future, negative quantities"]),
          h("Where bad data comes from"),
          ul("Free-text fields where dropdowns should be.", "Manual retyping between systems.",
             "No validation on forms.", "Imports from spreadsheets without checks.",
             "Unclear definitions, such as what “active customer” means."),
          h("A practical clean-up process"),
          ol("<strong>Profile:</strong> measure how many records are missing fields, duplicated or invalid.",
             "<strong>Prioritise:</strong> fix the fields that drive decisions and customer contact first.",
             "<strong>Clean:</strong> merge duplicates (matching on phone or email), standardise formats, fill gaps.",
             "<strong>Prevent:</strong> add validation, required fields, dropdowns and integrations that remove retyping.",
             "<strong>Monitor:</strong> automated checks that alert you when quality drops."),
          h("Phone numbers: a Kenyan special case"),
          p("Customers type numbers as 07…, 7…, +2547… or 2547…, and newer 01… numbers add to the mix. Normalise every "
            "number to one format, such as 2547XXXXXXXX, when it is saved. It instantly reduces duplicates and makes SMS, "
            "WhatsApp and M-Pesa matching reliable."),
          h("Agree on definitions"),
          p("Create a short data dictionary: each key metric, how it is calculated and which system is the source of truth. "
            "It ends most arguments before they start."),
          key("Measure quality across accuracy, completeness, consistency, uniqueness, timeliness and validity.",
              "Fix at the source with validation and integrations.", "Normalise phone numbers and identifiers.",
              "Write down metric definitions."),
          faqs=[("Can data cleaning be automated?",
                 "Much of it: format standardisation, duplicate detection and validation. Some cases still need human judgement."),
                ("How often should we check data quality?",
                 "Automated checks daily or weekly, and a deeper review quarterly."),
                ("Can you clean our customer database?",
                 "Yes. We de-duplicate, standardise and set up rules so it stays clean.")]),

    gpost(C, "customer-churn-analysis",
          "Customer Churn Analysis: Find Out Who Is Leaving and Why",
          "Keeping customers is cheaper than finding new ones. Learn how to measure churn, spot early warning signs, run "
          "cohort analysis and act before customers leave.",
          p("Every business loses customers. The question is how many, which ones and why. Churn analysis turns that "
            "vague worry into numbers you can act on, and because winning a new customer usually costs far more than "
            "keeping one, even a small improvement in retention has a big effect on profit."),
          h("Measuring churn"),
          p("For subscription businesses, churn is the share of customers who cancel in a period. For businesses without "
            "subscriptions, such as shops, clinics or tour operators, define an inactive customer, for example someone who "
            "has not bought in 90 days or twice their usual interval, and track how many cross that line."),
          h("Cohort analysis"),
          p("Group customers by the month they joined and track what share are still active one, three, six and twelve "
            "months later. Cohorts show whether retention is improving over time and reveal problems hidden in averages, "
            "such as a bad onboarding month or a pricing change."),
          h("Early warning signs"),
          ul("Declining purchase frequency or order size.", "Fewer logins or less use of key features.",
             "Support complaints or negative feedback.", "Late payments.", "No response to recent messages."),
          h("Finding the why"),
          ol("Ask: short exit surveys and calls with lost customers.", "Segment: compare churn by product, channel, region and plan.",
             "Look at the journey: where did churned customers struggle?", "Check competitors: price, features or service gaps."),
          h("Acting on it"),
          table(["Signal", "Action"],
                ["Customer has not bought in their usual interval", "Personal message or a relevant offer"],
                ["Low feature use after sign-up", "Onboarding help or a training call"],
                ["Complaint logged", "Fast follow-up from a manager"],
                ["Contract renewal approaching", "Review meeting showing value delivered"]),
          p("Automate the detection and the first response, so no at-risk customer is missed, while keeping a human in the "
            "loop for your most valuable accounts."),
          key("Define inactivity if you do not have subscriptions.", "Use cohorts to see trends hidden by averages.",
              "Watch leading signals, not just cancellations.", "Automate alerts and first responses."),
          faqs=[("What is a good churn rate?",
                 "It varies widely by industry and model. Track your own trend and aim to improve it steadily."),
                ("Can AI predict churn?",
                 "Yes. Models can score each customer's risk, but simple rules based on behaviour already catch most cases."),
                ("Can you set up churn alerts in our system?",
                 "Yes. We build alerts and automated win-back messages into CRMs and ERPs.")]),

    gpost(C, "sql-for-business-analysts",
          "SQL for Business Analysts: The 10 Queries That Answer Most Business Questions",
          "SQL is the most useful data skill for analysts and managers. Learn the essential patterns, from totals and "
          "trends to cohorts and rankings, with plain-language explanations.",
          p("Spreadsheets break at a few hundred thousand rows and make it easy to introduce silent errors. SQL, the "
            "language of databases, handles millions of rows, is repeatable and is surprisingly readable. Most business "
            "questions are answered with a handful of patterns."),
          h("The essential patterns"),
          ol("<strong>Totals and counts:</strong> <code>SELECT COUNT(*), SUM(amount) FROM sales</code>.",
             "<strong>Filtering:</strong> add <code>WHERE</code> to restrict by date, branch or status.",
             "<strong>Grouping:</strong> <code>GROUP BY branch</code> gives totals per branch.",
             "<strong>Trends:</strong> group by month with a date function to see revenue over time.",
             "<strong>Joins:</strong> combine sales with customers or products using <code>JOIN</code>.",
             "<strong>Top N:</strong> <code>ORDER BY total DESC LIMIT 10</code> for best products or customers.",
             "<strong>Conditional counts:</strong> <code>COUNT(*) FILTER (WHERE status = 'paid')</code> or CASE expressions.",
             "<strong>Running totals and rankings:</strong> window functions like <code>SUM() OVER</code> and <code>RANK()</code>.",
             "<strong>First and last events:</strong> <code>MIN(created_at)</code> per customer for acquisition dates.",
             "<strong>Cohorts:</strong> combine first purchase month with later activity to track retention."),
          h("A worked example"),
          p("Question: which five products earned the most profit last quarter? The query joins sales lines to products, "
            "filters to the quarter, calculates revenue minus cost per line, groups by product and sorts by profit. Once "
            "written, it can be saved and rerun every quarter in seconds."),
          h("Habits of good analysts"),
          ul("Check totals against a trusted source before sharing.", "Watch for duplicated rows after joins.",
             "Be explicit about time zones and date boundaries.", "Comment complex queries.",
             "Use a read-only replica so analysis never slows the live system."),
          h("Where to practise"),
          p("Use a copy of your own business data, or free sample databases. Many BI tools let you write SQL and turn "
            "results into charts directly, which makes learning practical."),
          key("A few patterns answer most questions.", "Joins and grouping are the core skills.",
              "Window functions unlock rankings, running totals and cohorts.", "Validate results before sharing."),
          faqs=[("Is SQL hard to learn?",
                 "The basics take a few days of practice. Most analysts become productive within weeks."),
                ("Can non-technical managers use SQL?",
                 "Many do. Even reading queries helps you understand and trust reports."),
                ("Should analysts query the live database?",
                 "Preferably not. Use a replica or warehouse to protect performance.")]),

    gpost(C, "predictive-analytics-sales-forecasting",
          "Sales Forecasting and Predictive Analytics: Planning With More Than Gut Feeling",
          "Forecasting helps you plan stock, staff and cash. Learn the main forecasting methods, from simple moving "
          "averages to machine learning, and how to build forecasts you can trust.",
          p("Every business forecasts, even if it is just the owner's instinct about next month. Formal forecasting makes "
            "those expectations explicit, measurable and better over time. It helps you order the right stock, staff "
            "correctly, manage cash and set realistic targets."),
          h("Methods, from simple to advanced"),
          table(["Method", "How it works", "Good for"],
                ["Moving average", "Average of recent periods", "Stable demand"],
                ["Seasonal naive", "Same period last year, adjusted for growth", "Strong seasonality"],
                ["Exponential smoothing", "Weights recent data more heavily", "Trends and seasons"],
                ["Pipeline-based", "Open deals × probability of closing", "B2B sales"],
                ["Machine learning", "Learns from many factors", "Many products, rich data"]),
          h("Factors to include"),
          ul("Seasonality: holidays, school calendars, harvest seasons, month-end paydays.",
             "Promotions and price changes.", "Marketing spend.", "Economic conditions and exchange rates.",
             "Weather, for some businesses.", "Known events, such as a new branch opening."),
          h("Building a forecast you can trust"),
          ol("Start simple; a seasonal baseline often beats complex models.", "Test on past data: forecast last year and compare with what happened.",
             "Measure error with a clear metric, such as average percentage error.", "Forecast ranges, not single numbers.",
             "Update regularly as new data arrives.", "Combine the model with human judgement for known events."),
          h("Using forecasts well"),
          p("A forecast is a planning tool, not a promise. Use it to set stock levels, staffing rosters and cash plans, and "
            "review it monthly. When reality differs, investigate why; the gap often reveals something important about "
            "your customers or market."),
          key("Begin with simple methods and add complexity only if it improves accuracy.", "Account for seasonality and promotions.",
              "Forecast ranges and measure accuracy.", "Review and update monthly."),
          faqs=[("How much history do we need?",
                 "At least one full year to capture seasonality; two or more is better."),
                ("Is machine learning always better?",
                 "No. For many small businesses, simple seasonal methods are just as accurate and easier to explain."),
                ("Can forecasting be built into our ERP?",
                 "Yes. We build forecasts that feed stock planning and dashboards directly.")]),

    gpost(C, "mpesa-transaction-analytics",
          "M-Pesa Transaction Analytics: Turning Payment Data Into Business Insight",
          "Your M-Pesa statements hold a detailed record of customer behaviour. Learn how to collect, reconcile and analyse "
          "M-Pesa payments to understand customers, cash flow and growth.",
          p("For many Kenyan businesses, M-Pesa is the main way customers pay. Every transaction records who paid, how much "
            "and exactly when. Most businesses use this data only to confirm payments. Analysed properly, it reveals "
            "patterns in customer behaviour and cash flow that are hard to see any other way."),
          h("Getting the data"),
          ul("<strong>Daraja API callbacks</strong> record each payment in your system in real time.",
             "<strong>Statement exports</strong> can be imported for historical analysis.",
             "<strong>Account references</strong> (bill reference numbers) link payments to invoices, customers or orders."),
          h("Reconciliation first"),
          p("Before analysis, every payment should be matched to a customer and an invoice or order. Automatic matching on "
            "the account reference and phone number handles most cases; a short exceptions list covers the rest. Clean "
            "reconciliation is also what makes accounting and KRA reporting easier."),
          h("Questions M-Pesa data can answer"),
          ol("What time of day and day of the month do customers pay? (Plan staffing and promotions.)",
             "How quickly do customers pay after an invoice? (Improve collections.)",
             "Which customers pay regularly, and who has slowed down? (Spot churn early.)",
             "How does cash flow vary across the month? (Plan supplier payments.)",
             "What share of revenue comes from repeat customers?",
             "Which branches or tills perform best?"),
          h("Visualising it"),
          table(["View", "Insight"],
                ["Payments by hour and weekday heatmap", "Peak times for staffing and offers"],
                ["Days-to-pay distribution", "Collection performance"],
                ["Repeat payer rate by month", "Loyalty trend"],
                ["Daily cash in vs commitments", "Cash flow planning"]),
          h("Privacy and security"),
          p("Payment data includes names and phone numbers, which are personal data under the Data Protection Act. Restrict "
            "access, keep it secure, and use it for legitimate business purposes your customers would expect."),
          key("Capture M-Pesa payments automatically through the API.", "Reconcile before you analyse.",
              "Analyse timing, speed of payment and repeat behaviour.", "Protect payment data as personal data."),
          faqs=[("Can we analyse old statements?",
                 "Yes. Statement exports can be imported and matched for historical analysis."),
                ("Does this work for Paybill and Till numbers?",
                 "Yes, both can feed payments into your system and reports."),
                ("Can you build this for us?",
                 "Yes. We integrate M-Pesa, reconcile automatically and build the dashboards.")]),

    gpost(C, "google-analytics-4-guide",
          "Google Analytics 4 for Business Owners: Setting It Up and Reading What Matters",
          "GA4 is powerful but confusing. A practical guide to setting it up correctly, tracking conversions that matter, "
          "and reading the reports that tell you how your website performs.",
          p("Google Analytics 4 (GA4) is free and installed on millions of websites, yet most owners never get useful "
            "answers from it. The reason is usually setup: without conversions defined, GA4 tells you how many people "
            "visited but not whether the site is doing its job."),
          h("Setup essentials"),
          ol("Install GA4 through Google Tag Manager or directly on every page.",
             "Turn on enhanced measurement for scrolls, outbound clicks and file downloads.",
             "Exclude internal traffic from your office and team.",
             "Set data retention to the maximum allowed.",
             "Link Google Search Console and Google Ads.",
             "Add a cookie consent banner where required."),
          h("Define conversions (key events)"),
          p("Decide what success looks like and track it: a contact form submitted, a WhatsApp button clicked, a quote "
            "requested, a demo booked, a purchase completed. Mark these as key events so GA4 reports them against every "
            "channel and page."),
          h("Reports worth reading"),
          table(["Report", "What it tells you"],
                ["Traffic acquisition", "Which channels bring visitors and conversions"],
                ["Pages and screens", "Which pages people view and engage with"],
                ["Landing pages", "Where visits start and which convert"],
                ["Key events by source", "Which marketing actually produces leads"],
                ["Tech overview", "Devices and browsers, crucial for mobile-heavy audiences"]),
          h("Use UTM parameters"),
          p("Tag links in campaigns, emails, WhatsApp broadcasts and social posts with UTM parameters so GA4 knows exactly "
            "where visitors came from. Without them, a lot of traffic appears as “direct” and your marketing looks less "
            "effective than it is."),
          h("Common mistakes"),
          ul("No conversions defined.", "Counting your own team's visits.", "Judging success by page views.",
             "Ignoring mobile performance.", "Never connecting Search Console."),
          key("Set up GA4 properly and exclude internal traffic.", "Track the actions that matter as key events.",
              "Tag campaign links with UTMs.", "Focus on conversions by channel and landing page."),
          faqs=[("Is GA4 compliant with data protection rules?",
                 "It can be, with consent where required, IP handling and a clear privacy policy."),
                ("Why don't GA4 numbers match our CRM?",
                 "Ad blockers, consent choices and different definitions cause gaps. Use trends, not exact matches."),
                ("Can you set up GA4 and conversion tracking?",
                 "Yes. We configure tracking, conversions and a simple dashboard for your team.")]),

    gpost(C, "data-visualization-best-practices",
          "Data Visualisation Best Practices: Charts That Make the Point Clearly",
          "The wrong chart hides insight; the right one makes it obvious. Learn which chart to use for which question, "
          "how to use colour, and the mistakes that make charts misleading.",
          p("A good chart lets someone understand a pattern in seconds. A bad one confuses, misleads or gets ignored. "
            "The difference rarely comes from the tool; it comes from a few principles anyone can learn."),
          h("Choose the chart by the question"),
          table(["Question", "Best chart"],
                ["How has it changed over time?", "Line chart"],
                ["How do categories compare?", "Bar chart (horizontal if labels are long)"],
                ["What is the breakdown of a whole?", "Stacked bar, or a pie with very few slices"],
                ["How are two values related?", "Scatter plot"],
                ["How is a value distributed?", "Histogram or box plot"],
                ["Where is activity concentrated?", "Heatmap or map"],
                ["What is the exact number?", "A table or a single big number"]),
          h("Principles"),
          ol("<strong>One message per chart</strong>, stated in the title: “Mobile sales overtook desktop in March”.",
             "<strong>Start bar charts at zero</strong>; truncated axes exaggerate differences.",
             "<strong>Use colour with purpose</strong>: grey for context, one accent colour for what matters.",
             "<strong>Label directly</strong> instead of relying on legends.",
             "<strong>Remove clutter</strong>: heavy gridlines, borders, 3D effects and decorative images.",
             "<strong>Sort bars</strong> by value unless order has meaning.",
             "<strong>Be accessible</strong>: do not rely on red versus green alone; check contrast."),
          h("Common ways charts mislead"),
          ul("Truncated or inconsistent axes.", "Dual axes that imply relationships that are not there.",
             "Cherry-picked time ranges.", "Area or bubble sizes that do not match values.",
             "Too many categories, making nothing readable."),
          h("Dashboards are charts in context"),
          p("On a dashboard, consistency matters as much as individual charts: same colours for the same meaning, aligned "
            "time ranges and a clear reading order. The goal is that a busy manager can scan it in under a minute."),
          key("Pick the chart from the question you are answering.", "Make one point per chart and say it in the title.",
              "Use colour sparingly and accessibly.", "Avoid truncated axes and other distortions."),
          faqs=[("Are pie charts always bad?",
                 "Not always; with two or three slices they are fine. Beyond that, bars are clearer."),
                ("Which tools make good charts?",
                 "Most BI tools and libraries do, if you apply these principles."),
                ("Can you design dashboards for our team?",
                 "Yes. We design and build dashboards around your decisions.")]),

    gpost(C, "real-time-analytics",
          "Real-Time Analytics: When Your Business Needs Live Data, and When It Doesn't",
          "Live dashboards are exciting, but expensive to build and run. Learn which decisions genuinely need real-time "
          "data, the architectures behind it, and cheaper alternatives.",
          p("“Can we see it live?” is one of the most common requests in analytics projects. Sometimes the answer should "
            "be yes. Often, data that is a few minutes or hours old supports exactly the same decisions at a fraction of "
            "the cost and complexity."),
          h("When real time matters"),
          ul("Fraud detection and payment monitoring.", "Fleet and delivery tracking.", "Stock levels during flash sales.",
             "Operations centres monitoring systems and incidents.", "Live events, betting and trading."),
          h("When it does not"),
          ul("Monthly financial reporting.", "Marketing performance (daily is plenty).", "Strategic dashboards for leadership.",
             "Most sales reporting."),
          p("A useful test: if someone saw a change right now, would they act within minutes? If not, near-real-time or "
            "daily data is enough."),
          h("How real-time analytics works"),
          ol("Events are captured as they happen (a payment, an order, a GPS ping).",
             "They flow through a stream or queue (for example Kafka, Redis Streams or a cloud queue).",
             "A processor aggregates them (counts per minute, running totals, anomaly checks).",
             "Results are pushed to dashboards or alerts via WebSockets or a fast database."),
          h("Cheaper alternatives"),
          table(["Approach", "Freshness", "Complexity"],
                ["Scheduled refresh", "Every 5–60 minutes", "Low"],
                ["Incremental loads", "Minutes", "Low to medium"],
                ["Alerts on thresholds", "Instant for what matters", "Low"],
                ["Full streaming", "Seconds", "High"]),
          p("Often the best solution is regular dashboards plus instant alerts for the few events that need immediate "
            "action, such as a large payment failing or stock running out."),
          key("Real time is worth it only when someone acts within minutes.", "Scheduled refreshes cover most needs.",
              "Instant alerts often beat live dashboards.", "Streaming adds cost and complexity; use it deliberately."),
          faqs=[("Is real-time analytics expensive?",
                 "Streaming systems cost more to build and run. Near-real-time refreshes are much cheaper."),
                ("Can dashboards update without refreshing the page?",
                 "Yes, using WebSockets or periodic polling."),
                ("Can you build live tracking dashboards?",
                 "Yes. We build live dashboards for fleets, payments and operations.")]),

    gpost(C, "ai-data-analysis-business",
          "Using AI for Data Analysis: What Works Today for Business Teams",
          "AI tools can now summarise reports, answer questions in plain language and spot anomalies. Learn where AI "
          "genuinely helps data analysis, where it fails, and how to use it safely.",
          p("Large language models have made it possible to ask questions about data in plain English and get charts and "
            "explanations back. Used well, this makes analysis faster and opens it up to people who do not write SQL. "
            "Used carelessly, it produces confident answers that are simply wrong."),
          h("Where AI helps today"),
          ul("<strong>Natural language questions</strong>: “What were sales by branch last month?” translated into a query.",
             "<strong>Summaries</strong>: turning a weekly report into a short narrative of what changed.",
             "<strong>Anomaly detection</strong>: flagging unusual transactions, drops or spikes.",
             "<strong>Classifying text</strong>: sorting customer feedback, support tickets or enquiries by topic and sentiment.",
             "<strong>Writing and explaining SQL</strong> for analysts.",
             "<strong>Data cleaning</strong>: standardising names, categories and addresses."),
          h("Where it fails"),
          ul("When definitions are ambiguous: “revenue” may mean different things to different teams.",
             "On data it cannot see or does not understand.", "With complex joins across poorly documented tables.",
             "When nobody checks the output."),
          h("Using AI safely"),
          ol("Give it a well-documented, clean dataset or semantic layer with clear metric definitions.",
             "Show the query or method behind every answer so it can be checked.",
             "Keep humans responsible for decisions.", "Protect personal data; do not paste customer records into public tools.",
             "Start with internal, low-risk use cases."),
          h("A practical first project"),
          p("Automatically summarise customer feedback or enquiries each week: categorise them, count themes, and highlight "
            "new issues. It is low risk, saves hours of reading and often surfaces insights quickly."),
          key("AI makes analysis faster and more accessible.", "It depends on clean, well-defined data.",
              "Always make methods visible and verify results.", "Protect personal data."),
          faqs=[("Will AI replace data analysts?",
                 "It changes the job: less time writing routine queries, more time on judgement and communication."),
                ("Is it safe to upload business data to AI tools?",
                 "Only with tools and agreements that protect your data. Avoid pasting personal data into public tools."),
                ("Can you build AI analysis into our system?",
                 "Yes. We build AI features such as natural language reporting and feedback analysis.")]),

    gpost(C, "data-governance-small-business",
          "Data Governance for Growing Businesses: Ownership, Access and Trust",
          "Data governance sounds bureaucratic, but a lightweight version prevents chaos as you grow. Learn how to assign "
          "ownership, control access, define metrics and stay compliant.",
          p("Data governance means agreeing who owns which data, who can access it, how it is defined and how long it is "
            "kept. In large organisations it can become heavy. For growing businesses, a lightweight version prevents "
            "the classic problems: conflicting numbers, leaked data and nobody knowing which spreadsheet is current."),
          h("The essentials"),
          table(["Area", "Lightweight practice"],
                ["Ownership", "Each key dataset (customers, sales, stock) has a named owner"],
                ["Definitions", "A one-page data dictionary for key metrics"],
                ["Access", "Role-based access; personal data only for those who need it"],
                ["Quality", "Validation at entry and regular checks"],
                ["Retention", "Clear rules for how long data is kept"],
                ["Compliance", "Records of what personal data is held and why"]),
          h("Why ownership matters"),
          p("When everyone owns data, nobody does. A named owner decides definitions, approves changes and fixes quality "
            "issues. It does not need to be a full-time role; it is a responsibility attached to an existing job."),
          h("Access control"),
          ul("Give access by role, not by request-by-request favours.", "Separate read and edit rights.",
             "Mask or restrict sensitive fields such as ID numbers and health information.", "Review access when people change roles or leave.",
             "Log access to sensitive data."),
          h("Retention and deletion"),
          p("Keeping data forever increases risk and cost. Define how long each type of data is needed for business, tax "
            "and legal reasons, then archive or delete it automatically. The Data Protection Act requires that personal "
            "data is not kept longer than necessary."),
          h("Start in a week"),
          ol("List your key datasets and assign owners.", "Write definitions for your top ten metrics.",
             "Review who has access to customer data.", "Set retention rules for personal data.",
             "Schedule a quarterly review."),
          key("Assign owners to key datasets.", "Define metrics once and share them.",
              "Control access by role, especially for personal data.", "Delete what you no longer need."),
          faqs=[("Is data governance only for big companies?",
                 "No. Small companies benefit most from setting good habits early."),
                ("How does this relate to the Data Protection Act?",
                 "Good governance makes compliance much easier: you know what you hold, why, and who can see it."),
                ("Can systems enforce these rules?",
                 "Yes. Role-based access, audit logs and retention rules can be built into your systems.")]),

    gpost(C, "ab-testing-guide",
          "A/B Testing for Websites and Apps: How to Run Experiments That Give Real Answers",
          "A/B testing replaces opinions with evidence. Learn how to form hypotheses, calculate sample sizes, avoid common "
          "statistical mistakes, and decide what to test first.",
          p("Should the button say “Get a quote” or “Talk to us”? Should pricing show monthly or yearly first? Teams can "
            "debate for weeks. An A/B test settles it by showing each version to a random half of visitors and measuring "
            "which performs better."),
          h("How it works"),
          ol("Form a hypothesis: “Showing prices upfront will increase enquiries because visitors qualify themselves.”",
             "Choose one primary metric, such as form submissions.", "Split traffic randomly between version A and B.",
             "Run until you reach the planned sample size.", "Analyse, decide and document."),
          h("Sample size matters"),
          p("Small differences need lots of visitors to detect reliably. If your page converts at 3% and you hope to see "
            "a 10% improvement, you may need tens of thousands of visitors per version. Use a sample size calculator "
            "before starting; if you cannot reach the number, test bolder changes instead."),
          h("Common mistakes"),
          ul("<strong>Stopping early</strong> as soon as one version looks ahead. Early results swing wildly.",
             "<strong>Testing too many things at once</strong> without enough traffic.",
             "<strong>Changing the test mid-way.</strong>", "<strong>Ignoring segments</strong>: a change may help mobile but hurt desktop.",
             "<strong>Measuring the wrong thing</strong>: clicks instead of sales."),
          h("What to test first"),
          table(["Area", "Examples"],
                ["Headlines and value propositions", "Benefit-led vs feature-led"],
                ["Calls to action", "Wording, placement, colour contrast"],
                ["Forms", "Fewer fields, multi-step vs single page"],
                ["Pricing pages", "Plan order, annual vs monthly default"],
                ["Trust signals", "Testimonials, logos, guarantees"]),
          h("When not to A/B test"),
          p("With low traffic, tests take months. In that case, use qualitative research, such as user interviews and "
            "session recordings, and make well-reasoned changes, measuring before and after."),
          key("Start with a hypothesis and one primary metric.", "Calculate sample size before you begin.",
              "Never stop early because one version looks ahead.", "Use qualitative research when traffic is low."),
          faqs=[("How long should a test run?",
                 "Until it reaches the planned sample size and covers at least one or two full weekly cycles."),
                ("Which tools can we use?",
                 "Many experimentation tools exist, and tests can also be built directly into your app."),
                ("Can you help us design experiments?",
                 "Yes. We help plan, build and analyse experiments.")]),

    gpost(C, "inventory-analytics-retail",
          "Inventory Analytics: Stop Running Out of Bestsellers and Overstocking Slow Movers",
          "Stock ties up cash. Learn the key inventory metrics, ABC analysis, reorder points and how analytics helps "
          "retailers and distributors keep the right stock at the right time.",
          p("For retailers, wholesalers and distributors, inventory is usually the biggest use of cash. Too little stock "
            "and you lose sales; too much and money sits on shelves, products expire and storage costs rise. Inventory "
            "analytics finds the balance."),
          h("Key metrics"),
          table(["Metric", "What it tells you"],
                ["Stock turnover", "How many times stock sells through in a period"],
                ["Days of inventory", "How long current stock will last"],
                ["Stockout rate", "How often items are unavailable when wanted"],
                ["Sell-through rate", "Share of received stock that sold"],
                ["Gross margin return on inventory", "Profit earned per shilling invested in stock"],
                ["Dead stock", "Items with no sales in a set period"]),
          h("ABC analysis"),
          p("Rank products by their contribution to sales or profit. Typically, a small group of “A” items produces most of "
            "the value, “B” items are moderate, and a long tail of “C” items contribute little. Manage A items tightly with "
            "frequent reviews and safety stock; review C items for discontinuation."),
          h("Reorder points"),
          p("A reorder point is the stock level that triggers a new order. It equals expected demand during the supplier "
            "lead time plus safety stock for uncertainty. Automating reorder alerts from your POS or ERP prevents both "
            "stockouts and panic orders."),
          h("Use your data"),
          ol("Track sales by product, branch and day.", "Record supplier lead times accurately.",
             "Account for seasonality and promotions.", "Review dead stock monthly and clear it with promotions.",
             "Compare branches to rebalance stock between them."),
          key("Measure turnover, days of inventory and stockouts.", "Use ABC analysis to focus attention.",
              "Set reorder points from demand and lead time.", "Act on dead stock regularly."),
          faqs=[("Can our POS do this?",
                 "Many POS systems record the data; reorder alerts and analysis may need an ERP or custom reports."),
                ("How do we handle multiple branches?",
                 "Track stock per location and use transfers to rebalance before reordering."),
                ("Can you automate reorder alerts?",
                 "Yes. We build stock alerts and reports into retail systems.")]),

    gpost(C, "marketing-attribution-explained",
          "Marketing Attribution Explained: Which Channels Really Bring Your Customers?",
          "Customers see many ads and posts before buying. Attribution decides which touchpoints get credit. Learn the main "
          "models, their flaws, and a practical approach for growing businesses.",
          p("A customer sees your Instagram post, later clicks a Google ad, then messages you on WhatsApp after a friend's "
            "recommendation. Which channel brought the sale? Attribution tries to answer this, and the answer decides "
            "where your marketing budget goes."),
          h("Common attribution models"),
          table(["Model", "Credit goes to", "Weakness"],
                ["Last click", "Final touchpoint before converting", "Ignores what created interest"],
                ["First click", "First touchpoint", "Ignores what closed the deal"],
                ["Linear", "All touchpoints equally", "Treats all as equally important"],
                ["Time decay", "Recent touchpoints more", "Undervalues awareness"],
                ["Data-driven", "Statistical model of contribution", "Needs lots of data"]),
          h("The offline and WhatsApp problem"),
          p("In Kenya, many sales happen through calls, WhatsApp and walk-ins, which standard tracking misses. Close the "
            "gap by asking “How did you hear about us?” at first contact, using unique WhatsApp links or numbers per "
            "campaign, and recording the source in your CRM."),
          h("A practical approach"),
          ol("Record the source of every lead in your CRM, from day one.", "Tag every campaign link with UTM parameters.",
             "Compare cost per lead and cost per customer by channel, not just clicks.",
             "Look at assisted conversions to see channels that help but rarely close.",
             "Run occasional experiments, such as pausing a channel in one area, to measure real impact."),
          h("Focus on customers, not clicks"),
          p("Platforms report generous numbers for themselves. The source of truth should be your CRM and sales data: which "
            "channels produced customers who paid, and how much they were worth over time."),
          key("Every model is a simplification; pick one and stay consistent.", "Capture lead source for calls and WhatsApp too.",
              "Judge channels by customers and revenue.", "Use experiments to validate big budget decisions."),
          faqs=[("Which model should we use?",
                 "Start with last click plus a “how did you hear about us” field, then refine as data grows."),
                ("Why do ad platforms claim more sales than we made?",
                 "Each platform credits itself for conversions it touched, so totals overlap."),
                ("Can you build source tracking into our CRM?",
                 "Yes. We track lead sources across web, WhatsApp and calls.")]),

    gpost(C, "data-pipeline-basics",
          "Data Pipelines 101: Moving Data Reliably Between Your Systems",
          "Data pipelines extract, transform and load data between systems. Learn the building blocks, batch vs streaming, "
          "orchestration, monitoring and how to keep pipelines from silently breaking.",
          p("Whenever data moves from one system to another, such as sales into a warehouse or leads into a CRM, there is "
            "a pipeline, even if it is a person exporting a spreadsheet every Friday. Automated pipelines are faster and "
            "more reliable, but only if they are built to handle failure."),
          h("Building blocks"),
          ul("<strong>Sources</strong>: databases, APIs, files, event streams.",
             "<strong>Extraction</strong>: pulling new or changed data.", "<strong>Transformation</strong>: cleaning, joining, aggregating.",
             "<strong>Loading</strong>: writing to the destination.", "<strong>Orchestration</strong>: scheduling and ordering steps.",
             "<strong>Monitoring</strong>: knowing when something fails or looks wrong."),
          h("Batch vs streaming"),
          table(["", "Batch", "Streaming"],
                ["How", "Runs on a schedule", "Processes events continuously"],
                ["Freshness", "Minutes to hours", "Seconds"],
                ["Complexity", "Lower", "Higher"],
                ["Use for", "Reporting, warehouses", "Alerts, live tracking"]),
          h("Design for failure"),
          ol("<strong>Idempotent runs</strong>: rerunning a job should not duplicate data.",
             "<strong>Incremental loads</strong>: process only what changed, using timestamps or change tracking.",
             "<strong>Retries with backoff</strong> for flaky APIs.", "<strong>Dead-letter handling</strong> for bad records.",
             "<strong>Data checks</strong>: row counts, nulls and value ranges.", "<strong>Alerts</strong> when runs fail or data looks abnormal."),
          h("Tools"),
          p("Orchestrators like Airflow, Dagster or Prefect, managed connectors, transformation tools like dbt, and, for "
            "simpler cases, well-written scheduled jobs in your application. Choose the simplest option that meets your needs."),
          key("Automate data movement instead of manual exports.", "Prefer batch unless you need seconds-level freshness.",
              "Make pipelines idempotent and incremental.", "Monitor data, not just job success."),
          faqs=[("What happens if a source API is down?",
                 "Good pipelines retry, alert and catch up automatically when it returns."),
                ("Do we need a dedicated tool?",
                 "Not always. A few scheduled jobs may be enough at first."),
                ("Can you build pipelines between our systems?",
                 "Yes. We build reliable integrations and data pipelines.")]),

    gpost(C, "customer-segmentation-rfm",
          "Customer Segmentation With RFM Analysis: Treat Your Best Customers Differently",
          "RFM (recency, frequency, monetary) segmentation groups customers by behaviour. Learn how to calculate it, the "
          "key segments, and campaigns that work for each.",
          p("Not all customers are equal. A small group usually generates most of your revenue, some are slipping away and "
            "others bought once and never returned. RFM analysis is a simple, proven way to see these groups using data "
            "you already have."),
          h("The three measures"),
          ul("<strong>Recency</strong>: how recently did they buy?", "<strong>Frequency</strong>: how often do they buy?",
             "<strong>Monetary</strong>: how much do they spend?"),
          p("Score each customer from 1 to 5 on each measure, usually by splitting customers into fifths. A customer scoring "
            "5-5-5 is a recent, frequent, high-value buyer."),
          h("Key segments"),
          table(["Segment", "Profile", "What to do"],
                ["Champions", "Recent, frequent, high spend", "Reward, early access, ask for referrals"],
                ["Loyal", "Frequent buyers", "Upsell, loyalty programme"],
                ["Promising", "Recent but infrequent", "Onboarding, second-purchase offers"],
                ["At risk", "Used to buy often, not recently", "Personal win-back message"],
                ["Hibernating", "Low on all measures", "Low-cost reactivation or let go"]),
          h("Putting it to work"),
          ol("Calculate scores monthly from your sales data.", "Sync segments to your CRM, SMS and email tools.",
             "Create a campaign per segment.", "Measure response and revenue by segment.",
             "Watch movement between segments over time."),
          h("Beyond RFM"),
          p("Once RFM is working, add product preferences, channel and location for richer segments, or use clustering "
            "methods. But start simple; RFM alone often reveals the most valuable insight in a customer base."),
          key("RFM uses data you already have.", "Treat champions, at-risk and new customers differently.",
              "Automate segment updates and campaigns.", "Measure revenue impact per segment."),
          faqs=[("Does RFM work for B2B?",
                 "Yes, often at account level, combined with contract and engagement data."),
                ("How often should we recalculate?",
                 "Monthly suits most businesses; weekly for fast-moving retail."),
                ("Can you build segmentation into our CRM?",
                 "Yes. We automate segments and connect them to messaging tools.")]),

    gpost(C, "privacy-first-analytics",
          "Privacy-First Analytics: Measuring Your Business While Respecting Customer Data",
          "You can understand customers without over-collecting personal data. Learn the principles of privacy-first "
          "analytics, anonymisation, consent and compliance with Kenya's Data Protection Act.",
          p("Analytics and privacy are often presented as opposites. They are not. The most useful analytics usually rely "
            "on aggregated patterns, not on tracking individuals. Collecting less personal data reduces risk, builds trust "
            "and keeps you on the right side of the law."),
          h("Principles"),
          ol("<strong>Purpose:</strong> collect data for a clear, legitimate reason.",
             "<strong>Minimisation:</strong> collect only what you need.", "<strong>Transparency:</strong> tell people what you collect and why.",
             "<strong>Security:</strong> protect what you keep.", "<strong>Retention:</strong> delete it when the purpose ends."),
          h("Techniques"),
          ul("<strong>Aggregation</strong>: report on groups, not individuals.",
             "<strong>Pseudonymisation</strong>: replace names and numbers with IDs in analysis datasets.",
             "<strong>Anonymisation</strong>: remove identifiers so data cannot reasonably be linked back to a person.",
             "<strong>Masking</strong> in test and analysis environments.", "<strong>Cookieless or consent-based web analytics.</strong>"),
          h("Consent and the law"),
          p("Kenya's Data Protection Act requires a lawful basis for processing personal data, such as consent or "
            "legitimate interest, and gives individuals rights over their data. Marketing messages generally need consent "
            "and an easy way to opt out. Keep a record of consent and honour withdrawals promptly."),
          h("A privacy-friendly analytics setup"),
          table(["Need", "Privacy-friendly approach"],
                ["Website traffic", "Consent banner, IP anonymisation, or privacy-focused analytics"],
                ["Sales analysis", "Pseudonymised customer IDs in the warehouse"],
                ["Marketing", "Consent records, easy opt-out"],
                ["Testing", "Masked copies of production data"]),
          key("Most analytics work with aggregated data.", "Minimise and pseudonymise personal data.",
              "Record consent for marketing.", "Delete data when its purpose ends."),
          faqs=[("Do we need cookie banners in Kenya?",
                 "Where non-essential cookies process personal data, consent is good practice and often required."),
                ("Is anonymised data still personal data?",
                 "Truly anonymised data generally is not, but pseudonymised data still is."),
                ("Can you audit our analytics for privacy?",
                 "Yes. We review data collection and help make it compliant.")]),

    gpost(C, "choosing-bi-tool",
          "Choosing a Business Intelligence Tool: Power BI, Looker Studio, Metabase and More",
          "Compare popular BI tools on cost, ease of use, data connections and sharing, and learn how to choose the right "
          "one for your team's skills and budget.",
          p("Business intelligence (BI) tools turn data into dashboards and reports. There are dozens of options, from free "
            "tools to enterprise platforms. The best choice depends less on features and more on your data sources, team "
            "skills and how you want to share insights."),
          table(["Tool", "Strengths", "Consider"],
                ["Power BI", "Powerful, strong with Microsoft and Excel", "Licensing per user; learning curve"],
                ["Looker Studio", "Free, great with Google products", "Limited modelling for complex data"],
                ["Metabase", "Open-source, easy questions, self-hostable", "Fewer advanced features"],
                ["Apache Superset", "Open-source, flexible, scalable", "Needs technical setup"],
                ["Tableau", "Excellent visualisation", "Higher cost"],
                ["Custom dashboards", "Built into your own system for users", "Development effort"]),
          h("Questions to ask"),
          ol("Where does your data live, and does the tool connect to it?", "Who will build reports, and who will only read them?",
             "Do customers or partners need to see dashboards?", "What is the total cost for all users over three years?",
             "Can it handle row-level security, so people see only their data?", "How will dashboards be shared and embedded?"),
          h("Embedded analytics"),
          p("If your customers need dashboards inside your product, such as a school seeing its fee collections or a "
            "landlord seeing occupancy, consider embedded analytics or custom dashboards. They feel native and avoid "
            "per-viewer licences."),
          h("Don't skip the foundation"),
          p("A BI tool on top of messy, scattered data produces messy dashboards. Invest first in clean data, clear metric "
            "definitions and, if needed, a central warehouse."),
          key("Choose based on data sources, skills and sharing needs.", "Calculate total cost for all users.",
              "Use embedded or custom dashboards for customers.", "Fix data quality before building dashboards."),
          faqs=[("Which is cheapest?",
                 "Looker Studio and open-source tools have no licence cost, but consider setup and maintenance."),
                ("Can we switch tools later?",
                 "Yes, especially if your metrics are defined in a warehouse rather than inside the tool."),
                ("Can you build dashboards into our app?",
                 "Yes. We build custom and embedded dashboards.")]),
]
