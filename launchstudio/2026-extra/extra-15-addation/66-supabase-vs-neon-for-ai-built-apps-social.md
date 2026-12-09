Is your database platform the security problem, or is your code? Quick self-test. Tick what's true for your app:

☐ Server actions load records by ID without checking which customer they belong to.
☐ Your database connection string was committed to the repo at some point.
☐ Uploaded files sit in a public bucket.
☐ Serverless functions connect directly instead of through a pooled connection string.
☐ Nobody has written a test proving one customer can't read another's data.

How many did you tick? Kevin Mulder could tick all five, and he almost blamed the platform.

Kevin built Projectboekhouding with v0, Next.js and Neon: project cost tracking for architecture and engineering firms, with hours, expenses and budgets per project and client. Drizzle in server actions, a separate auth provider, files in an S3-compatible bucket. A friend suggested moving everything to Supabase "for better security".

The review said otherwise. Neon suited the app well: server-side data access, preview branches for each pull request, low costs in quiet periods. The problems were in the code. Eleven server actions loaded records without checking the firm, so one firm could read another's project budgets. And month-end brought connection errors.

LaunchStudio kept Neon and fixed the architecture in 9 business days, for €3,600:
✔ A scoped data access module requiring a firm context from the authenticated session
✔ Negative authorisation tests for every server action
✔ The connection string rotated, secrets moved to the hosting platform
✔ Pooled connection endpoint for functions
✔ A private bucket with signed URLs
✔ Neon branching tied to preview deployments, so migrations ran against realistic data first
✔ Database and storage confirmed in EU regions and documented for customers

Three weeks later, Projectboekhouding passed a security review by a large engineering firm. No platform migration needed.

"I nearly migrated my whole app because I thought the database was the security problem. The problem was how my code used it." - Kevin Mulder

Before you switch platforms, have you checked how your code uses the one you have?

https://launchstudio.eu/en/blog/supabase-vs-neon-for-ai-built-apps

#Supabase #Neon #Postgres #NextJS #AIFounder #LaunchStudio #Manifera
