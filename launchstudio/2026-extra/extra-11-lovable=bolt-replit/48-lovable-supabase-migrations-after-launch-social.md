Changing your schema on a live app? Tick what you'd do:

☐ Rename the column in the database dashboard
☐ Deploy the matching code straight afterwards
☐ Do it on a weekday afternoon
☐ Skip staging, because it's a small change
☐ Assume a failed deploy can just be retried

How many did you tick? Joost Brand did all five.

Joost runs Ruimteplan, a room-booking tool built in Lovable and used by eleven community centres around Almere, with around 9,000 bookings. He needed to split one contact field into a name and a phone number.

What happened:
✔ On a Tuesday afternoon he renamed the column in Supabase and added two new ones
✔ The deployment failed on a build error
✔ For forty minutes, the live app queried a column that no longer existed, and every booking page errored
✔ Three centres phoned within ten minutes
✔ Restoring the old column name brought the app back, but bookings created in that window had been partially written

Six business days rebuilt the process: the existing schema captured as migration files, a staging environment with an anonymised copy of production, and the split redone with expand and contract. New columns added, code writing to both, a batched backfill of 9,000 rows verified by count and sample, reads switched, the old column kept two weeks before removal. Backups tested, with a restore timed at 22 minutes, plus a one-line deployment log. €2,450.

The split then completed with no downtime. The four schema changes since each took two deployments and went unnoticed by the centres.

"I renamed a column. It felt like editing a spreadsheet. It took the booking system down for three community centres in the middle of the afternoon." - Joost Brand

Is your next schema change one step, or two?

https://launchstudio.eu/en/blog/lovable-supabase-migrations-after-launch

#Supabase #DatabaseMigrations #PostgreSQL #DevOps #LaunchStudio #Manifera
