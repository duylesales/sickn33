CASE FILE: 30 days to SOC 2, with €140,000 on the line

SUBJECT: Dorian Kessler, founder of Ledgerly, a multi-tenant AI bookkeeping platform built with Bolt.

DEADLINE: A 40-office accounting network made passing a SOC 2 Type I audit within 30 days a condition of a signed annual contract worth roughly €140,000.

INITIAL REVIEW FOUND:
- Row Level Security inconsistently enforced across tenant tables.
- One shared admin credential with unrestricted database access.
- No change management process.
- Unencrypted backups.
- No documented sub-processor list.
- No incident response plan.

REMEDY (LaunchStudio Enterprise Hardening package, three-week sprint, €6,400, under the existing Bolt frontend):
- RLS rewritten and enforced, scoped to a firm_id claim on every tenant table.
- The shared admin credential replaced by individually scoped, MFA-enforced accounts.
- A GitHub-based change management workflow requiring pull request review.
- Automated backups encrypted with AES-256.
- A documented sub-processor inventory.
- Sentry for security-event monitoring.
- A formal incident response plan, co-authored with Dorian.

OUTCOME:
- Audit-ready in 19 business days.
- SOC 2 Type I passed with no exceptions on the security criterion, five days before the deadline.
- The accounting network's annual contract signed, at about €140,000 in recurring revenue.

Which of these six gaps would an auditor find in your platform today?

https://launchstudio.eu/en/blog/multi-tenant-soc2-case-study

#LaunchStudio #Manifera #AISaaS #SOC2 #MultiTenantSecurity
