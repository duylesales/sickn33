CASE FILE: Three numbers that should have matched

SUBJECT: Ploegkracht, a shift-planning SaaS for Dutch hospitality groups, built with Lovable and refined in Cursor by Thomas Vroegh, a founder in Groningen.

CONTEXT: Six months after launch: 74 paying accounts, and an MRR figure Thomas trusted enough for an investor update.

EVIDENCE: The payment dashboard, the internal MRR number and the invoice ledger disagreed by roughly 9%. Three defects, each invisible on its own:
- Webhook events processed without deduplication, so retried events created duplicate subscription rows for eleven accounts.
- Downgrades applied immediately, generating credits the internal MRR calculation ignored.
- Plan entitlements stored in a cached boolean that never updated on cancellation, so six churned accounts kept full access, one of them for four months.

REMEDY (LaunchStudio, fixed price €3,900, live in 10 business days):
- An event ID table with a unique constraint.
- Background-job processing behind a 200 acknowledgement.
- Entitlements read from a single subscription record on every server-side request.
- Downgrades moved to period end, with a clear message in the UI.
- Invoice numbering included in scope.

VERDICT: The three numbers reconciled to the cent. The six accounts using the product for free were converted or closed, and the investor update went out with a figure the bookkeeper signed off on.

STATEMENT: "Nobody warns you that billing bugs don't look like bugs. Everything worked. The number was just wrong, in my favour, until my accountant found it - and then it was very much not in my favour." - Thomas Vroegh

Do your payment dashboard, MRR figure and invoices agree to the cent?

https://launchstudio.eu/en/blog/subscription-saas-what-must-work-before-first-charge

#SaaS #Billing #LaunchStudio #Manifera #StartupGrowth #GDPR
