✉️ Dear marketplace founder who pays out every Friday from a bank app,

This one's for you. Sander de Jong did exactly that.

He built Fotograafvinder with Lovable and Supabase, a marketplace where couples and companies book freelance photographers for weddings, events and portraits. Customers paid a deposit and the remainder into one Stripe account he owned. Every Friday he transferred the photographers' shares from his business account, keeping 12%.

At around 150 bookings a month, it cracked:
• His accountant questioned whether he was effectively holding client money without the right structure
• Manual transfers were error-prone
• Refunds for cancelled shoots were calculated by hand
• A wedding chargeback left him out of pocket, because the photographer had already been paid
• Payment confirmation relied on the success page, so customers who closed the browser early never showed as paid
• The Stripe secret key was in a frontend file

What LaunchStudio built in 17 business days (€6,800):
• Stripe Connect with Express accounts and Stripe's hosted onboarding, status tracked by webhooks, listings bookable only after verification
• Separate charges and transfers: the platform charges deposits and final payments, transfers release automatically when the shoot is marked complete, minus the platform fee
• Verified, idempotent webhooks for the platform and connected accounts
• Refunds that reverse transfers and fees per the cancellation policy, and a dispute evidence flow
• The key rotated and moved server-side, plus daily reconciliation

Manual Friday transfers ended. The accountant approved the structure. Over six months: around 1,100 bookings, refunds in seconds instead of an hour and two disputes won with automatically collected evidence.

"I was running a marketplace with a spreadsheet and a bank app. Stripe Connect turned it into a payment system I can actually trust." - Sander de Jong

With best wishes,
LaunchStudio

P.S. If your success page is your only proof of payment, start there.

https://launchstudio.eu/en/blog/stripe-connect-for-marketplaces-built-with-ai

#StripeConnect #Marketplace #Payments #Lovable #AIFounder #LaunchStudio #Manifera
