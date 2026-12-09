Fenna Kuipers' dashboard was genuinely lovely. It was also completely empty.

Fenna, a former agency account director in Haarlem, used v0 to build the interface for Studiobalans: a workload and capacity dashboard for small creative studios. Capacity heatmaps, per-person utilisation bars, a booking modal, an invoice-forecast panel. Two studio owners saw a demo and asked when they could start paying.

The demo ran entirely on invented data.

No accounts. No database. No notion of a studio owning anything. The utilisation numbers came from an array in a file.

The scoping conversation spent most of its time on one tricky data question buried in the product: freelancers work across multiple studios. A person's capacity had to be shared between organisations, while their rates and notes stayed private to each studio. Getting that wrong would have been very expensive to undo later.

So LaunchStudio built what sat underneath the picture:
- a real data model handling cross-studio freelancers,
- Supabase Auth with per-organisation permissions enforced in the database,
- Mollie subscriptions with cancellation and failed-payment handling,
- daily backups.

Launch & Grow: live in 13 business days, €3,400.

The v0 interface stayed pixel-for-pixel unchanged, still reading the same component props, now filled with real numbers.

"I thought I'd built a product with placeholder data in it. What I'd actually built was a very convincing picture of one. The thing that unsettled me was how few people could tell the difference - including me." - Fenna Kuipers

Is your product running on real data, or on a very convincing picture of it?

https://launchstudio.eu/en/blog/from-v0-ui-to-actual-product-what-sits-between

#AICoding #NoCode #LaunchStudio #Manifera #ProductionReady #FounderLife
