A letter to the founder whose freelancer has gone quiet

Dear founder,

When a "quick fix" waits 18 days, it's time to look at what nobody has checked.

Tomasz runs a curated subscription box service for coffee enthusiasts. He built the ordering and subscription platform in Windsurf and hired a marketplace freelancer to maintain it. For two months it worked: small fixes, quick turnarounds, reasonable invoices.

By month four:
- a promised quick fix to subscription renewals had sat unfinished for 18 days,
- asked directly about the Row Level Security policies, the freelancer admitted he "hadn't really looked at that part",
- two weeks later, he went silent for six days during a customer billing dispute, and Tomasz couldn't explain why that customer had been charged twice.

What LaunchStudio's audit found:
- RLS only partly enforced: subscription records were scoped correctly, but the billing-history table was exposed to any authenticated user,
- no idempotency handling on the Stripe webhook, which explained the duplicate charge.

What the team did:
- closed both gaps,
- added Sentry error tracking,
- documented the whole schema and deployment process, so no future engagement starts from zero.

€2,100 with the Launch & Grow Package, completed in 9 business days. Zero duplicate charges in the six weeks after the fix, and infrastructure any future engineer can pick up and maintain, not just one person.

Document it once, own it for good,
The LaunchStudio team

P.S. If your freelancer disappeared tomorrow, could anyone else run your app?

https://launchstudio.eu/en/blog/when-to-fire-freelancer-hire-launchstudio

#LaunchStudio #Manifera #AISaaS #FreelancerVsAgency #ProductionHardening
