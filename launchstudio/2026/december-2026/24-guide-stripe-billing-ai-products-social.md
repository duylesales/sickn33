Two identical charges (dramatized, real facts)

SUBSCRIBER (by email): Why do I see two identical charges on my card for the same billing period?
DANIEL: That shouldn't be possible. Checkout works.

Daniel Smit, a freelance graphic designer in Gouda, had built OntwerpFlow in Lovable: a proposal and invoicing tool for freelance designers, with a Stripe checkout for the monthly tier. Signups were charged correctly. Three weeks after launch, he started digging.

DANIEL: My webhook handler processes "invoice.paid" by creating a new subscription record every time.
DEVELOPER FORUM: Stripe sometimes delivers the same event more than once. By design, for reliability.
DANIEL: So when it arrives twice, the charge-confirmation logic runs twice.

He found LaunchStudio through that forum thread on Stripe webhook idempotency in AI-generated apps.

LAUNCHSTUDIO: We rebuild the handler to be idempotent. It checks whether an event was already processed before acting.
DANIEL: And the customers already affected?
LAUNCHSTUDIO: We reconcile and refund the double charges. Then we add subscription state synchronisation, so Stripe's records and your database can't drift apart again.

€1,650 for the billing system audit and remediation, resolved in 6 business days.

All six affected customers were refunded within 24 hours of Daniel identifying the issue, with a personal apology email. Unexpectedly, it improved retention: customers noticed the fast, transparent response. Zero billing incidents in the four months after the fix.

"I built the 'happy path' checkout flow fine. It was the invisible stuff - webhooks firing twice - that actually charged people money incorrectly. LaunchStudio fixed the plumbing I didn't know was leaking." - Daniel Smit, OntwerpFlow

What does your webhook handler do when the same event arrives twice?

https://launchstudio.eu/en/blog/guide-stripe-billing-ai-products

#Stripe #LaunchStudio #Manifera #AINativeFounder #SaaS #Billing
