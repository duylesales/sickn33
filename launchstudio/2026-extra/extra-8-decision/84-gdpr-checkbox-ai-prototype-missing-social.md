Klaas-Jan Veenstra spent months perfecting the AI behind his parent-teacher portal. Three school boards cared about something else first.

Klaas-Jan, an educational consultant in Zwolle, built LeerkrachtLiaison with Lovable and Supabase: an AI-powered parent-teacher communication portal. Three primary school boards in Overijssel agreed to trial it, on one condition: it had to pass their municipal Data Protection Officer's vendor assessment.

The first review flagged four critical blockers:
1. The Supabase database was hosted in the default AWS us-east-1 region, in North Virginia.
2. The signup form had a pre-checked box agreeing to analytics tracking.
3. User session tokens never expired after inactivity.
4. There was no self-service data export or account deletion.

None of those had anything to do with how good the AI prompts for parent emails were. All of them stood between the product and a single school.

Klaas-Jan brought the codebase to LaunchStudio. Within 5 business days:
- the database was migrated to Frankfurt (eu-central-1),
- opt-in consent replaced the pre-checked box, with audit timestamps,
- an automated, GDPR-compliant deletion cascade was implemented,
- self-service JSON data export was configured.

Launch Ready Package, GDPR hardening, EU data migration and audit trail: completed in 5 business days, €1,500.

LeerkrachtLiaison received unanimous approval from the municipal school DPO, securing a 12-school paid rollout worth €18,400 in annual recurring revenue.

"I spent months perfecting the AI prompt for parent emails, but none of that mattered until we passed the school board's GDPR audit. LaunchStudio turned a terrifying legal roadblock into a simple 5-day fix." - Klaas-Jan Veenstra

Which region is your database actually hosted in?

https://launchstudio.eu/en/blog/gdpr-checkbox-ai-prototype-missing

#LaunchStudio #Manifera #GDPR #DataPrivacy #EUCompliance #VibeCoding #SaaSFounders
