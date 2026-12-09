Picture a family in Veenendaal opening their shared planner.

The recurring chore they set up last week has quietly reverted. Again. And another family, somewhere else in town, opens the same app and finds a calendar entry that isn't theirs.

Both reports reached Willem Hofstra. He had built GezinsPlanner, a family and household scheduling app for busy families in and around Veenendaal, with v0 for the frontend and a Supabase backend the tool configured automatically. For two months, roughly 40 families used it without a hitch. Then these two complaints arrived.

LaunchStudio's review found two separate issues. A missing row-level security policy meant calendar entries could be queried across accounts under certain request patterns. And a missing database constraint meant concurrent edits to recurring events could silently overwrite each other, with no conflict warning.

The fix took 6 business days and cost €950. Row-level security was rebuilt around household ID instead of user ID, because GezinsPlanner is a shared-family tool. Optimistic locking now protects concurrent edits. Automated daily backups were set up.

Back to that family: their chores stay put, and their calendar shows only their own entries. GezinsPlanner has run without a single data integrity report for five months since, across 150+ active families.

"I assumed Supabase being 'set up' meant it was done right. It took a customer complaint to find out the database was leaking data between families that had never interacted." - Willem Hofstra

Did your AI tool set up your database, or set it up right?

https://launchstudio.eu/en/blog/ai-database-veenendaal

#AINativeFounder #LaunchStudio #Manifera #AIDatabase #Veenendaal
