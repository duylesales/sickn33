DNS myths that took a founder's company email offline on launch day.

Anouk van Dijk built Huurcontractcheck with Bolt and Supabase: a tool that helps tenants and small landlords check rental contracts against Dutch rules. On launch day she followed a tutorial to point her .nl domain at her hosting platform.

MYTH: Old-looking DNS records are safe to clean up.
FACT: The records Anouk deleted "to clean up" included the MX records for her Microsoft 365 mailbox and the SPF record. The website went live within an hour. Company email stopped, and nobody noticed until a journalist mentioned she hadn't replied to an interview request.

MYTH: If the site loads, the launch worked.
FACT: Password reset emails, sent through an unauthenticated provider, landed in spam. Supabase Auth still redirected users to the Bolt preview URL after email confirmation. A leftover CNAME pointed beta. to a hosting project deleted months earlier.

MYTH: Your domain is yours because you pay for it.
FACT: It was registered under the account of a freelancer who had helped with an earlier website.

MYTH: Fixing DNS is a long project.
FACT: LaunchStudio did it in 4 business days, for €1,450. MX and SPF restored from the email provider's documentation. DKIM added for Microsoft 365 and for a transactional provider on a mail. subdomain, one combined SPF record and a DMARC policy in monitoring mode. Auth site and redirect URLs updated, the dangling record removed, DNSSEC enabled, HTTPS redirects and HSTS configured, and the domain transferred to Anouk's company account with registrar lock and MFA.

The result: company email back the same day, app emails reaching inboxes, and full marks for HTTPS and email authentication on the Internet.nl test. Anouk now keeps a DNS document listing every record and its purpose.

"I thought I was tidying up old records. I was actually unplugging my own email." - Anouk van Dijk

Do you know what every record in your DNS does?

https://launchstudio.eu/en/blog/dns-setup-for-launch-domain-email-and-ssl

#DNS #EmailAuthentication #SSL #ProductLaunch #AIFounder #LaunchStudio #Manifera
