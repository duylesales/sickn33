Myths about putting your app on a custom domain.

Sanne Bakker launched Shiftly, a shift-matching tool for hospitality staff built in Lovable, on her own domain in one afternoon. On a Thursday, she posted the link to two Amsterdam hospitality groups.

MYTH: If the site loads and the padlock is green, the domain is done.
FACT: Signups came in. Logins didn't. Over the next fortnight, about a third of new users never completed registration.

MYTH: Low completion means a confusing onboarding flow.
FACT: That's what Sanne assumed. In fact, confirmation emails went through a transactional provider whose authentication records had never been added to the domain, so a large share landed in spam.

MYTH: Payment redirects follow you to the new domain automatically.
FACT: Her payment provider's callback URL still pointed at the original preview address. The few users who did subscribe were redirected to a URL that wasn't her brand, and two abandoned the flow.

MYTH: Fixing it means changing the product.
FACT: Three business days, no product changes: authentication records added and verified, the sending domain configured properly, every callback and email template link repointed, apex-to-www redirects standardised, and a test matrix run across Gmail, Outlook and two mobile clients before calling it done. Domain, email authentication, callback sweep and verification: €1,150.

Completed registrations rose from roughly two-thirds to over ninety percent of signups in the following three weeks.

"Nothing was broken. That was the worst part - the app worked perfectly and a third of my users just quietly disappeared into a spam folder." - Sanne Bakker

Do your callback URLs still point at your preview address?

https://launchstudio.eu/en/blog/lovable-custom-domain-dns-ssl-pitfalls

#Lovable #CustomDomain #DNS #EmailDeliverability #LaunchStudio #Manifera
