The customer who was charged twice (dramatized, real facts)

CUSTOMER: I've been charged twice for the same invoice.
VASIL: That shouldn't be possible. Let me check the logs.
(Scrolling.)
VASIL: Stripe sent the same payment_intent.succeeded event... twice. A few seconds apart.
VASIL: And my handler ran "mark invoice paid and trigger the payout" both times. Two payouts for one payment.

Vasil Petrov built Ledgerly with Cursor, a simple invoicing tool for freelancers. Its Stripe webhook handling updated invoice status directly inside the webhook route: no queue, no retry logic, just an inline database update.

ENGINEER: Stripe's documentation warns about this. When a receiving server responds slowly, its retry behaviour can deliver the same event twice.
VASIL: I read that. I thought it wouldn't happen to me.
ENGINEER: So: a processed_webhook_events table keyed on Stripe's event ID, checked before any side effect runs.
VASIL: And the payout logic?
ENGINEER: Out of the webhook handler, into a background job with retry and backoff. Plus a dead-letter path that alerts you directly if a payout job fails all its retries, instead of failing silently.

The double-payout bug became structurally impossible. In the following month, two near-miss duplicate deliveries were absorbed by the idempotency check, with zero customer impact and a log entry Vasil could actually see. Launch Ready engagement, webhook and background job hardening: delivered in 5 business days.

"I'd read that Stripe webhooks could arrive twice and thought 'that won't happen to me.' It happened in the first month, to a real customer, for real money." - Vasil Petrov

What does your webhook handler do if the same event arrives twice?

https://launchstudio.eu/en/blog/background-jobs-what-should-never-happen-during-a-web-request

#IndieHacker #Stripe #ProductionReady #SaaS #LaunchStudio #Manifera
