€950 and four wishes. PawPortal, step by step.

STEP 1: The plan
Sanne Vermeulen, a former veterinary nurse in Deventer, built PawPortal with Lovable: a small platform where independent pet-care providers keep client records, vaccination dates and visit notes. She had €950 left, a waiting list of eleven providers, and a plan to spread it across "security, payments, email and hosting".

STEP 2: The ten-minute reorder
The scoping call found PawPortal's Supabase tables had row-level security disabled entirely. Every provider account could read every other provider's client records, including addresses and medical notes.

STEP 3: What could wait
The eleven providers had already agreed to pay by bank transfer for the first quarter, and email confirmations could be sent by hand at that volume. Spending €400 on Stripe while client records were readable across accounts would have been buying the wrong thing beautifully.

STEP 4: One thing, done thoroughly
- Row-level policies scoped to the provider that owns each record, enforced server-side, not in frontend routing.
- An exposed mapping API key moved behind a server route and rotated.
- A nightly database dump to storage outside the primary provider, with one restore performed and documented.
Launch Ready Package, access control and secrets hardening: live in 7 business days, €950.

STEP 5: The launch
PawPortal launched three weeks later with eleven paying providers, invoicing manually.

STEP 6: The next step, paid by revenue
A proper €2,400 payments-and-email engagement, funded from the first quarter's revenue instead of Sanne's savings.

"I came in wanting four things and left with one. Six months on, it was obviously the right one - the other three were things I could do by hand, and that one wasn't." - Sanne Vermeulen

With a small budget, which one thing can't you do by hand?

https://launchstudio.eu/en/blog/under-1000-euro-what-you-can-and-cant-fix-before-launch

#IndieHacker #ProductionReady #SaaS #FounderLife #LaunchStudio #Manifera
