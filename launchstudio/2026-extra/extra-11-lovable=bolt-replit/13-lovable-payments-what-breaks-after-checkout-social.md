CASE FILE: Nineteen customers nobody was charging

SUBJECT: Kruidenbox, monthly herb-growing subscriptions for home gardeners, built in Lovable with Mollie by Lieke Verbeek. Month one: 140 subscribers, money arriving, boxes shipped.

TRIGGER: In month three, her accountant asked why revenue hadn't grown while subscriber numbers had.

EVIDENCE: The first-ever reconciliation found three separate faults:
- Nineteen subscriptions had failed to renew (expired cards, a changed bank account). With no webhook handling for failed renewals, those customers kept full access and kept receiving boxes for two months without paying.
- Four cancelled customers were still being charged, because cancellation updated her database but never told Mollie.
- Two payments were recorded twice, because the webhook endpoint had no idempotency check and Mollie had retried.

REMEDY (Launch & Grow scope, completed in 7 business days, €3,300):
- Webhook handling rebuilt with signature verification and idempotency.
- Entitlement derived from live payment state, not a one-time flag.
- A dunning flow emailing customers on failed renewal, suspending after two attempts.
- Cancellation wired through to the provider.
- A weekly reconciliation report in her inbox.

VERDICT: The nineteen lapsed subscribers were contacted and eleven reinstated. The four over-charged customers were refunded before any chargeback. From the next cycle, monthly revenue matched provider settlements exactly.

STATEMENT: "I thought the payment integration was the part I had finished. It turned out to be the part I had started." - Lieke Verbeek

When did you last reconcile your subscriptions against your payment provider?

https://launchstudio.eu/en/blog/lovable-payments-what-breaks-after-checkout

#Mollie #Stripe #Fintech #Subscriptions #LaunchStudio #Manifera
