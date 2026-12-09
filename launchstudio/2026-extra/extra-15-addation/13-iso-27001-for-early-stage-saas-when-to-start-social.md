🗂️ CASE FILE: Contractkompas and the ISO 27001 deadline

THE CLIENT
Wouter Jansen and his co-founder, Den Bosch. A contract management tool built in Lovable and Supabase that tracks renewal dates, obligations and approvals. 35 customers after one year.

THE DEADLINE
Two larger prospects, a housing corporation and a regional hospital group, both required ISO 27001 within twelve months of signing.

THE FIRST WITNESS
An ISO consultant. The gap analysis said: fix the technical foundations before documenting anything. Otherwise you'd be writing policies for controls that don't exist.

THE EVIDENCE
• Admin access shared through one account
• No MFA
• Logs not retained
• Backups never restored
• Deployments straight from Lovable to production
• Nobody could say which services processed customer data

THE INTERVENTION (LaunchStudio, 12 business days, €3,600)
• A named account with MFA for every staff member
• Admin authorisation in database roles with Row Level Security
• Audit logs for logins, permission changes and contract exports, with a defined retention period
• Point-in-time recovery and a recorded restore test
• A staging environment and GitHub deployments with code review
• Secrets in managed storage and rotated
• A system description and sub-processor register for the ISMS documentation

THE OUTCOME
The evidence period started the following month. Stage 2 audit passed nine months later. Certified within the window both prospects required, with no major nonconformities in the technological controls.

STATEMENT
"Our consultant was right: you can't certify security you don't have. Fixing the foundations first made the whole ISO project shorter." - Wouter Jansen

Thinking about ISO 27001? Start with what an auditor will actually test.

https://launchstudio.eu/en/blog/iso-27001-for-early-stage-saas-when-to-start

#ISO27001 #InfoSec #B2BSaaS #Compliance #AIFounder #LaunchStudio #Manifera
