"I set up backups once" vs proof they run. Ledgerly, before and after.

Joris Terpstra runs Ledgerly, a small-business invoicing tool built with Cursor and a self-managed Postgres database. Shortly after launch he configured what he believed were daily automated backups through his hosting provider. Eight months and around 200 paying customers later, a botched database migration corrupted part of his invoice records.

BEFORE ➜ AFTER

Daily backups "configured" ➜ A backup pipeline audited and fixed
A credentials change that silently broke the backup connection months earlier ➜ Failures that trigger an alert
No alert when the job failed ➜ A scheduled, alerting test-restore process
Discovering the problem only when trying to restore last night's backup ➜ Proof the backups actually work
Mid-incident, with corrupted invoices ➜ Most data recovered through transaction log replay and partial exports
"I set it up once" ➜ "It's actually running"

Not everything came back. A small number of recent invoice edits were permanently lost, a gap Joris now describes as the closest his business has come to ending, and entirely preventable. Incident recovery plus monitoring and backup pipeline rebuild: stabilised in 4 business days, full pipeline hardened in 9, €1,850.

"I had backups. I just didn't have proof they worked, and it turned out they hadn't worked in months. I will never again treat 'I set it up once' as the same thing as 'it's actually running.'" - Joris Terpstra

When did you last test-restore your backup?

https://launchstudio.eu/en/blog/when-monitoring-and-backups-stop-being-optional

#IndieHacker #SaaS #LaunchStudio #Manifera #ProductionReady #DataSecurity
