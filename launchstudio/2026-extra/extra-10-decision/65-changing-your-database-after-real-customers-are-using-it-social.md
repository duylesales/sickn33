One index, nine minutes offline. Rittenboek, in numbers.

1 slow query
Lieke Groothuis runs Rittenboek, a trip-registration tool for Dutch delivery firms, built in Cursor. Trip queries had grown slow. The fix was clear: add an index on the trips table.

900 rows
In staging, where the index built instantly.

2.4 million trips
In production.

9+ minutes
How long the index build locked writes, during a "quiet" evening.

Evening shifts
Drivers finishing them couldn't register trips. The app returned timeouts.

2 phone calls
From customers.

4 duplicate entries
From one driver's tablet retrying until the lock released.

1 bigger risk waiting
A planned split of a combined address field into separate columns, written as one migration that would drop the original after transforming it, and tested against the same 900 staging rows.

3,100 addresses
The transformation handled incorrectly. Found by the backfill after the change was re-planned as expand-and-contract, before anything read the new columns.

0 locks
The index was rebuilt concurrently. Migrations moved into version control with a captured baseline, and every migration is now timed against a restored production copy.

3 business days
Migration workflow and staged schema change.

"Nine minutes offline from one line that had taken half a second on my laptop. The staging database was a thousandth the size and I had never thought about what that meant." - Lieke Groothuis

How big is your staging database compared with production?

https://launchstudio.eu/en/blog/changing-your-database-after-real-customers-are-using-it

#SaaS #DatabaseMigration #IndieHacker #FounderLife #LaunchStudio #Manifera
