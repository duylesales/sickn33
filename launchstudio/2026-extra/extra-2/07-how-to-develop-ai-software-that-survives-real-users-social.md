An open letter to every founder who takes payments through webhooks

Dear founder,

How does your app decide that a payment really succeeded?

Joris Bakker, a former high-school teacher in Leiden, built LeerPad with Bolt: an AI-assisted online course platform with Mollie for subscription payments. It grew from a small pilot to several hundred paying students within two months.

Then a support ticket flagged a student with full course access and no matching successful payment in Mollie's dashboard.

LaunchStudio's review found the cause. LeerPad's webhook handler processed "payment succeeded" events without verifying the request's signature. Any correctly formatted payload, forged or genuine, granted access.

The fix: proper signature verification on the webhook endpoint, so only genuinely signed events from Mollie can grant access. It closed the gap before it could be exploited at any larger scale. Webhook security and payment reconciliation hardening: 10 business days, €3,200.

"We caught one account this way through pure luck - a mismatched support ticket. There could easily have been others we never noticed at all." - Joris Bakker

Verify every signature,
The LaunchStudio team

P.S. If someone sent your webhook a fake "payment succeeded" today, would your app believe it?

https://launchstudio.eu/en/blog/how-to-develop-ai-software-that-survives-real-users

#SaaSFounder #LaunchStudio #Manifera #AISecure #Payments
