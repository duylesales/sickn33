A letter to the founder storing data in a file inside the project

Dear founder,

A file in your project can behave like a database, right up until it doesn't.

Tessa Oomen built Wachtlijst on Replit, a waiting-list and intake tool for three physiotherapy practices around Tiel. Patients submitted a form, practices worked through the list. It ran for two months.

What was happening underneath:
- submissions were stored in a file inside the project,
- every redeploy, and Tessa redeployed whenever she adjusted the form, removed everything since the last one,
- the practices noticed the list "sometimes looked shorter", and assumed colleagues had processed entries,
- one practice cross-checked its phone log: roughly 40 intake requests lost across six weeks, from people who'd heard nothing.

Six business days of work:
- a Supabase project in an EU region, with a proper data model and access rules restricting each practice to its own records, tested by logging in as two practices,
- credentials in the platform's secrets mechanism, with the privileged key server-side only,
- pooled connections, after a load test showed failures at around forty concurrent submissions,
- referral documents in object storage, with per-practice access and signed links,
- the schema captured as migrations, and backups verified with a restore timed at 17 minutes.

The lost submissions couldn't be recovered. The practices contacted the people they could identify and apologised. In the eleven months since, no data has been lost, and the list survived a September week with more submissions than the old setup had lost in six. €3,200.

"I thought a file in my project was a database. It behaved exactly like one right up until the moment it deleted forty people who were waiting for care." - Tessa Oomen

Use a real database,
The LaunchStudio team

P.S. Does your data survive your next redeploy?

https://launchstudio.eu/en/blog/replit-and-supabase-wiring-a-database-that-survives

#Replit #Supabase #DataLoss #HealthTech #LaunchStudio #Manifera
