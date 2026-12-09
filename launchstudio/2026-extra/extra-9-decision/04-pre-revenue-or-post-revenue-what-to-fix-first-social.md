Free beta vs €19 a month: how the first payment reorders the list. Kwekerij, before and after.

Bram Nauta ran Kwekerij, a Groningen-based inventory and order SaaS for small plant nurseries, built with Bolt and running for five months with forty free beta users. He had budgeted €4,000 for monitoring, a staging environment and a performance pass. Then two beta nurseries asked to start paying, €19 a month each, and he took the money before thinking about what it changed.

BEFORE ➜ AFTER

Monitoring, staging and performance at the top of the list ➜ Staging and performance moved to a postpone list, with triggers written next to them
Subscription status read from the most recent webhook received ➜ Proper plan state in the database, idempotent webhook handling and a dunning sequence
A duplicate or missed webhook leaving a customer in the wrong state, undetected ➜ Plan state that can't silently drift
Automatic backups with three-day retention, never restored ➜ A nightly dump to separate storage, with a documented restore Bram performed himself
Product photo URLs guessable across accounts (nursery_id on orders, not on uploads) ➜ Scoped storage paths for uploads
No visibility on critical endpoints ➜ Endpoint monitoring on signup and the webhook receiver

Launch & Grow Package, payment state, storage isolation, backup and monitoring: delivered in 13 business days, €3,900 + €49/month. Over the next quarter, Kwekerij grew from two paying nurseries to thirty-one without a billing incident. The first failed renewal, in month three, from an expired card, was recovered by the dunning sequence, not discovered in a revenue report.

"Taking €38 a month didn't feel like a milestone. It turned out to be the moment half my priority list became obsolete and a different half became urgent." - Bram Nauta

What changed on your priority list the day your first customer paid?

https://launchstudio.eu/en/blog/pre-revenue-or-post-revenue-what-to-fix-first

#SaaS #StartupGrowth #LaunchStudio #Manifera #ProductionReady #GDPR
