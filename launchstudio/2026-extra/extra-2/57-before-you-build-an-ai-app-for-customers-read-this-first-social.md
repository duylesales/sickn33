An open letter to every marketplace founder whose fulfilment runs on webhooks

Dear founder,

When a seller says they were told to ship the same order twice, what's your first guess?

Cas Willemsen, a former craft fair organiser in Heerlen, built HandwerkMarkt with Lovable: an AI-assisted handmade craft marketplace connecting independent artisans with buyers, automatically sending sellers fulfilment notifications when payment is confirmed. An artisan reported being told to ship the same order twice within a short window. Everyone assumed it was a one-off glitch or the seller's own mistake.

LaunchStudio's review found the real cause. A payment-confirmation webhook had been redelivered, and HandwerkMarkt's fulfilment logic treated it as a completely new event, triggering a duplicate shipping instruction for an order paid for only once. Not a one-off: a systemic pattern that could affect any order, any seller, at any time.

The fix: idempotent event handling across the whole webhook-driven fulfilment process, so a redelivered notification is recognised and safely ignored. It applies to every seller on the platform. Idempotent webhook processing implementation: 6 business days, €1,700.

"We genuinely assumed it was a one-off mistake on the seller's end, purely because that seemed like the most obvious explanation. It took a specific technical review to reveal it was actually a systemic pattern that could affect any order, any seller, at any time." - Cas Willemsen

Expect every webhook twice,
The LaunchStudio team

P.S. What would your app do if it received the same payment confirmation twice?

https://launchstudio.eu/en/blog/before-you-build-an-ai-app-for-customers-read-this-first

#AINativeFounder #LaunchStudio #Manifera #AISecure #Payments
