Picture booking a venue online, then waiting for a confirmation email that never comes.

No email. No receipt. No confidence your booking went through. So you phone the venue to double-check.

That's what customers of BoekingsMail did. Sem Verstraeten, a founder in Kampen, built it with Cursor: a booking confirmation system for small venues. The booking flow worked well, and every log in the sending provider's dashboard showed confirmation emails as "delivered". What the dashboard couldn't show was where they actually landed after leaving the provider's servers.

The sending domain had never had SPF or DKIM records configured. Within days of launch, most booking confirmations were landing straight in recipients' spam folders. Customers assumed the app was broken. Several called the venues directly, which defeated the whole point of automated confirmation. Sem spent weeks debugging the booking logic, thinking that was the problem.

LaunchStudio:
- configured proper SPF, DKIM and DMARC records for the sending domain,
- set up bounce and spam-complaint monitoring through the email provider,
- ran test sends against major inbox providers to confirm actual inbox placement, not just "delivered" status.

SPF, DKIM and DMARC configuration plus deliverability testing: 3 business days, €500. Confirmations now land in the primary inbox at major providers, and "did my booking go through" calls have dropped to nearly zero.

"I spent weeks debugging the booking logic thinking that was broken. The actual bug was in DNS settings I didn't even know existed." - Sem Verstraeten

"Delivered" according to whom? Have you checked where your emails actually land?

https://launchstudio.eu/en/blog/email-deliverability-spf-dkim-ai-saas

#AINativeFounder #LaunchStudio #Manifera #EmailDeliverability #SPFDKIM
