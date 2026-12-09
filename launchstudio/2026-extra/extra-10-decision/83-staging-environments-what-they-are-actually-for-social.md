CASE FILE: The test emails that reached four hundred patients

SUBJECT: Herinnering, an appointment-reminder service for dental practices, built in Bolt by Jelle Doornbos.

SETUP: Staging was created by duplicating production: a copy of the database and, unnoticed, the production email credentials.

INCIDENT: Testing a change to the reminder schedule, Jelle ran the reminder job in staging against the copied data.

DAMAGE:
- 412 SMS and email reminders sent to real patients.
- For appointments that had already happened.
- From what looked like their own dental practice.
- Practices spent the next morning explaining to confused patients.
- Two treated it as a data protection incident and asked for a formal explanation.

FURTHER EVIDENCE: The staging copy of production data:
- Was four months old.
- Held patient names, phone numbers and appointment histories.
- Sat on a hosting plan with no access restrictions.
- Had a publicly reachable URL that search engines had indexed.

REMEDY (environment separation and anonymised data pipeline, delivered in 3 business days):
- Staging rebuilt with an anonymisation step replacing all personal data on a scheduled refresh.
- Email and SMS routed to a trap service, with production credentials removed from the environment entirely.
- Indexing blocked, access restricted.
- A persistent environment banner.

STATEMENT: "The dangerous part was not the emails. It was that a copy of four hundred patients' data had been sitting on a cheap hosting plan with a public URL for four months and I had never once thought about it." - Jelle Doornbos

Does your staging environment hold real customer data, or real credentials?

https://launchstudio.eu/en/blog/staging-environments-what-they-are-actually-for

#SaaS #IndieHacker #DevOps #DataPrivacy #LaunchStudio #Manifera
