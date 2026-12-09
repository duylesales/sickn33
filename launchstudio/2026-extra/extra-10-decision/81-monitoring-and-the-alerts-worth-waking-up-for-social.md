Green dashboard, eleven days of silence (dramatized, real facts)

PUBLISHER: Hi Timo. We haven't been invoiced this month. Is something wrong?
TIMO: That's odd. Uptime's been 100% for four months.
(He checks the nightly invoice job.)
TIMO: It's been failing on start-up since the last deploy. A missing configuration value.
TIMO: For eleven days.

Timo van Loon runs Abonnee, a subscription-billing helper for small publishers, built in Cursor. His monitoring: an uptime service checking the homepage every five minutes. The website was fine. The job that generated and emailed invoices wasn't.

TIMO: How bad is it?
ENGINEER: 340 invoices outstanding across 60 accounts. Some customers assumed their subscriptions had lapsed.
TIMO: Anything else?
ENGINEER: Two more silent failures. Payment webhooks failing for three accounts since a routing change. And a weekly usage-report job producing empty reports for a month, because a query returns nothing after a schema change.
TIMO: And my uptime monitor saw none of it.
ENGINEER: It was watching the homepage.

(Two days of reconciling which invoices were sent manually in the meantime.)

The fix: heartbeat monitoring on every scheduled job, alerting when a run is missed. Synthetic checks on login and the core read path. Error tracking with account context. Webhook delivery monitoring. Alerts when expected output is absent. The nightly job failure would now be caught within an hour. Monitoring and alerting setup: 2 business days.

"My uptime monitor was green the entire time. It was telling me the truth about the only thing it was watching, which happened not to be the part that mattered." - Timo van Loon

Would you know tonight if your most important background job stopped running?

https://launchstudio.eu/en/blog/monitoring-and-the-alerts-worth-waking-up-for

#SaaS #IndieHacker #DevOps #Monitoring #LaunchStudio #Manifera
