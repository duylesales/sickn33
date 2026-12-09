CASE FILE: Three months of invoices, restored in 4 minutes

SUBJECT: FactuurVlug, an automated invoicing tool used by 450 Dutch freelance photographers, built by Diederik Vos, an indie developer in Breda.

INCIDENT:
- While pushing a new multi-currency feature through a raw SQL script in Supabase, a syntax mistake dropped a foreign key relationship.
- It cascaded a DELETE across 3 months of invoice item records.

PROTECTION IN PLACE: Diederik was on LaunchStudio's Launch & Grow maintenance plan, so his database had continuous WAL archiving and automated offsite backups.

RESPONSE (LaunchStudio emergency support):
- Within 4 minutes, a point-in-time restore to 14:27:12, 38 seconds before the migration script ran, in an isolated instance.
- The dropped invoice records extracted from that instance.
- Records cleanly restored to production.

VERDICT: Zero data loss and zero downtime for end users. Cost: included in the €49/month Launch & Grow plan (continuous backup monitoring and point-in-time recovery).

COUNTERFACTUAL: With only the free tier's daily backup, Diederik would have lost 11 hours of live client invoices.

STATEMENT: "If I had only relied on the free tier's daily backup, I would have lost 11 hours of live client invoices and ruined my business's reputation. LaunchStudio's point-in-time recovery saved my company in under five minutes." - Diederik Vos

If a migration script deleted data in your database right now, how far back could you restore?

https://launchstudio.eu/en/blog/supabase-backup-strategy-your-project-missing

#LaunchStudio #Manifera #Supabase #DisasterRecovery #DataBackup #PostgreSQL #SaaSInfrastructure
