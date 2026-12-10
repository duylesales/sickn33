A letter to the founder offered "free" development by a university capstone team

Dear founder,

Student projects end when the semester does. Your product doesn't.

Sofia Marchetti, an Italian founder, used Lovable to build a campus marketplace where students buy and sell secondhand textbooks and furniture. She partnered with a local university's capstone programme to add a payment and escrow feature over one semester.

What the capstone delivered:
- a working demo by the final presentation.

What it didn't:
- payment error handling,
- refund logic,
- any meaningful security review.
The semester ended first, and the team graduated two weeks later.

With real students about to use the app for actual money, Sofia brought in LaunchStudio to review and complete the work. What LaunchStudio did:
- audited the payment flow,
- replaced an unverified client-side transaction confirmation with a signed Stripe webhook,
- implemented Row Level Security across the escrow and transaction tables,
- added monitoring to catch failed transactions before students noticed.
€2,600 with the Launch & Grow Package, production-hardened and deployed in 8 business days.

Sofia launched the payment feature to her campus community with a production-grade transaction flow, without the silent payment failures and data-exposure risk the unfinished build would have carried into real use.

Finish what handles money,
The LaunchStudio team

P.S. Who is responsible for your payment code after the people who wrote it have moved on?

https://launchstudio.eu/en/blog/launchstudio-vs-university-capstone-team

#LaunchStudio #Manifera #AISaaS #StartupFounders #ProductionReady
