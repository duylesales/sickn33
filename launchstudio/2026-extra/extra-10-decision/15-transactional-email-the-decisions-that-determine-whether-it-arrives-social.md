Shared sending domain vs its own. Bloomtrail, before and after.

Ingrid Larsen built Bloomtrail in Lovable, a subscription box service for houseplant care. Signup confirmation and order emails went through her email platform's default shared domain, because it worked instantly in testing. Every test email landed straight in her own inbox.

BEFORE ➜ AFTER

Three weeks after launch, dozens of new accounts never completing email verification ➜ Verification completion across all providers matching Gmail's within a week
Verification emails not even reaching spam at Outlook and Hotmail, just silently dropped ➜ Emails arriving at Outlook and Hotmail addresses
Gmail, including Ingrid's own test account, working fine, so nothing looked wrong ➜ Tested across providers, not just her own inbox
A shared sending domain whose reputation had been damaged by unrelated customers on the same platform tier ➜ Bloomtrail's own dedicated sending subdomain
No authentication records ➜ SPF, DKIM and DMARC configured and verified as passing
Problems discovered through a support pattern weeks later ➜ Bounce and complaint handling that catches reputation issues automatically
Blaming the signup form ➜ An estimated quarter of signups recovered that had been silently lost

Launch & Grow package, email deliverability setup: resolved in 4 business days.

"I kept blaming my signup form. It never occurred to me the email itself just wasn't showing up for half my new customers, and nothing in my dashboard told me that was happening." - Ingrid Larsen

Have you sent your verification email to an Outlook address from production?

https://launchstudio.eu/en/blog/transactional-email-the-decisions-that-determine-whether-it-arrives

#IndieHacker #Deliverability #ProductionReady #SaaS #LaunchStudio #Manifera
