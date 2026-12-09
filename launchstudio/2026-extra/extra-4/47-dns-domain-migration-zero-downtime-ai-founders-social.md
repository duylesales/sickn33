An open letter to every founder switching to a custom domain on launch day

Dear founder,

It looks like a simple step: update the DNS records and point your new domain at the app. Milo Prins thought so too.

Milo, a founder in Purmerend, built ReisPlanner with Bolt: a travel itinerary SaaS. During development it ran on a temporary subdomain. On launch morning, he switched to his purchased custom domain.

What he hadn't accounted for was the existing DNS record's TTL, left at its long default value. Resolvers that had already cached the old configuration kept using it for hours. Resolvers that refreshed sooner picked up the new domain right away. The result: a patchy, unpredictable eight-hour window in which roughly half of ReisPlanner's launch-day visitors got a broken experience, depending only on their location and their ISP's DNS cache. On the day he could least afford it.

LaunchStudio audited the DNS configuration and rebuilt Milo's process for future changes:
- lower the TTL a full day before any planned DNS change,
- wait out the old TTL window before cutting over,
- make the actual record change when propagation will be near-instant,
- restore normal TTL only after confirming stability.

DNS audit, migration sequencing and documented cutover procedure: 2 business days, €450. Later infrastructure changes, including a hosting migration, went through with no visitor-facing downtime.

"I didn't even know DNS caching was a thing that could bite me for eight hours. It felt like such a small technical step, right up until it wasn't." - Milo Prins

Plan the cutover before the launch,
The LaunchStudio team

P.S. What's the TTL on your DNS records right now?

https://launchstudio.eu/en/blog/dns-domain-migration-zero-downtime-ai-founders

#AINativeFounder #LaunchStudio #Manifera #DNS #ZeroDowntime
