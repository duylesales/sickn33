Myths about apps that "just stop working overnight".

Roos van Dam built Oppaskompas with Bolt and Supabase: parents find and book babysitters, with in-app messaging, Mollie payments and AI-assisted profile checks. About 2,800 families and 600 babysitters in and around Breda. One Monday morning, nothing worked: a certificate warning, no emails, failing AI profile checks and SMS reminders.

MYTH: If you didn't change anything, nothing can break.
FACT: Roos hadn't changed anything in weeks. Four separate expiries converged on the same morning.

MYTH: Your card on file will keep everything running.
FACT: The personal credit card behind most services had expired at the end of the previous month. The SMS provider suspended the account after failed payments, and the AI provider's prepaid credit ran out when auto-recharge failed.

MYTH: SSL certificates renew themselves.
FACT: A Cloudflare setting changed two months earlier blocked the validation request. Renewal reminders went to a freelancer's email address, the one who had set up DNS.

MYTH: A password reset only affects your login.
FACT: The email service revoked an SMTP credential after a password reset, and the app's emails stopped.

The recovery: LaunchStudio restored service the same morning. Certificate validation fixed and renewed, billing moved to a company card on every service, the SMS account reactivated, AI credit topped up with alerts, and SMTP replaced with an API key in server secrets. In the following days: company email addresses with two-factor authentication and a second admin on every account, DNS ownership transferred from the freelancer, an expiry register with calendar reminders, and monitoring for uptime, certificate expiry, failed email and SMS sends, AI errors and low credit balances. 4 business days, €1,500.

The result: fully available again within four hours. In the following year, the register flagged eleven renewals and two quota warnings ahead of time, and Oppaskompas hasn't had an unplanned outage since.

"Nothing in my code broke. My app died of a dead credit card, an old email address and a certificate nobody was watching." - Roos van Dam

Which card, email address and certificate is your app quietly depending on?

https://launchstudio.eu/en/blog/why-did-my-app-stop-working-overnight

#Uptime #SSL #Monitoring #SaaSOps #AIFounder #LaunchStudio #Manifera
