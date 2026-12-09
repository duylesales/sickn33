Behandelbord, in numbers.

Thirty-one
Independent dietitians using Eva Kuipers's practice tool daily, built with Lovable and Supabase for client records, session notes and nutrition plans.

2,600
Roughly how many clients had notes in it.

One prompt
"Split the notes field into separate fields for complaints, advice and follow-up." The generated migration dropped the session_notes table and recreated it. The builder was connected to production, so it ran there immediately. The next morning, every historical session note was gone.

About fourteen hours
Of new notes written since the last daily backup. Eva was on the Pro plan, but point-in-time recovery wasn't enabled.

Day two
When LaunchStudio had the data restored. First, changes were stopped, the incident documented and GDPR obligations assessed: health data was involved, so the incident was recorded and the dietitians were informed. The latest backup was restored to a separate project, old notes were copied back and mapped into the new structure, with the original text in the "complaints" field marked for review, and notes written after the backup kept intact. The few notes from the hours between backup and migration were recovered from API logs.

99.6%
Of historical notes restored within two days. Every dietitian kept using the product.

8 business days, €3,400
The full job, including a staging project for Lovable, point-in-time recovery, migration review before every production release, restricted production access and soft deletes for client records.

Quarterly
How often a restore test now runs. In the following year, two risky migrations were caught in review before reaching production.

"One prompt erased two years of my customers' work. What saved me was a backup I had never tested and people who knew how to use it carefully." - Eva Kuipers

Is your AI builder connected to your production database right now?

https://launchstudio.eu/en/blog/why-did-my-data-disappear-after-an-ai-prompt

#DataRecovery #Backups #Lovable #HealthTech #AIFounder #LaunchStudio #Manifera
