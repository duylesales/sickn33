A marketplace that only worked with one user. Priya's launch, in numbers.

5 weeks
Priya Nataraj spent in Windsurf building a freelance marketplace connecting boutique video editors with small e-commerce brands: escrow-style payments, portfolio uploads, and a matching algorithm she tuned herself.

1 user
Every test she ran worked beautifully, with her as the only user. She hadn't considered both sides of every transaction being live at once, each expecting files and payment details to stay private.

2 weeks
Before her planned launch, she brought in LaunchStudio.

2 tables
projects and payouts. Windsurf had scaffolded RLS in the schema, but left both readable by any authenticated user.

0 server checks
The escrow release ran entirely client-side, with nothing confirming a client had approved final delivery before funds moved.

3 fixes
- RLS policies scoped to both client and freelancer roles.
- Escrow release rebuilt as a signed backend function, triggered only by verified Stripe events.
- Sentry monitoring across both payment paths.

9 business days
Production-ready and deployed. €3,100 with the Launch & Grow Package.

On schedule
Priya launched when she'd planned to.

340
Freelancers onboarded in the first month.

0
Cross-account data exposure incidents, including in a coordinated beta test where she deliberately tried to open another account's project files and was blocked at the database layer.

Have you tested your app with two users who shouldn't see each other's data?

https://launchstudio.eu/en/blog/cursor-vs-bolt-vs-launchstudio-finish-saas

#LaunchStudio #Manifera #AISaaS #CursorAI #BoltAI
