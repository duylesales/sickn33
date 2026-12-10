Live from a preview tab vs properly hosted. Standplaats, before and after.

Luuk Hendrickx built Standplaats with Bolt, pitch booking for weekly markets, used by two municipalities and three market organisers around Venray and Horst. Traders book a stall, organisers assign pitches, invoices follow. Six months after launch, it still ran from the Bolt preview environment.

BEFORE ➜ AFTER

A trader-facing address containing the platform's name and a random string ➜ A custom domain with certificates and redirects
The site "not there" whenever Luuk closed his laptop ➜ A static host in an EU region, deployed from a company-owned repository with a reproducible build
No edits on Thursdays and Fridays, because changes went live instantly before weekend markets ➜ Staging and one-step rollback
A mapping key in the frontend bundle, public since launch ➜ Mapping behind a server-side endpoint with per-organiser rate limits; key rotated, domain-restricted and capped
Trader insurance certificates and registration numbers written into the project directory, some lost in rebuilds ➜ Private object storage with signed links, and missing files identified by reconciling records against storage
Organisers re-requesting documents, blaming traders ➜ Precise re-requests for exactly what was missing
No database separation ➜ A managed EU-region database with per-organiser access rules, tested from two accounts
Nothing watching ➜ Error tracking, uptime monitoring, security headers, and a restore timed at 14 minutes

Eight months with no unplanned outages, a predictable mapping bill, and one municipality's renewal citing the proper domain and EU-hosted data as a condition now met. €3,700, completed in 8 business days.

"My live product was a browser tab on my laptop. When I closed it on a Friday evening, market traders in Venray could not book a pitch." - Luuk Hendrickx

Is your live product still running from a preview environment?

https://launchstudio.eu/en/blog/bolt-hosting-where-a-bolt-app-should-actually-live

#Bolt #Hosting #Deployment #GovTech #LaunchStudio #Manifera
