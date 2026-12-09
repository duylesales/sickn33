Myths about adding payments to a marketplace.

Bram Hoekstra built Vakwerk, a marketplace connecting independent tradespeople with homeowners, with Bolt for the frontend and a Supabase backend. Clients paid upfront through Stripe. Vakwerk held the funds until a job was marked complete, then paid the tradesperson their share minus a platform fee, sometimes days or weeks later.

MYTH: It's just Stripe with extra steps.
FACT: The moment Vakwerk held client funds before releasing them, it was functionally providing a payment service, not merely charging a card.

MYTH: One Stripe balance is fine if the database tracks who's owed what.
FACT: The review found one pooled balance for every client's held payment with no segregation, a database balance field overwritten on every transaction with no audit trail, and no reconciliation between what Supabase said tradespeople were owed and what Stripe actually held.

MYTH: Webhooks from Stripe can be trusted as they arrive.
FACT: The endpoint accepted Stripe events without signature verification. That gap was closed.

MYTH: You'll have to become a payment institution to fix this.
FACT: Held funds were routed through a BaaS partner offering compliant escrow-style holding with safeguarding built in. The balance field became an append-only ledger table, and a nightly reconciliation job was added. Launch & Grow Package: live in 3 weeks, €6,200 plus €49/month managed monitoring.

Vakwerk relaunched with a partner handling safeguarding and reporting, so Bram could focus on growth instead of a compliance burden he'd never planned to carry.

"I thought I was building a marketplace with a payment feature. I was actually building a small payment institution and didn't know it until someone explained what 'holding funds' meant legally." - Bram Hoekstra

Does your product hold anyone else's money, even for a day?

https://launchstudio.eu/en/blog/fintech-prototypes-what-changes-when-youre-moving-real-money

#FinTech #PSD2 #StartupFounders #Marketplace #LaunchStudio #Manifera
