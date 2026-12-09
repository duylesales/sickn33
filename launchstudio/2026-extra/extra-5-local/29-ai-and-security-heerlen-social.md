CASE FILE: Another employee's pension, one number away

SUBJECT: PensioPortal, built by Mark Souren, based in Heerlen with a background close to the region's pension administration sector. Built with Lovable in about two and a half weeks. A tool helping small employers consolidate and explain employee pension contribution statements. Its whole value depended on handling sensitive financial data accurately and safely.

INCIDENT: During a pilot with a mid-sized Limburg employer, an HR staff member changed a numeric ID in the browser address bar. Another employee's full pension contribution history, name and salary band appeared.

EVIDENCE:
- Lovable had built functional, good-looking pages for individual pension records.
- No server-side check confirmed the logged-in user was allowed to view the record requested.
- The security conversation had never happened before day one.

REMEDY (LaunchStudio, 5 business days, €1,250):
- Server-side authorisation checks on every record-level endpoint.
- Structured audit logging, so any future access attempt is traceable.
- A broader review confirming no other endpoint shared the same flaw.

VERDICT: PensioPortal relaunched with verified access controls and has since passed two employer security reviews without a single follow-up question.

STATEMENT: "I genuinely didn't know 'security' was a separate task from 'building the app.' I thought Lovable handled that. Now I know exactly what it doesn't." - Mark Souren

Does your server check permission for every record, or does it trust the URL?

https://launchstudio.eu/en/blog/29-ai-and-security-heerlen

#AINativeFounder #LaunchStudio #Manifera #AISecurityRisk #Heerlen
