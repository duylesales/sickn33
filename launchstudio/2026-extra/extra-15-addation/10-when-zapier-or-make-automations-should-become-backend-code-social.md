🔁 BEFORE ➜ AFTER: what happens when a student pays

Noor El Amrani, a financial coach in Almere, runs Geldcoach Academie, a Lovable course platform with video lessons, worksheets and monthly group calls. Payments through Mollie. Around 300 enrolments a month.

BEFORE: four Make scenarios in a chain. Payment webhook ➜ CRM ➜ course access in Supabase ➜ invoice by email ➜ group call calendar.
AFTER: one Supabase edge function handles access, invoicing and calendar invitations, with clear failure handling and retries.

BEFORE: a retried Mollie webhook could send two invoices.
AFTER: webhooks verified, recorded by payment ID and processed once. Invoices created with idempotency keys.

BEFORE: twice, the access scenario failed after an API change. Paying students couldn't log in for two days.
AFTER: failures alert Noor by email and SMS.

BEFORE: refunds done by hand in four tools.
AFTER: one button. Access reversed and a credit note created automatically.

BEFORE: names, emails and payment amounts passed through three platforms not listed in the privacy policy.
AFTER: every processor listed.

KEPT: the convenience scenarios stayed in Make, now triggered by clean backend events. LaunchStudio documented all eleven scenarios and moved only the four critical ones.

THE RESULT: since the switch, nobody double-invoiced, nobody locked out after paying. Make costs down about 70%. 10 business days, €3,300.

"Make let me start without a developer. It was never meant to be the place where my students' access depended on everything going right." - Noor El Amrani

Which of your automations touches money or access?

https://launchstudio.eu/en/blog/when-zapier-or-make-automations-should-become-backend-code

#Make #Zapier #Mollie #EdTech #AIFounder #LaunchStudio #Manifera
