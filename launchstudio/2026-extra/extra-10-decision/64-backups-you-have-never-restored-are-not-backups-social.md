CASE FILE: The backups that were six weeks behind reality

SUBJECT: Loonstrook, a payroll-document portal for small Dutch employers, built in Lovable by Emre Kaplan. Managed database, automated daily backups enabled. He considered the question settled.

INCIDENT: A cascade rule added during a schema change began deleting document metadata whenever an employee record was updated. Quietly, a handful of records a day.

DISCOVERY: Five weeks later, when a customer reported older payslips had disappeared.

EVIDENCE:
- Backup retention on his plan was fourteen days, so every available backup already contained the deletions.
- Backups covered the database only. The payslip PDFs lived in object storage never included in any backup configuration.
- The files still existed. The records linking them to employees were gone from every copy.

RECOVERY: Possible only because storage filenames encoded an employer reference and a date. Four days of careful partial rebuilding. Roughly 7% of documents couldn't be confidently matched and had to be re-requested from customers.

REMEDY (backup coverage, soft deletion and tested restore procedure, delivered in 3 business days):
- Point-in-time recovery enabled, retention extended to 90 days.
- Object storage in a nightly backup with its own retention.
- An off-platform weekly copy.
- Soft deletion for all customer-visible records.
- A documented restore procedure, tested end to end in 35 minutes.

STATEMENT: "I had backups. I had never once asked what was in them, and the answer turned out to be about half of what I thought." - Emre Kaplan

Do your backups include your file storage, or only your database?

https://launchstudio.eu/en/blog/backups-you-have-never-restored-are-not-backups

#SaaS #DataBackup #IndieHacker #FounderLife #LaunchStudio #Manifera
