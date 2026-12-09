CASE FILE: A "Low Risk" report for an app leaking wage data

SUBJECT: ShiftLedger, a Cursor-assisted shift-scheduling tool for hospitality groups, built by Ruben Hoekstra, a solo developer in Groningen.

TRIGGER: A hotel chain's vendor questionnaire. Ruben bought a €1,600 "security assessment" to satisfy it.

FIRST REPORT:
- Nineteen findings, seventeen of them npm dependency CVEs.
- Overall rating: "Low Risk".
- Ruben tried to reproduce two findings and couldn't: neither had reproduction steps.
- Nothing at all about authorisation.

RUBEN'S OWN TEST: He knew his /api/shifts route filtered by venue in the React Query hook, not on the server. With a second account, it returned every venue's shifts, including hourly rates.

SECOND REVIEW (given the repository, eleven findings with file references):
- The shifts route.
- A storage bucket set to public.
- An unverified Mollie webhook that accepted a forged paid status.
- RLS disabled on four tables.

REMEDY (€2,700, delivered in eight working days):
- Authorisation moved server-side, with RLS enforced in the database.
- The webhook signature-verified.
- A real findings summary plus a retest page.

VERDICT: Ruben passed the hotel chain's review.

STATEMENT: "The first report gave me a Low Risk rating for an app where anyone with an account could read every hotel's wage data. The second one gave me eleven problems and a bad afternoon, which is what I'd actually paid for." - Ruben Hoekstra

Does your security report include reproduction steps and file references?

https://launchstudio.eu/en/blog/what-a-real-security-audit-report-looks-like

#IndieHacker #CyberSecurity #LaunchStudio #Manifera #AICoding #InfoSec
