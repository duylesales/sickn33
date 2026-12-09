🗂️ CASE FILE: Schoonscore, Zwolle

THE SUBJECT
An inspection app built in Base44 in one week by Sanne Kuipers, who runs quality control for a commercial cleaning company. Inspectors score offices room by room on a tablet, upload photos and generate reports. Her own company used it daily within a month.

THE TRIGGER
The first external customer: a facility services firm with hospital contracts. Its security officer asked for:
• EU data location
• A processing agreement
• A complete data export on request
• Single sign-on for staff

THE EVIDENCE
• Inspectors from one client account could read reports from another, because entity permissions had been left broad during building
• Mollie subscriptions with SEPA direct debit could not be set up the way the customer required

THE RESOLUTION (LaunchStudio, 16 business days, €6,400)
• Every entity, permission and automation documented
• A Postgres schema on Supabase in Frankfurt, with Row Level Security per client organisation
• The frontend rebuilt in React to match the existing screens exactly
• Photos and 14 months of inspection data migrated, with record-count checks
• A password set-up email for users at cut-over
• Mollie subscriptions with SEPA mandates and verified webhooks

THE VERDICT
No data loss. The hospital-contract customer signed after reviewing the new security documentation. Sanne now builds features with Lovable, connected to her own GitHub repository.

STATEMENT ON RECORD
"Base44 proved the idea. Owning the stack is what let me sell it to a customer with real security requirements." - Sanne Kuipers

Case closed. Is your Base44 app ready for its first security questionnaire?

https://launchstudio.eu/en/blog/base44-app-to-production-ownership-data-and-launch

#Base44 #Supabase #NoCode #B2BSaaS #AIFounder #LaunchStudio #Manifera
