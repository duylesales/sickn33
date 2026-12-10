CASE FILE: Eleven months without an update

SUBJECT: Huismeester, maintenance-request handling in Emmen run by Erik Vosmeijer, used by four housing associations and a property manager, covering about 6,200 homes. Built with Lovable, taken to production by a freelancer who then became slow to reply. No arrangement in place, because it was working.

FINDINGS (within one fortnight):
- An image-processing dependency with a published security vulnerability, unpatched for eleven months, while tenants uploaded damage photos.
- An expired certificate on the contractors' subdomain; contractors had been clicking past the browser warning for nine days.
- The nightly summary email to each association had stopped in the spring. Its absence looked exactly like a quiet week.

CATCH-UP (completed in 7 business days, €3,400):
- 34 dependencies updated, including the vulnerable one, testing after each group.
- Certificate management automated across all subdomains, with expiry alerts.
- The summary job moved to a proper scheduler, with run logging and an alert when an expected run doesn't happen.
- Monitoring and error tracking, which surfaced another silent failure: larger photo uploads had failed for months, explaining associations' complaints about missing evidence.
- Backups verified, with a restore timed at 19 minutes, and a runbook written.

ONGOING: Managed hosting at €49 a month, with a monthly summary.

VERDICT: The first three summaries showed nine dependency updates, two incidents resolved before any association noticed, and a verified restore. One association cited the arrangement in a contract renewal, having asked what would happen if Erik were unavailable.

STATEMENT: "Nothing had broken, so I assumed nothing needed doing. Meanwhile a security update had been waiting eleven months and a nightly email had quietly stopped in April." - Erik Vosmeijer

What has quietly stopped in your product that would look like a quiet week?

https://launchstudio.eu/en/blog/lovable-developer-retainer-what-ongoing-support-covers

#Maintenance #ManagedHosting #Lovable #PropTech #LaunchStudio #Manifera
