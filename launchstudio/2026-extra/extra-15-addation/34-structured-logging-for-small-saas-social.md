🔍 CASE FILE: The class cards that never arrived

THE REPORT
A dance and yoga studio owner noticed several members had paid for ten-class cards, yet their accounts showed zero classes.

THE PLATFORM
Leskaart, by Joris Peters in Arnhem. Built with Bolt and Supabase. Studios sell class cards and subscriptions through Mollie.

THE LOGS
The Mollie webhook edge function used console.log to print the entire request and the full member object: names, emails, phone numbers. Full of personal data, yet no clear record of whether processing succeeded. No request IDs. Errors returned a 200 response even when the database update failed. Retention: the platform default.

THE RECONSTRUCTION
Two days of digging. A schema change had broken card crediting eleven days earlier. 63 payments across five studios affected.

THE REMEDY (LaunchStudio, 7 business days, €2,400)
• A structured logger recording receipt, verification, result and duration, internal IDs only
• A request ID for every request, returned in error messages
• An error status when processing fails, so Mollie retries, plus a structured error that triggers an alert
• A table recording each payment's processing state
• 30-day retention for application logs
• A daily job comparing Mollie payments with credited cards, alerting on mismatches
• All 63 payments credited, members notified

THE FOLLOW-UP
Two months later, a provider timeout caused a handful of webhook failures. The alert fired within minutes, Mollie retried successfully and reconciliation confirmed nothing was missing. Joris had the full story in under five minutes.

STATEMENT
"My old logs were full of my customers' phone numbers and told me nothing. Now they tell me exactly what happened, and nothing about anyone's personal life." - Joris Peters

What do your webhook logs say right now?

https://launchstudio.eu/en/blog/structured-logging-for-small-saas

#Logging #Observability #Mollie #SaaS #AIFounder #LaunchStudio #Manifera
