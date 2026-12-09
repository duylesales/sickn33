FactuurFlow and the VAT it got wrong on itself, stage by stage.

STAGE ONE: The irony
Quinten Adriaans, a founder in Roosendaal, built FactuurFlow with Lovable: invoicing SaaS for freelancers. A tool built to help freelancers invoice correctly was invoicing its own subscribers incorrectly. Every customer, in any EU country, was charged VAT at the Dutch rate, the only rate the AI-generated billing logic had ever been given.

STAGE TWO: Invisible for months
Early customers were mostly Dutch, so nobody noticed.

STAGE THREE: The cross-border signups
Freelancers in Belgium and Germany signed up, and their invoices didn't match what their accountants expected. A few customers flagged it. Quinten's own bookkeeper caught the rest in a routine review, and estimated a full quarter of cross-border invoices needed reissuing.

STAGE FOUR: The rebuild
LaunchStudio rebuilt the billing logic to:
- determine each customer's country from both IP and billing address,
- pull the correct VAT rate from an auto-updating EU rate table,
- apply reverse-charge automatically when a valid VAT number is provided, with VIES integration,
- regenerate the affected historical invoices with correct line items.

STAGE FIVE: The result
FactuurFlow now bills correctly in every EU country it operates in, with an audit trail an accountant can actually sign off on. VAT engine rebuild, VIES integration and historical invoice correction: 9 business days, €1,800.

"I built an invoicing tool and somehow shipped the exact bug I was trying to help my customers avoid. Fixing the tax logic properly wasn't optional - it was the whole product." - Quinten Adriaans

If a customer signed up from another EU country today, would your app charge them the right VAT?

https://launchstudio.eu/en/blog/multi-currency-vat-ai-saas-eu

#AINativeFounder #LaunchStudio #Manifera #EUVAT #SaaSFounder
