⚖️ CASE FILE: Who deleted the forty invoices?

THE INCIDENT
Days before a VAT deadline, an accounting firm found that around forty invoices from a client had vanished from its portal.

THE ACCUSATIONS
The client blamed the firm. The firm blamed the software.

THE SOFTWARE
Boekhoudportaal, built by Merel Huisman with Bolt and Supabase. Accounting firms collect client documents, review invoices and share annual reports.

THE PROBLEM WITH THE EVIDENCE
There wasn't any:
• Records were hard-deleted, recoverable only from a backup
• Admin role changes, exports and downloads left no trace
• Merel's own support access to client accounts was invisible to firms

A SECOND WITNESS
Another firm, preparing for a quality review, asked for evidence of who had accessed client files. Merel couldn't provide it.

THE REFORM (LaunchStudio, 10 business days, €3,600)
• Soft deletion for invoices and documents, restorable by firm admins
• An append-only audit log table protected by Row Level Security
• Database triggers recording creation, changes and deletion with actor context
• Application events for logins, failed logins, role changes, downloads, exports and integration changes
• Support access by Merel's team visible in each firm's log, with a reason field
• An audit view with filters, readable descriptions and CSV export
• Two-year retention, older entries archived, document content excluded

THE NEXT CASE
Three months later, a similar question. The firm's admin found the answer in under a minute: a client employee had deleted duplicate uploads by mistake. Restored immediately.

THE QUALITY REVIEW
Passed, using the audit export.

STATEMENT
"The deleted invoices weren't really the problem. The problem was that nobody could prove what had happened. Now anyone with the right role can." - Merel Huisman

Could your app prove what happened?

https://launchstudio.eu/en/blog/audit-logs-for-b2b-saas

#AuditLogs #Compliance #FinTech #B2BSaaS #AIFounder #LaunchStudio #Manifera
