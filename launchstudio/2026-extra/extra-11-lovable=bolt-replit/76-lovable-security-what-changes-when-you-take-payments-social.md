Taking payments through a webhook? Tick what's true:

☐ The endpoint accepts any request that reaches it
☐ It doesn't verify the provider's signature
☐ Its address follows an obvious pattern
☐ Retried notifications aren't deduplicated
☐ Nobody reconciles against the provider monthly

How many did you tick? Bas Tolhuizen's platform ticked the first four.

Bas built Lesgeld with Lovable, fee collection for music schools, driving instructors and sports clubs around Roermond: roughly €40,000 a month across 31 organisations. The payment integration came from a single session and worked fine for paying customers.

What happened:
✔ Someone found the webhook address and sent a forged payment-succeeded event. It worked
✔ Over eleven days, 23 organisation accounts were activated without a single payment
✔ Several were then used to collect real money from real parents, with his platform in the middle
✔ He found it in a monthly reconciliation that didn't balance
✔ Replay testing also revealed four duplicate subscriptions from retried notifications, quietly overcharging four organisations

Nine business days of work: signature verification, with every historical event re-validated against the provider to identify the 23 fraudulent accounts. Deduplication. Plans and amounts set server-side. The endpoint moved to a reliably reachable deployment after two legitimate notifications were missed. Rate limiting and fraud tooling after signs of card testing. An immutable audit trail for every money operation. Refund and plan-change rights limited to Bas and his bookkeeper. A defined failed-payment sequence. €4,300.

Fraudulent accounts closed, parents refunded by the provider, and Bas covered about €2,100 in fees and reversals. Reconciliation has balanced every month since.

"Anyone who knew the address of one endpoint could tell my product that they had paid. Twenty-three of them did, and then collected money from parents through my platform." - Bas Tolhuizen

Does your payment webhook verify that the provider actually sent it?

https://launchstudio.eu/en/blog/lovable-security-what-changes-when-you-take-payments

#Payments #Webhooks #Lovable #FinTech #LaunchStudio #Manifera
