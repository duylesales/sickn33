Picture a user of Sporthal Online, the day after the monthly newsletter went out.

They want to book a court. They've forgotten their password, so they click reset. Nothing arrives. A new sign-up on the same day waits for a confirmation email that never comes. Someone else books a hall and gets no confirmation at all. They all do the same thing: open a support ticket.

That was the wave Jeroen Bos faced. He built Sporthal Online with Lovable and Supabase, a booking platform for sports halls and courts run by municipalities and sports foundations. Confirmation and password reset emails went through Supabase's default email service. The monthly newsletter went out from the same domain through a marketing tool. Neither had domain authentication.

So after a newsletter with a large recipient list, some emails hit rate limits on the default service. Others landed in spam: the domain lacked SPF, DKIM and DMARC, and had just been tied to a newsletter several recipients marked as spam. Bounced addresses from old imports kept getting mail.

LaunchStudio separated the two worlds in 6 business days, for €1,900. Transactional email moved to Postmark on a dedicated subdomain, with SPF, DKIM and a DMARC policy starting in monitoring mode, and Supabase Auth connected through custom SMTP with branded Dutch and English templates. Booking confirmations and reminders joined that stream through an edge function. The newsletter moved to Brevo on its own authenticated subdomain, with consent records and unsubscribe links. Bounce and complaint webhooks fed a suppression table, and users with invalid addresses were asked to fix them at their next login.

The ending for that user: password reset and confirmation emails reached inboxes reliably within days. Tickets about missing emails dropped by more than 90%. The next newsletter went out without touching transactional delivery.

"One newsletter took down my login process. Separating the two kinds of email was like moving the fire alarm out of the kitchen." - Jeroen Bos

Do your password resets share a domain with your newsletter?

https://launchstudio.eu/en/blog/transactional-email-providers-resend-vs-postmark-vs-brevo

#EmailDeliverability #Postmark #Brevo #Resend #AIFounder #LaunchStudio #Manifera
