CASE FILE: The invoice that didn't match the dashboard

SUBJECT: ParseFlow, a document-processing API for small accounting firms, built mainly in Cursor with AI-generated billing logic by founder Daan Kuiper. Launched with per-document usage pricing.

INCIDENT: Two months in, a customer disputed an invoice roughly triple what their own usage dashboard showed. Daan first assumed a display bug on the dashboard.

EVIDENCE: A LaunchStudio review of the metering code found the real cause:
- Failed processing attempts were automatically retried by the system.
- Each retry was counted as a separate billable event.
- Only the successful attempt actually delivered a result to the customer.
- Under normal conditions the gap was small enough to go unnoticed.
- One customer's documents often triggered retries because of file format issues, so the overcount compounded into a bill nearly three times too high.

REMEDY (Launch & Grow Package, metering pipeline rebuild and reconciliation logic, live in 13 business days, €3,400):
- Count only successfully delivered results.
- A reconciliation step matching the billing count to the dashboard count before each invoice is generated.

VERDICT: The exact gap behind the dispute was closed, and prevented from recurring for any other customer.

STATEMENT: "I didn't even know 'metering' was a separate thing from 'billing' until this happened. My AI tool built a checkout button. It never built a way to count correctly, and I had no idea that gap existed until a customer found it for me." - Daan Kuiper

Does your billing count retries as separate usage?

https://launchstudio.eu/en/blog/subscriptions-one-time-or-usage-based-choosing-before-you-build

#SaaS #BillingArchitecture #LaunchStudio #Manifera #StartupGrowth #ProductionReady
