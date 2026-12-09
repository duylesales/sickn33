⚖️ CASE FILE: Roosterbaas v. the 99.99% SLA

THE PARTIES
Erik de Boer, founder of Roosterbaas, a staff scheduling tool for supermarkets and retail chains, built with Lovable and Supabase. Opposite him: a regional supermarket chain with 38 stores, replacing its old planning software.

THE CLAIM
The chain's draft contract demanded:
• 99.99% availability
• One-hour response times around the clock
• 5% of the annual fee as a penalty for every hour of downtime, with no cap

THE EVIDENCE
• A Supabase plan without an SLA
• Deployments straight from Lovable to production
• No external monitoring
• Backups never restored
• Support: Erik's personal phone
• During the pilot, one bad deployment took the app offline for 90 minutes on a Monday morning, exactly when store managers publish weekly schedules

THE PREPARATION (LaunchStudio, 11 business days, €4,100)
• Critical providers upgraded to plans with published SLAs
• Staging, GitHub deployments with automated tests, releases outside store opening peaks
• External monitoring of sign-in and schedule loading from two locations every minute
• Error tracking alerting Erik and a backup contact, plus a public status page
• Point-in-time recovery with a documented restore test, recovery within two hours
• Actual availability measured over previous months, and a counter-proposal drafted with Erik's lawyer

THE SETTLEMENT
• 99.9% monthly availability for core functions
• Critical response within one hour, 06:00 to 22:00
• Service credits capped at 30% of the monthly fee
• A termination right after three consecutive months below target

FIRST YEAR: 99.97% measured availability. No credits paid.

"Their first draft would have bankrupted me with one bad Monday. The final SLA was something I could keep, and they trusted it more because I could explain it." - Erik de Boer

Negotiating your first SLA?

https://launchstudio.eu/en/blog/saas-sla-what-to-promise-b2b-customers

#SLA #B2BSaaS #Uptime #Retail #AIFounder #LaunchStudio #Manifera
