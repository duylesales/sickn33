Two customers, charged twice in the first week. AdemRuimte, before and after.

Sanne Bruggeman, a former yoga instructor in Deventer, built AdemRuimte with Lovable: an AI tool recommending personalised breathing and mindfulness sessions on a simple monthly subscription, with Mollie for payments. She tested checkout successfully several dozen times before a small launch to her yoga community. Within the first week, two customers reported being charged twice. Both had hit a brief connectivity delay, the page seemed to hang, and they clicked "subscribe" again.

BEFORE ➜ AFTER

No idempotency protection: every click started a separate charge ➜ Idempotency keys, so a retried checkout within a short window is recognised and safely ignored
Clean, single-attempt testing that never clicked twice ➜ The payment flow audited for real-world behaviour on slow connections
Payment confirmation not properly verified ➜ Proper webhook verification
Partial failures left unhandled ➜ Reconciliation handling for partial failures
A launch she'd felt good about, shaken ➜ A hardened payment flow

5 business days. €1,400.

"I tested checkout probably thirty times myself and it always worked exactly once per click, because I always waited patiently and never had a reason to click twice. Two real customers on slow connections did exactly that in the first week, and I had no idea my app would just charge them again instead of recognizing it was the same request." - Sanne Bruggeman

What happens in your checkout when an impatient customer clicks twice?

https://launchstudio.eu/en/blog/payment-integration-where-vibe-coded-apps-break-first

#AINativeFounder #LaunchStudio #Manifera #VibeCoding #PaymentSecurity
