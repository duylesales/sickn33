An open letter to every founder whose app is about to connect to a billing provider

Dear founder,

Every manual test you've run passes. Have you tested what happens when a webhook arrives twice?

Milan Verhagen, a founder in Zwolle, built KlantStroom with Cursor: a CRM for small sales teams handling leads, deals and customer records. Several paying teams were onboard. Every manual test passed cleanly, and he had no reason to suspect anything structural.

Before integrating a billing provider, he scheduled a LaunchStudio review. Tracing the webhook handler that creates customer records showed the problem. Most integration providers routinely retry a webhook when a response is slow. In KlantStroom, a retried delivery could create two identical customer records instead of one, because there was no unique constraint and no idempotency check on incoming events. It hadn't caused visible damage yet, but duplicates would eventually corrupt reports, and then billing.

LaunchStudio:
- added an idempotency key check on the webhook handler,
- added a unique constraint on the customer table,
- cleaned up the handful of duplicate records that had already quietly built up.

Nothing else in KlantStroom had to change. The fix was isolated to exactly where the risk lived. Webhook idempotency fix, unique constraint and duplicate cleanup: 3 business days, €750. Duplicate creation is now structurally impossible, not just unlikely.

"I'd tested that flow a dozen times myself and never hit the bug. It only showed up when the review traced what happens under conditions I'd never have thought to simulate." - Milan Verhagen

Expect every event twice,
The LaunchStudio team

P.S. What would your app do with the same webhook delivered twice?

https://launchstudio.eu/en/blog/engineer-interview-reviewing-vibe-coded-apps

#AINativeFounder #LaunchStudio #Manifera #VibeCoding #ProductionReady
