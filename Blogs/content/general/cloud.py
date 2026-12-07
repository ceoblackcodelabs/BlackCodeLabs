from .kit import gpost, ol, table, ul

C = "Cloud Computing"


def p(*xs):
    return "".join(f"<p>{x}</p>" for x in xs)


def h(x):
    return f"<h2>{x}</h2>"


def h3(x):
    return f"<h3>{x}</h3>"


POSTS = [
    gpost(C, "cloud-cost-optimization-guide",
          "Cloud Cost Optimization: 15 Practical Ways to Cut Your Cloud Bill Without Slowing Down",
          "Cloud bills grow quietly. Here are 15 proven tactics, from right-sizing to storage tiers, that reduce cloud "
          "spend for startups and growing businesses without hurting performance.",
          p("The cloud promised to turn infrastructure into a utility you pay for as you use it. In practice, most teams "
            "pay for a lot of things they no longer use: servers sized for a launch that never got that busy, snapshots "
            "nobody remembers taking, and data transfer charges no one budgeted for.",
            "The good news is that cloud waste is very fixable. In most audits we run, a third or more of the bill can be "
            "removed without touching application performance. This guide walks through the tactics that work, in the "
            "order we usually apply them."),
          h("Start with visibility"),
          p("You cannot cut what you cannot see. Before changing anything, make sure every resource is tagged with an "
            "owner, an environment (production, staging, development) and a project. Then turn on the provider's cost "
            "explorer and set a monthly budget with alerts at 50, 80 and 100 percent."),
          ul("<strong>Tag everything</strong>, and make tags mandatory in your infrastructure code.",
             "<strong>Review the bill weekly</strong> for the first month. Patterns show up fast.",
             "<strong>Set budgets and alerts</strong> so surprises arrive as an email, not an invoice."),
          h("The 15 tactics"),
          ol("<strong>Right-size servers.</strong> Look at CPU and memory over 30 days. A machine that never passes 20% "
             "CPU can usually drop one or two sizes.",
             "<strong>Switch off non-production at night.</strong> Development and staging environments rarely need to run "
             "24/7. Scheduling them off for nights and weekends cuts their cost by around two thirds.",
             "<strong>Delete orphaned resources.</strong> Unattached disks, old snapshots, idle load balancers and unused "
             "public IP addresses all cost money every hour.",
             "<strong>Use commitment discounts</strong> (reserved instances or savings plans) for steady workloads you know "
             "will run for a year or more.",
             "<strong>Use spot or preemptible instances</strong> for batch jobs, CI runners and anything that can be "
             "restarted safely.",
             "<strong>Move cold data to cheaper storage tiers.</strong> Logs and backups older than 30 days rarely need "
             "fast storage.",
             "<strong>Set lifecycle rules</strong> on object storage so old files are archived or deleted automatically.",
             "<strong>Put a CDN in front of static files.</strong> It is faster for users and usually cheaper than serving "
             "everything from your servers.",
             "<strong>Watch data transfer.</strong> Traffic between regions and out to the internet is often the most "
             "surprising line on the bill. Keep chatty services in the same region.",
             "<strong>Choose managed services carefully.</strong> They save engineering time, but some are priced for large "
             "companies. Compare with the cost of running it yourself honestly, including your team's time.",
             "<strong>Reduce log volume.</strong> Logging every request at debug level is expensive to store and search. "
             "Log what you will actually use.",
             "<strong>Use autoscaling</strong> so capacity follows demand instead of being sized for the busiest hour.",
             "<strong>Consolidate small workloads.</strong> Ten tiny servers each running one small app can often become "
             "two or three servers running containers.",
             "<strong>Review database sizing.</strong> Databases are often the most over-provisioned resource of all.",
             "<strong>Make cost part of code review.</strong> When engineers see the cost of a change, they design differently."),
          h("Make it a habit, not a project"),
          p("A one-off clean-up helps for a few months, then the waste returns. The teams that keep costs down treat cost "
            "like performance: they measure it, assign it to owners and review it regularly. A 30-minute monthly cost "
            "review with the people who own each service is usually enough."),
          table(["Quick win", "Effort", "Typical impact"],
                ["Turn off dev/staging at night", "Low", "High for those environments"],
                ["Delete unattached disks and old snapshots", "Low", "Medium"],
                ["Right-size over-provisioned servers", "Medium", "High"],
                ["Commitment discounts for steady workloads", "Low", "High"],
                ["Storage lifecycle rules", "Low", "Medium"]),
          faqs=[("How much can we realistically save?",
                 "It depends on how the setup grew, but teams that have never optimised commonly remove 20 to 40 percent "
                 "of their bill in the first pass."),
                ("Will cutting costs make our app slower?",
                 "Not if you base decisions on real usage data. Right-sizing removes capacity you were not using."),
                ("Should we move to a cheaper provider instead?",
                 "Sometimes, but optimise first. Moving an inefficient setup to a new provider just moves the waste.")]),

    gpost(C, "cloud-migration-checklist",
          "Cloud Migration Checklist: How to Move Your Business Systems to the Cloud Safely",
          "A step-by-step cloud migration checklist covering assessment, choosing a strategy, data transfer, testing, "
          "cut-over and what to do after go-live, so your move is calm instead of chaotic.",
          p("Moving systems from an office server or an old hosting provider to the cloud can make them faster, more "
            "reliable and easier to grow. It can also go badly wrong if it is rushed. Most failed migrations share the "
            "same causes: an incomplete inventory, untested backups and a cut-over with no way back.",
            "This checklist is the process we follow with clients. Use it to plan your own migration or to check the plan "
            "a vendor gives you."),
          h("1. Take inventory"),
          ul("List every application, database, scheduled job, file share and integration.",
             "Record who uses each one, when, and what breaks if it is down for an hour.",
             "Find the hidden dependencies: hard-coded IP addresses, local file paths, licence servers and email relays."),
          h("2. Choose a strategy for each system"),
          table(["Strategy", "What it means", "When to use it"],
                ["Rehost (lift and shift)", "Move it as it is to cloud servers", "Fastest; good for stable systems"],
                ["Replatform", "Small changes, such as a managed database", "Quick wins on reliability"],
                ["Refactor", "Rework it to use cloud services properly", "Systems you will keep growing"],
                ["Replace", "Swap it for a SaaS product", "Commodity tools like email or HR"],
                ["Retire", "Switch it off", "Things nobody uses any more"]),
          h("3. Prepare the target"),
          ul("Set up accounts, billing alerts, user access and multi-factor authentication first.",
             "Design the network: private subnets for databases, public only for what must be public.",
             "Write the infrastructure as code so it can be rebuilt exactly."),
          h("4. Move the data"),
          p("Data is usually the hardest part. For small databases, a dump and restore during a quiet window works. For "
            "larger ones, use replication so the cloud copy stays in sync until cut-over. Always verify row counts and "
            "checksums after the transfer, and test a restore from backup before you rely on it."),
          h("5. Test properly"),
          ul("Functional tests: can users log in, transact and report?",
             "Performance tests at realistic load.",
             "Integration tests with payment providers, SMS gateways, email and third parties.",
             "A rehearsal of the cut-over itself."),
          h("6. Cut over with a rollback plan"),
          ol("Announce a maintenance window.", "Freeze changes on the old system.", "Run the final data sync.",
             "Switch DNS (lower the TTL a day before so it takes effect quickly).", "Run smoke tests.",
             "Keep the old system available, read-only, until you are confident."),
          h("7. After go-live"),
          p("Watch error rates, response times and costs closely for the first two weeks. Then decommission the old "
            "environment, but only after confirming backups of the new one restore correctly."),
          faqs=[("How long does a migration take?",
                 "A small business with a few applications can often move in two to six weeks. Larger estates take longer "
                 "and are usually moved in waves."),
                ("Will there be downtime?",
                 "Usually a short planned window. With replication and good preparation it can be minutes."),
                ("Is the cloud more secure than our own server?",
                 "It can be, because providers secure the physical layer very well. But you are still responsible for "
                 "configuration, access and data protection.")]),

    gpost(C, "serverless-computing-explained",
          "Serverless Computing Explained: What It Is, When It Saves Money and When It Doesn't",
          "Serverless means you run code without managing servers and pay only when it runs. Learn how it works, the real "
          "trade-offs, and which workloads are a good fit.",
          p("“Serverless” is a slightly misleading name. There are still servers; you just never see or manage them. You "
            "upload a function, define what triggers it, and the provider runs it when needed, scaling from zero to "
            "thousands of copies and back again automatically. You pay for the time your code actually runs."),
          h("How serverless works"),
          ul("<strong>Functions</strong> (such as AWS Lambda, Google Cloud Functions or Azure Functions) run your code in "
             "response to events.",
             "<strong>Events</strong> can be an HTTP request, a file upload, a message on a queue or a schedule.",
             "<strong>Managed services</strong> fill the rest: serverless databases, queues, storage and authentication."),
          h("Where serverless shines"),
          ul("Spiky or unpredictable traffic, such as a campaign landing page or a ticket sale.",
             "Background jobs: resizing images, sending notifications, processing payments callbacks.",
             "Scheduled tasks like nightly reports.",
             "Webhooks from services like M-Pesa, Stripe or GitHub.",
             "Early-stage products where traffic is low and paying for idle servers is wasteful."),
          h("Where it struggles"),
          ul("<strong>Cold starts:</strong> a function that has not run for a while takes longer to respond the first time.",
             "<strong>Long-running work:</strong> functions have time limits.",
             "<strong>Steady high traffic:</strong> at constant load, a regular server is often cheaper.",
             "<strong>Debugging and local testing</strong> are harder than with a normal application.",
             "<strong>Lock-in:</strong> code written around one provider's event formats is harder to move."),
          h("The cost question"),
          p("Serverless is cheapest when usage is low or irregular, because you pay nothing while idle. As traffic grows "
            "and becomes steady, the per-request price adds up and a small always-on server can win. A useful habit is "
            "to estimate monthly requests, average duration and memory, and compare that with the cost of the smallest "
            "server that could handle the same load."),
          h("A sensible way to adopt it"),
          p("You do not have to go all-in. Many of our clients run their main application on containers or a regular "
            "server, and use serverless functions for the edges: webhooks, file processing, scheduled jobs and "
            "notifications. That captures most of the benefit with little of the risk."),
          faqs=[("Is serverless good for a full web application?",
                 "It can be, especially for APIs with modest traffic. For complex apps with steady load, containers are "
                 "often simpler and cheaper."),
                ("Do we still need DevOps?",
                 "Less server management, but you still need deployment pipelines, monitoring, logging and security."),
                ("Can serverless handle M-Pesa callbacks?",
                 "Yes, it is a very good fit: callbacks are short, event-driven and arrive irregularly.")]),

    gpost(C, "shared-hosting-vs-vps-vs-cloud",
          "Shared Hosting vs VPS vs Cloud: Choosing the Right Hosting for Your Website or App",
          "A plain-language comparison of shared hosting, VPS and cloud hosting: cost, performance, control and security, "
          "with clear advice on which to pick for a website, an online store or a custom system.",
          p("Every website and app needs to live somewhere. The three common options sound similar but behave very "
            "differently once you have real traffic, real customers and real data. Choosing the wrong one means either "
            "paying for power you never use or watching your site slow down when it matters most."),
          table(["", "Shared hosting", "VPS", "Cloud"],
                ["What you get", "A slice of a server shared with many sites", "Your own virtual server", "Flexible resources on demand"],
                ["Cost", "Lowest", "Low to moderate", "Pay for what you use"],
                ["Performance", "Affected by neighbours", "Predictable", "Scales up and down"],
                ["Control", "Limited", "Full (root access)", "Full, plus managed services"],
                ["Skills needed", "Very few", "Server administration", "Cloud and DevOps skills"],
                ["Best for", "Brochure sites, blogs", "Custom apps, moderate traffic", "Growing products, spiky traffic"]),
          h("Shared hosting"),
          p("Cheap and simple, with a control panel such as cPanel. It is perfectly fine for a company website or a blog. "
            "The downsides appear with growth: if another site on the same server gets busy, yours slows down, and you "
            "cannot install custom software or tune the server."),
          h("VPS (virtual private server)"),
          p("A VPS gives you a guaranteed amount of CPU, memory and storage, and full control. It is a great middle "
            "ground for custom web applications, APIs and online stores with steady traffic. You, or your developer, are "
            "responsible for updates, security and backups."),
          h("Cloud"),
          p("Cloud platforms let you add servers, managed databases, storage and load balancers in minutes and pay by the "
            "hour. They suit products that are growing, have unpredictable traffic or need high availability. The "
            "flexibility comes with complexity, and costs need watching."),
          h("Our rule of thumb"),
          ul("<strong>Company website or blog:</strong> quality shared hosting or a managed WordPress host.",
             "<strong>Custom system, portal or ERP for one business:</strong> a well-managed VPS.",
             "<strong>SaaS product, marketplace or app with growing traffic:</strong> cloud.",
             "<strong>Whatever you choose:</strong> automated off-site backups, SSL, and monitoring."),
          faqs=[("Can we start on shared hosting and move later?",
                 "Yes. Building the site properly from the start makes the move much easier."),
                ("Is local hosting in Kenya better?",
                 "Local hosting can lower latency for Kenyan users, but international providers with a CDN are often "
                 "just as fast. Reliability and support matter more."),
                ("Who handles security on a VPS?",
                 "You do, or your provider if you buy a managed plan. Updates, firewalls and backups must be someone's job.")]),

    gpost(C, "cloud-data-protection-kenya",
          "Cloud Hosting and the Kenya Data Protection Act: What Businesses Need to Know",
          "Can you store Kenyan customer data in the cloud? A practical guide to the Data Protection Act, 2019, cross-border "
          "transfers, the ODPC, and the controls that keep cloud-hosted data compliant.",
          p("Many Kenyan businesses hesitate to move to the cloud because they are unsure whether the Data Protection Act, "
            "2019 allows customer data to be stored outside the country. The short answer is that cloud hosting is "
            "possible, but it must be done deliberately, with the right safeguards and documentation.",
            "This article is a practical overview, not legal advice. For your specific situation, speak to a data "
            "protection professional."),
          h("Key ideas in the Act"),
          ul("<strong>Data controllers and processors</strong> must register with the Office of the Data Protection "
             "Commissioner (ODPC) where the law requires it.",
             "<strong>Personal data</strong> must be processed lawfully, for a specific purpose, and kept no longer than needed.",
             "<strong>Sensitive personal data</strong>, such as health information, gets extra protection.",
             "<strong>Data subjects</strong> have rights to access, correct and request deletion of their data.",
             "<strong>Breaches</strong> must be reported to the ODPC within the time the law sets."),
          h("Cross-border transfers"),
          p("Transferring personal data outside Kenya is allowed when appropriate safeguards are in place, such as proof "
            "that the destination offers adequate protection, or contractual protections with the provider. Some "
            "categories of data and some sectors may face stricter rules, so check what applies to you. Keep records of "
            "where data is stored and why."),
          h("Controls to put in place in the cloud"),
          ol("Choose providers and regions deliberately, and document the decision.",
             "Encrypt data at rest and in transit.",
             "Use role-based access and multi-factor authentication for every admin account.",
             "Keep audit logs of who accessed what.",
             "Sign a data processing agreement with each provider.",
             "Define retention periods and delete data when they expire.",
             "Write and rehearse a breach response plan.",
             "Run a data protection impact assessment for high-risk processing."),
          h("Common mistakes"),
          ul("Copying production data into test environments without masking it.",
             "Storing ID copies and documents in public storage buckets.",
             "Leaving former employees with access.",
             "No record of what personal data is held, or where."),
          faqs=[("Do we have to host data in Kenya?",
                 "Not always. Many transfers are allowed with safeguards, but some data and sectors have stricter "
                 "requirements. Confirm what applies to your business."),
                ("Is the cloud provider responsible for compliance?",
                 "Responsibility is shared. The provider secures its infrastructure, but you control how data is "
                 "collected, configured, accessed and retained."),
                ("What should we do first?",
                 "Map what personal data you hold and where it lives. Everything else builds on that.")]),

    gpost(C, "multi-cloud-vs-single-cloud",
          "Multi-Cloud vs Single Cloud: Which Strategy Makes Sense for a Growing Business?",
          "Multi-cloud promises resilience and leverage, but adds cost and complexity. Here is an honest comparison, and "
          "a simple way to decide what is right for your team.",
          p("Multi-cloud means running workloads across two or more cloud providers. It is often presented as best "
            "practice. For large enterprises with big platform teams, it can be. For most startups and growing "
            "businesses, it is usually an expensive distraction."),
          h("The case for multi-cloud"),
          ul("Avoiding dependence on one provider's pricing and roadmap.",
             "Using the best service from each provider.",
             "Meeting customer or regulatory requirements in specific regions.",
             "Resilience against a full provider outage, which is rare but possible."),
          h("The hidden costs"),
          ul("Your team must learn and secure two platforms instead of one.",
             "You lose the deep integrations that make one provider productive.",
             "Data transfer between providers costs money and adds latency.",
             "Tooling for deployment, monitoring and identity becomes more complex.",
             "Many teams end up using the lowest common denominator of both."),
          h("A middle path"),
          p("Most of the benefits can be had without full multi-cloud:"),
          ol("<strong>Use portable building blocks:</strong> containers, PostgreSQL, standard object storage APIs.",
             "<strong>Keep infrastructure as code</strong> so you could rebuild elsewhere if you had to.",
             "<strong>Back up to a second provider.</strong> This is cheap insurance against a catastrophic event.",
             "<strong>Use multiple regions within one provider</strong> for availability."),
          h("How to decide"),
          table(["Situation", "Recommendation"],
                ["Startup or SME with a small team", "One provider, portable design, off-site backups"],
                ["Customers require a specific provider", "Support it for those customers only"],
                ["Strict uptime commitments", "Multi-region first; multi-cloud only if justified"],
                ["Large platform team, many products", "Multi-cloud can make sense"]),
          faqs=[("Is vendor lock-in a real risk?",
                 "Some lock-in is the price of productivity. Keep it to the parts where the benefit is clear."),
                ("Can we use different providers for different products?",
                 "Yes. That is very different from running one product across two clouds, and much simpler."),
                ("What about cloud outages?",
                 "Design for availability across zones and regions first. Full provider outages are rare.")]),

    gpost(C, "cloud-backup-disaster-recovery",
          "Backups and Disaster Recovery in the Cloud: RPO, RTO and the 3-2-1 Rule",
          "How to protect your business data in the cloud: understand RPO and RTO, apply the 3-2-1 backup rule, protect "
          "against ransomware and actually test your recovery.",
          p("Every business says it has backups. Far fewer have ever restored one. A backup you have never tested is a "
            "hope, not a plan. Disaster recovery is about answering one question honestly: if this system disappeared "
            "right now, how much data would we lose, and how long until we are working again?"),
          h("Two numbers that define your plan"),
          ul("<strong>RPO (recovery point objective):</strong> the maximum data you can afford to lose, measured in time. "
             "An RPO of one hour means backups or replication at least hourly.",
             "<strong>RTO (recovery time objective):</strong> how long you can afford to be down. An RTO of four hours means "
             "you must be able to restore and run within four hours."),
          p("Set these per system. A payments database might need minutes. An internal wiki might tolerate a day."),
          h("The 3-2-1 rule"),
          p("Keep <strong>three</strong> copies of your data, on <strong>two</strong> different types of storage, with "
            "<strong>one</strong> copy off-site. In the cloud, “off-site” means a different region or, better, a different "
            "account or provider, so one compromised login cannot delete everything."),
          h("Protecting against ransomware"),
          ul("Use immutable or write-once backups that cannot be changed or deleted for a set period.",
             "Keep backup credentials separate from production credentials.",
             "Enable multi-factor authentication on every cloud account.",
             "Monitor for unusual deletion or encryption activity."),
          h("What to back up"),
          ul("Databases, using native tools plus point-in-time recovery where available.",
             "Uploaded files and documents.", "Configuration and secrets (stored securely).",
             "Infrastructure code, so the environment itself can be rebuilt."),
          h("Test, then test again"),
          ol("Restore a backup to a separate environment every month.", "Time how long it takes and compare with your RTO.",
             "Check the restored data is complete and usable.", "Write down every step so anyone can do it under pressure.",
             "Run a full disaster recovery drill at least once a year."),
          faqs=[("Aren't cloud providers already backing up our data?",
                 "They protect their infrastructure, not your mistakes. If you delete data or are hacked, recovery is your "
                 "responsibility."),
                ("How long should we keep backups?",
                 "Balance recovery needs, legal requirements and cost. Daily backups for a month and monthly backups for a "
                 "year is a common starting point."),
                ("Is replication the same as backup?",
                 "No. Replication copies mistakes and deletions instantly. You need both.")]),

    gpost(C, "cloud-security-misconfigurations",
          "The 10 Most Common Cloud Security Misconfigurations, and How to Fix Them",
          "Most cloud breaches are caused by configuration mistakes, not clever hackers. Here are the ten we see most "
          "often, from public storage buckets to unused admin keys, with practical fixes.",
          p("Cloud providers secure the data centres, hardware and core services extremely well. What they cannot protect "
            "is a setting you choose. Industry reports consistently show that misconfiguration, not sophisticated attack, "
            "causes most cloud data exposure. These are the mistakes we find most often in security reviews."),
          ol("<strong>Public storage buckets.</strong> Files meant to be private, such as ID copies or invoices, readable by "
             "anyone with the link. <em>Fix:</em> block public access by default; use signed, expiring URLs.",
             "<strong>No multi-factor authentication on admin accounts.</strong> <em>Fix:</em> enforce MFA for every human user.",
             "<strong>Using the root account day to day.</strong> <em>Fix:</em> lock it away; use named users with roles.",
             "<strong>Long-lived access keys in code.</strong> <em>Fix:</em> use roles and short-lived credentials; scan "
             "repositories for secrets.",
             "<strong>Databases open to the internet.</strong> <em>Fix:</em> private subnets and access through the "
             "application or a bastion/VPN only.",
             "<strong>Over-broad permissions.</strong> “Admin for everyone” because it was easier. <em>Fix:</em> least "
             "privilege, reviewed regularly.",
             "<strong>Logging switched off.</strong> <em>Fix:</em> enable audit logs and keep them in a separate account.",
             "<strong>Unencrypted data.</strong> <em>Fix:</em> turn on encryption at rest and enforce HTTPS.",
             "<strong>Forgotten resources.</strong> Old test servers running outdated software. <em>Fix:</em> tagging, "
             "inventory and regular clean-ups.",
             "<strong>Security groups allowing everything.</strong> Ports like SSH open to 0.0.0.0/0. <em>Fix:</em> allow only "
             "what is needed, from where it is needed."),
          h("Make good settings the default"),
          p("The most reliable fix is to stop relying on people remembering. Define infrastructure as code with secure "
            "defaults, use policy checks in your deployment pipeline, and turn on your provider's security posture tools, "
            "which flag risky settings automatically."),
          h("A 30-minute self-check"),
          ul("Can you list every admin user, and do they all have MFA?",
             "Are any storage buckets public? Should they be?",
             "Is any database reachable from the internet?",
             "When were access keys last rotated?",
             "Are audit logs on, and stored somewhere an attacker cannot delete them?"),
          faqs=[("Do small businesses really get targeted?",
                 "Automated scanners search the whole internet for open buckets and databases. Size does not matter to them."),
                ("How often should we review cloud security?",
                 "Continuously with automated tools, plus a deeper review at least twice a year or after big changes."),
                ("Can you review our setup?",
                 "Yes. We run cloud security reviews and give you a prioritised, plain-language list of fixes.")]),

    gpost(C, "object-storage-guide",
          "Object Storage Explained: How to Store Files, Images and Backups in the Cloud",
          "Object storage (like Amazon S3, Google Cloud Storage or Cloudflare R2) is the cheapest, most durable way to "
          "store files at scale. Learn how it works and how to use it well in your apps.",
          p("Every app eventually needs to store files: profile photos, product images, invoices, PDFs, videos and "
            "backups. Saving them on the web server's disk works at first, then causes problems: disks fill up, files are "
            "lost when a server is replaced, and you cannot run more than one server. Object storage solves all of this."),
          h("How object storage works"),
          p("Files (objects) are stored in buckets and addressed by a key, a bit like a path. The provider stores several "
            "copies across multiple facilities, giving extremely high durability. You access files over HTTPS through an "
            "API, so any number of servers can read and write them."),
          h("Good practices"),
          ul("<strong>Keep buckets private</strong> and serve private files with signed URLs that expire.",
             "<strong>Upload directly from the browser or app</strong> to storage using pre-signed URLs, so large uploads do "
             "not tie up your servers.",
             "<strong>Put a CDN in front</strong> of public images and assets for speed.",
             "<strong>Resize and compress images</strong> on upload; serve modern formats like WebP.",
             "<strong>Use lifecycle rules</strong> to move old files to cheaper tiers or delete them.",
             "<strong>Turn on versioning</strong> for important buckets so accidental overwrites can be undone.",
             "<strong>Name files with random or hashed keys</strong>, not user-provided names."),
          h("Storage tiers"),
          table(["Tier", "Use for", "Trade-off"],
                ["Standard", "Files accessed often", "Highest storage price"],
                ["Infrequent access", "Files read occasionally", "Cheaper storage, small retrieval fee"],
                ["Archive", "Backups and records you rarely need", "Very cheap, slow retrieval"]),
          h("Watch the egress"),
          p("Storing data is cheap. Downloading it out to the internet is where costs can surprise you. A CDN, caching "
            "and compressed images keep these charges under control. Some providers offer storage with no egress fees, "
            "which can be a big saving for media-heavy apps."),
          faqs=[("Is object storage safe for sensitive documents?",
                 "Yes, with private buckets, encryption, strict access policies and signed URLs."),
                ("Can we use it with Django?",
                 "Yes. Libraries like django-storages connect Django's file fields to S3-compatible storage."),
                ("What about backups?",
                 "Object storage in a separate account or region is an excellent backup target.")]),

    gpost(C, "cdn-for-african-users",
          "CDNs Explained: How to Make Your Website Fast for Users Across Kenya and Africa",
          "A content delivery network stores copies of your site close to users. Learn how CDNs work, why they matter for "
          "African audiences on mobile networks, and how to set one up properly.",
          p("If your server is in Europe or the United States, every request from a user in Nairobi, Kampala or Lagos "
            "travels thousands of kilometres. On mobile networks, that distance shows up as slow pages and abandoned "
            "carts. A content delivery network (CDN) fixes much of this by serving content from locations near your users."),
          h("How a CDN works"),
          p("A CDN has servers (edge locations) in many cities. When a user requests an image, script or page, the "
            "nearest edge serves a cached copy. Only when it does not have one does it ask your server. Several major CDNs "
            "have edge locations in African cities, including Nairobi, Johannesburg and Lagos."),
          h("What a CDN gives you"),
          ul("<strong>Faster pages</strong>, especially images, styles and scripts.",
             "<strong>Less load on your server</strong> and lower bandwidth costs.",
             "<strong>Protection</strong> against traffic spikes and many types of attack.",
             "<strong>Free or cheap SSL</strong> and modern protocols like HTTP/2 and HTTP/3."),
          h("Setting it up well"),
          ol("Serve static files with long cache lifetimes and versioned file names.",
             "Cache public pages where possible, with short lifetimes or purge on update.",
             "Never cache personalised pages (logged-in dashboards, carts).",
             "Compress text (Brotli or gzip) and serve images in WebP or AVIF.",
             "Measure before and after with real-user data, not just a test from your office fibre."),
          h("Design for African mobile networks"),
          ul("Keep pages light: fewer and smaller scripts, optimised images.",
             "Load below-the-fold images lazily.",
             "Avoid huge web fonts and unnecessary third-party widgets.",
             "Test on a mid-range Android phone on a 3G or 4G connection."),
          faqs=[("Do we need a CDN for a small site?",
                 "If your audience is far from your server, yes. Many CDNs have generous free tiers."),
                ("Will a CDN show outdated content?",
                 "Only if caching is set up carelessly. Versioned files and purging on update prevent this."),
                ("Does a CDN help SEO?",
                 "Indirectly. Faster pages improve user experience signals that search engines consider.")]),

    gpost(C, "managed-database-vs-self-hosted",
          "Managed Databases vs Self-Hosted: The Real Costs and Trade-Offs",
          "Should you run PostgreSQL or MySQL yourself or pay for a managed database service? A clear comparison of cost, "
          "reliability, security and the hidden work of running databases.",
          p("Your database holds the most valuable thing your business owns: its data. Running it yourself on a server "
            "is cheaper on paper. A managed service, such as Amazon RDS, Google Cloud SQL or a provider's managed "
            "PostgreSQL, costs more but handles much of the hard work. The right choice depends on what that work is "
            "worth to you."),
          h("What “managed” actually includes"),
          ul("Automated backups and point-in-time recovery.", "Security patches and minor version upgrades.",
             "High availability with automatic failover.", "Monitoring and performance insights.",
             "Easy scaling of storage and compute.", "Read replicas with a few clicks."),
          h("What self-hosting really costs"),
          p("Self-hosting means someone must set up backups, test restores, apply patches, configure replication, monitor "
            "disk space and respond at 2 a.m. when something breaks. If that someone is your lead developer, their time "
            "is the real cost, and it is usually much higher than the managed service fee."),
          table(["", "Managed", "Self-hosted"],
                ["Monthly price", "Higher", "Lower"],
                ["Setup time", "Minutes", "Hours to days"],
                ["Backups and restores", "Built in", "Your responsibility"],
                ["Failover", "Built in (higher tiers)", "Complex to build"],
                ["Control and tuning", "Some limits", "Full"],
                ["Best for", "Most businesses", "Teams with database expertise or tight budgets"]),
          h("When self-hosting makes sense"),
          ul("Very small projects where a single server runs everything and downtime is acceptable.",
             "Teams with real database administration skills.", "Special extensions or tuning a managed service does not allow.",
             "Large, steady workloads where the price difference is significant."),
          h("Whatever you choose"),
          ul("Back up automatically and test restores monthly.", "Keep the database off the public internet.",
             "Monitor disk space, connections and slow queries.", "Encrypt data at rest and in transit."),
          faqs=[("Is a managed database slower?",
                 "No. Performance depends on size and configuration, not on who manages it."),
                ("Can we move later?",
                 "Yes, with standard databases like PostgreSQL and MySQL, moving between managed and self-hosted is "
                 "straightforward with planning."),
                ("Which database do you recommend?",
                 "For most business systems, PostgreSQL: reliable, feature-rich and widely supported.")]),

    gpost(C, "cloud-iam-least-privilege",
          "Cloud Access Management: Applying Least Privilege Without Slowing Your Team Down",
          "Identity and access management (IAM) decides who can do what in your cloud. Learn how to apply least privilege, "
          "use roles instead of keys, and keep access tidy as your team changes.",
          p("In the cloud, whoever has the right credentials can create servers, read databases or delete everything. "
            "Identity and access management (IAM) is therefore the front door to your business. Get it right and most "
            "attacks fail. Get it wrong and a single leaked key can be catastrophic."),
          h("The principle of least privilege"),
          p("Every person and every system should have exactly the access it needs to do its job, and no more. A developer "
            "who deploys the website does not need permission to delete backups. A reporting service that reads one "
            "database does not need write access to all of them."),
          h("Practical steps"),
          ol("<strong>Protect the root account:</strong> strong password, hardware or app MFA, and never use it day to day.",
             "<strong>One identity per person</strong>, ideally through single sign-on with your company email.",
             "<strong>Use groups and roles</strong> (developer, finance, read-only) instead of attaching permissions to individuals.",
             "<strong>Use roles for applications</strong>, not long-lived access keys stored in files or code.",
             "<strong>Separate environments</strong> into different accounts or projects: production, staging, development.",
             "<strong>Require MFA</strong> for anything sensitive.",
             "<strong>Review access quarterly</strong> and immediately when someone leaves."),
          h("Make it easy to do the right thing"),
          p("Least privilege fails when it blocks people, because they find workarounds. Provide clear roles for common "
            "tasks, a fast way to request temporary elevated access, and good documentation. Temporary “break-glass” access "
            "that is logged and expires automatically is better than permanent admin rights."),
          h("Warning signs"),
          ul("Several people share one login.", "Access keys older than 90 days.", "Former staff still listed as users.",
             "Applications running with administrator permissions.", "Nobody can say who has production access."),
          faqs=[("Isn't this overkill for a small team?",
                 "The basics, such as MFA, named users and no shared root, take an afternoon and prevent most incidents."),
                ("How do we give contractors access?",
                 "Separate users or roles with limited, time-bound access, removed when the engagement ends."),
                ("What about our CI/CD pipeline?",
                 "Give it its own role with only the permissions needed to deploy, ideally with short-lived credentials.")]),

    gpost(C, "autoscaling-explained",
          "Autoscaling Explained: Handle Traffic Spikes Without Paying for Idle Servers",
          "Autoscaling adds capacity when traffic rises and removes it when it falls. Learn how it works, what to scale "
          "on, and the design changes your application needs to scale safely.",
          p("Traffic is rarely steady. A promotion, a TV mention or month-end payments can multiply your load in minutes. "
            "Sizing servers for the busiest moment wastes money the rest of the time. Sizing for the average means your "
            "site falls over when it matters most. Autoscaling resolves this by adjusting capacity automatically."),
          h("How it works"),
          p("You define a group of identical servers or containers, a minimum and maximum size, and a rule. When a metric "
            "crosses a threshold, such as average CPU above 60%, new instances start. When it falls, instances are "
            "removed. A load balancer spreads traffic across whatever is running."),
          h("What to scale on"),
          ul("<strong>CPU</strong>: simple and works for many web apps.",
             "<strong>Requests per instance</strong>: closer to what users experience.",
             "<strong>Queue length</strong>: ideal for background workers.",
             "<strong>Schedules</strong>: scale up before predictable peaks like payday or a planned campaign."),
          h("Your app must be ready"),
          ol("<strong>Stateless servers:</strong> no sessions or uploads stored on local disk. Use a database, cache or object storage.",
             "<strong>Fast start-up</strong>, so new instances help quickly.",
             "<strong>Health checks</strong>, so the load balancer only sends traffic to healthy instances.",
             "<strong>A database that can keep up</strong>: scaling web servers moves the bottleneck to the database.",
             "<strong>Connection pooling</strong>, so many instances do not exhaust database connections."),
          h("Common pitfalls"),
          ul("Scaling too slowly because thresholds are too high or cool-down periods too long.",
             "No maximum, leading to a huge bill during an attack or bug.",
             "Forgetting background workers and scheduled jobs that run on every instance.",
             "Never load-testing to see where the real limit is."),
          faqs=[("Do small apps need autoscaling?",
                 "Not always. A correctly sized server with monitoring is fine until traffic becomes unpredictable."),
                ("Does autoscaling work with containers?",
                 "Yes. Kubernetes and managed container services scale containers in the same way."),
                ("How do we test it?",
                 "Run a load test that ramps traffic up and watch instances join and leave.")]),

    gpost(C, "cloud-for-small-business-kenya",
          "Cloud for Small Businesses in Kenya: What You Actually Need (and What You Don't)",
          "A practical guide for Kenyan SMEs: which cloud tools to use for email, files, accounting and your website, how "
          "to keep costs predictable, and how to stay secure without an IT department.",
          p("Small businesses hear a lot about the cloud, usually from people selling something. Most SMEs do not need "
            "complex architectures. They need reliable email, safe files, working accounting, a fast website and backups. "
            "Here is a sensible, affordable setup."),
          h("The essentials"),
          table(["Need", "Good cloud option", "Why"],
                ["Email and calendar", "Google Workspace or Microsoft 365", "Professional addresses, reliable, secure"],
                ["Files and sharing", "Google Drive, OneDrive or Dropbox", "Access anywhere, version history"],
                ["Accounting", "Cloud accounting software with eTIMS support", "KRA compliance, M-Pesa reconciliation"],
                ["Website", "Managed hosting", "Fast, secure, backed up"],
                ["Customer management", "A CRM matched to your size", "Leads and follow-ups in one place"],
                ["Backups", "Automatic backups of everything above", "Protection against mistakes and ransomware"]),
          h("Keep costs predictable"),
          ul("Prefer fixed monthly plans over pay-per-use for basic tools.", "Pay annually where it gives a discount.",
             "Review subscriptions every quarter and cancel unused seats.",
             "Watch exchange rates: many tools bill in dollars."),
          h("Security basics that matter most"),
          ol("Turn on two-step verification for email and banking-related tools.",
             "Use a password manager instead of reusing passwords.",
             "Remove access immediately when staff leave.",
             "Train staff to recognise fake payment requests and phishing.",
             "Keep devices updated."),
          h("When to go custom"),
          p("Off-the-shelf tools stop fitting when you copy data between systems every day, when your process is your "
            "competitive edge, or when reporting takes days. That is when a custom system or integrations, often hosted "
            "in the cloud, pay for themselves."),
          faqs=[("Is the cloud reliable with Kenyan internet?",
                 "Most tools work offline or cache data. A backup internet connection, such as mobile data, is wise."),
                ("How much should an SME budget?",
                 "It varies, but a typical small team can cover essentials for a modest monthly amount per person."),
                ("Can you set this up for us?",
                 "Yes. We set up, migrate and secure cloud tools, and build custom systems when you need them.")]),

    gpost(C, "containers-vs-virtual-machines",
          "Containers vs Virtual Machines: Differences, Use Cases and How to Choose",
          "Containers and virtual machines both isolate applications, but in very different ways. Learn how they work, "
          "their strengths, and when to use Docker, VMs or both.",
          p("Virtual machines (VMs) and containers both let you run several applications on the same hardware, each "
            "isolated from the others. They solve different problems, and most modern systems use both."),
          h("Virtual machines"),
          p("A VM emulates a whole computer, with its own operating system. A hypervisor shares the physical hardware "
            "among many VMs. VMs are strongly isolated and can run any operating system, but each one carries the weight "
            "of a full OS, so they are slower to start and use more memory."),
          h("Containers"),
          p("Containers share the host's operating system kernel and package only the application and its dependencies. "
            "They start in seconds, use little memory, and behave the same on a laptop, a test server and production. "
            "Docker made them popular; Kubernetes and managed services run them at scale."),
          table(["", "Virtual machines", "Containers"],
                ["Start-up time", "Minutes", "Seconds"],
                ["Size", "Gigabytes", "Megabytes"],
                ["Isolation", "Very strong", "Strong, shares the kernel"],
                ["Portability", "Good", "Excellent"],
                ["Best for", "Mixed OS, legacy apps, strong isolation", "Modern apps, microservices, CI/CD"]),
          h("Why containers changed development"),
          ul("“It works on my machine” disappears: the same image runs everywhere.",
             "New developers can start the whole system with one command.",
             "Deployments become repeatable and easy to roll back.",
             "Many small services can share servers efficiently."),
          h("They work together"),
          p("In the cloud, containers usually run inside VMs. The provider uses VMs for isolation between customers, and you "
            "use containers for packaging and deployment. The question is rarely one or the other; it is which layer you "
            "manage yourself."),
          faqs=[("Do we need Kubernetes to use containers?",
                 "No. Docker Compose on a single server or a managed container service is enough for many applications."),
                ("Are containers secure?",
                 "Yes, with good practices: minimal base images, regular updates, non-root users and image scanning."),
                ("Should we containerise an old application?",
                 "Often yes, as it makes deployments repeatable, but test carefully and start with non-critical parts.")]),

    gpost(C, "edge-computing-africa",
          "Edge Computing and Local Cloud Regions: What They Mean for African Businesses",
          "Cloud providers are adding infrastructure closer to African users. Learn what edge computing is, how local "
          "regions and edge locations reduce latency, and which applications benefit.",
          p("For years, African internet users reached most cloud applications over long international links. That is "
            "changing. Providers now operate regions and edge locations on the continent, undersea cables have multiplied "
            "capacity, and edge platforms can run code in cities close to users. For businesses serving African customers, "
            "this opens new possibilities."),
          h("Regions, edge locations and edge computing"),
          ul("<strong>Cloud regions</strong> are full data centre clusters where you can run servers and databases.",
             "<strong>Edge locations</strong> are smaller sites, mainly used by CDNs to cache content close to users.",
             "<strong>Edge computing</strong> means running code at those edge locations, for example personalising a page or "
             "validating a request without a round trip to a distant server."),
          h("Who benefits"),
          ul("Fintech and payment apps where every millisecond affects conversion.",
             "Real-time apps: chat, live tracking, multiplayer and video.",
             "Media-heavy sites and streaming.",
             "IoT systems collecting data from sensors and devices.",
             "Organisations with data residency requirements."),
          h("What to consider"),
          ol("Check which services are actually available in a nearby region; not every service launches everywhere.",
             "Compare prices; local regions can cost more.",
             "Measure latency from your real users' networks, including mobile.",
             "Plan for resilience; one region is still a single point of failure.",
             "Keep data protection rules in mind when choosing locations."),
          h("Start simple"),
          p("For most businesses, the easiest win is a CDN with African edge locations plus a well-optimised application. "
            "Move compute closer only when measurements show latency is hurting your users or your compliance needs require it."),
          faqs=[("Is edge computing only for big companies?",
                 "No. Many edge platforms have generous free tiers and are easy to start with."),
                ("Will a local region make our app faster?",
                 "Often noticeably for local users, but measure. Application design usually matters more."),
                ("Does edge computing replace servers?",
                 "No. It complements them by handling lightweight, latency-sensitive work near users.")]),

    gpost(C, "hybrid-cloud-on-premise",
          "Hybrid Cloud: When to Keep Systems On-Premise and When to Move Them",
          "Not everything belongs in the cloud. Learn how hybrid setups combine on-premise and cloud systems, which "
          "workloads suit each, and how to connect them securely.",
          p("“Move everything to the cloud” is not always the right answer. Factories, hospitals, schools and retailers "
            "often have systems that must keep working when the internet does not, or equipment that only talks to local "
            "computers. A hybrid setup keeps those on-site while moving the rest to the cloud."),
          h("Good candidates to keep on-premise"),
          ul("Point-of-sale and operations that must work during internet outages.",
             "Machines, scanners and devices connected to local software.",
             "Very large files used locally every day, such as video editing or imaging.",
             "Systems with strict local-hosting requirements."),
          h("Good candidates for the cloud"),
          ul("Email, documents and collaboration.", "Customer-facing websites and apps.", "Reporting and dashboards.",
             "Backups and disaster recovery.", "Anything accessed by people in many locations."),
          h("Connecting the two"),
          ol("Secure tunnels (site-to-site VPN) between your office and the cloud network.",
             "Synchronisation: local systems keep working offline and sync to the cloud when connected.",
             "APIs: local systems push data to cloud services, rather than exposing local servers to the internet.",
             "Single sign-on so staff use one identity everywhere."),
          h("Design for offline first"),
          p("In markets with unreliable connectivity, the best hybrid systems treat the internet as a bonus, not a "
            "requirement. Sales are recorded locally and synced later; stock levels update when the connection returns; "
            "conflicts are resolved by clear rules. Users barely notice outages."),
          faqs=[("Isn't hybrid more complex?",
                 "Slightly, but often far more practical than forcing everything into one model."),
                ("How do we back up on-premise systems?",
                 "Automatically to the cloud, encrypted, with regular restore tests."),
                ("Can you build offline-first systems?",
                 "Yes. We regularly build POS and field apps that work offline and sync safely.")]),

    gpost(C, "saas-vs-self-hosted-software",
          "SaaS vs Self-Hosted Software: How to Decide for Your Business Tools",
          "Should you subscribe to a SaaS product or host open-source software yourself? Compare cost, control, security, "
          "customisation and maintenance before you choose.",
          p("For almost every business tool, from CRM and helpdesk to analytics and project management, there is a SaaS "
            "subscription and an open-source alternative you can host yourself. The subscription is easy. Self-hosting "
            "looks free. Neither is the whole story."),
          table(["", "SaaS", "Self-hosted"],
                ["Upfront effort", "Sign up and go", "Install, configure, secure"],
                ["Ongoing cost", "Per user, per month", "Server plus maintenance time"],
                ["Updates", "Automatic", "Your job"],
                ["Customisation", "Within the product's limits", "Unlimited"],
                ["Data control", "With the vendor", "With you"],
                ["Best when", "Standard needs, small team", "Specific needs, data control, scale"]),
          h("Total cost of ownership"),
          p("Compare honestly over three years. For SaaS, include price increases and extra seats as you grow. For "
            "self-hosted, include the server, backups, updates, security patches and the hours someone spends looking "
            "after it. Self-hosting is cheaper mainly when you have many users or the skills in-house already."),
          h("Questions to ask"),
          ol("Is this tool part of what makes us different, or a commodity?", "How sensitive is the data in it?",
             "Can we export our data in a usable format if we leave?", "How many users will we have in two years?",
             "Who will maintain it, and what happens when they leave?"),
          h("A balanced approach"),
          p("Use SaaS for commodity tools where the vendor does it better than you could. Build or self-host where your "
            "process is unique, where data sensitivity demands control, or where per-user pricing becomes painful. "
            "Connect everything with integrations so data flows instead of being retyped."),
          faqs=[("Is open-source software secure?",
                 "Popular projects are often very secure, but only if you keep them updated."),
                ("Can we migrate from SaaS to self-hosted later?",
                 "Usually, if the SaaS allows full data export. Check before you commit."),
                ("Can you build a custom tool instead?",
                 "Yes. When neither option fits your process, a custom system can be the most cost-effective path.")]),

    gpost(C, "cloud-vendor-lock-in",
          "Cloud Vendor Lock-In: How Worried Should You Be, and How to Reduce It",
          "Every cloud service ties you to a provider to some degree. Learn where lock-in actually hurts, where it is worth "
          "accepting, and practical ways to keep your options open.",
          p("Vendor lock-in is the cost and difficulty of moving away from a provider. Some lock-in is unavoidable and "
            "even sensible: deeply integrated services are often why the cloud is productive. The goal is not zero "
            "lock-in, but lock-in you chose deliberately."),
          h("Where lock-in hurts most"),
          ul("<strong>Proprietary databases</strong> with unique data models and query languages.",
             "<strong>Data volume</strong>: moving terabytes out costs time and egress fees.",
             "<strong>Event-driven glue</strong> between many provider-specific services.",
             "<strong>Identity and security policies</strong> written in one provider's format.",
             "<strong>Team skills</strong> tied to one platform."),
          h("Where it is usually fine"),
          ul("Managed versions of open standards, such as PostgreSQL, Redis or Kubernetes.",
             "Object storage with S3-compatible APIs.", "CDNs and DNS, which are easy to switch.",
             "Services where switching cost is low compared with the value."),
          h("Practical ways to reduce it"),
          ol("Prefer open standards and open-source engines.", "Package applications in containers.",
             "Keep infrastructure as code.", "Isolate provider-specific code behind your own interfaces.",
             "Keep regular exports or backups of data in standard formats.",
             "Negotiate data export terms in contracts."),
          h("Make a conscious trade-off"),
          p("Before adopting a proprietary service, write down what it saves you and what leaving would cost. If the "
            "saving is large and the exit is manageable, use it. That simple discipline prevents painful surprises years later."),
          faqs=[("Is Kubernetes the answer to lock-in?",
                 "It helps with compute portability, but data, identity and managed services still tie you in."),
                ("Should startups worry about lock-in?",
                 "Less than about shipping. Use portable defaults and move fast."),
                ("How long does moving providers take?",
                 "From weeks to many months, depending on data size and how provider-specific the setup is.")]),

    gpost(C, "well-architected-cloud-pillars",
          "The Well-Architected Cloud: Six Pillars for Reliable, Secure and Cost-Effective Systems",
          "Cloud providers describe good architecture in a set of pillars: operational excellence, security, reliability, "
          "performance, cost and sustainability. Here is what each means in practice.",
          p("Major cloud providers publish frameworks describing what good cloud architecture looks like. The names vary "
            "slightly, but they agree on six areas. Reviewing your system against them is one of the fastest ways to find "
            "risks before they become incidents."),
          h("1. Operational excellence"),
          p("Can you deploy safely, see what is happening and respond quickly? Look for automated deployments, "
            "infrastructure as code, monitoring, runbooks and a habit of learning from incidents."),
          h("2. Security"),
          p("Strong identity and least-privilege access, encryption, network separation, audit logging, and automated "
            "detection of risky configuration. Security should be built in, not bolted on."),
          h("3. Reliability"),
          p("The system recovers from failure automatically. That means running across availability zones, health checks, "
            "backups you have restored, and designs that degrade gracefully when a dependency fails."),
          h("4. Performance efficiency"),
          p("Using the right resource types and sizes, caching, CDNs, and measuring performance from the user's point of "
            "view, then improving the slowest parts first."),
          h("5. Cost optimisation"),
          p("Paying only for what delivers value: right-sizing, scheduling, commitment discounts, storage tiers, and clear "
            "ownership of costs."),
          h("6. Sustainability"),
          p("Using resources efficiently also reduces energy use: fewer idle servers, efficient code, and data you do not "
            "keep forever."),
          h("Running a review"),
          ol("Pick one important system.", "Go through each pillar with the people who build and run it.",
             "List risks and rate them high, medium or low.", "Fix the high risks first.",
             "Repeat every six months or after major changes."),
          faqs=[("Is this only for large companies?",
                 "No. The questions apply to any system, and small teams often find the biggest quick wins."),
                ("How long does a review take?",
                 "A focused review of one system can be done in a day or two."),
                ("Can you review our architecture?",
                 "Yes. We run architecture reviews and deliver a prioritised improvement plan.")]),
]
