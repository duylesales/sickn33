The receipt photo uploaded. The screen said the claim was submitted. The employee moved on with their day.

The claim never arrived.

This happened again and again at Declaratiedesk, Kim Janssen's expense claims tool built with Lovable and Supabase. Employees photograph receipts and submit claims, managers approve them. After a promising launch with 18 companies, sign-ups kept coming but usage at several customers dropped sharply. Only one customer complained: "it sometimes doesn't work."

There was no error monitoring, so Kim couldn't see what they saw.

LaunchStudio added Sentry to the frontend and edge functions, with source maps uploaded through a new GitHub deployment pipeline. Within 48 hours, the dashboard told the story:

📱 On iOS Safari, uploads failed for HEIC photos because the compression step didn't support them. The error was caught, logged to the console, and the interface still showed success.
🔢 Amounts with a comma as decimal separator, which Dutch users type naturally, broke claims.
⏳ An edge function timed out generating monthly reports for larger companies.

The fixes, in 7 business days (€2,200): HEIC conversion with a fallback, Dutch number parsing, report generation as a background job, error boundaries around the main areas and clear messages instead of swallowed errors. Privacy settings disabled PII collection, masked replays and scrubbed amounts and IBANs. Alerts now fire for new issues and any error in submission or approval.

Within two weeks, failed submissions dropped to nearly zero and usage recovered. Around 30% of iPhone submissions had silently failed since launch.

"My customers weren't complaining. They were just quietly giving up. Sentry showed me in two days what I'd missed for two months." - Kim Janssen

Kim now checks Sentry every Monday. Does your app tell you when it fails?

https://launchstudio.eu/en/blog/sentry-error-monitoring-for-lovable-and-supabase-apps

#Sentry #ErrorMonitoring #Lovable #Supabase #AIFounder #LaunchStudio #Manifera
