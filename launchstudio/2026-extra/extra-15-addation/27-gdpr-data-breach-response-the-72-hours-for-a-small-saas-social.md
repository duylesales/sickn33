✉️ To the founder reading a breach report on a Saturday morning,

You'll want to patch it quietly. Mark Wouters wanted to as well.

He built Loonstrookportaal with Bolt and Supabase, a portal where small accounting firms share payslips and annual statements with their clients' employees. One Saturday, an employee of a bakery chain emailed: changing a number in the download link showed him a colleague's payslip. Then a payslip from another company.

Mark called LaunchStudio instead. Here's what the next hours looked like:
• Within the hour: storage made private, every existing download link revoked, storage and API logs preserved
• The analysis: documents had been served through predictable URLs from a public bucket for seven months, and storage access logs had never been enabled. Nobody could prove which documents had been opened
• The scope: over 9,000 payslips from 41 accounting firms potentially exposed
• That afternoon: as their processor, Mark notified all 41 firms with a factual message, the affected documents per firm and a contact number. LaunchStudio supplied a technical summary for their notifications to the Autoriteit Persoonsgegevens

Then the real fix, in 8 business days (€4,200): private storage with signed links that expire after five minutes, Row Level Security rebuilt per firm and employee, access logging for storage and database, negative authorisation tests on every document route and a written incident procedure with notification templates.

All 41 firms met their 72-hour deadline. Two left. 39 stayed, several saying the speed and honesty of the notification was why.

"Patching the link quietly would have felt easier for a day. Telling my customers within hours is the only reason I still have a business." - Mark Wouters

With respect,
LaunchStudio

P.S. Turn on access logging today. Without it, you can't prove what didn't happen.

https://launchstudio.eu/en/blog/gdpr-data-breach-response-the-72-hours-for-a-small-saas

#DataBreach #GDPR #AVG #IncidentResponse #AIFounder #LaunchStudio #Manifera
