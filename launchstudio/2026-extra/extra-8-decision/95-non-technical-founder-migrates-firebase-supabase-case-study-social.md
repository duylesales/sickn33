FestivalPass NL: changing the database while selling tickets, in numbers.

€450/month
Ruben Schipper, a founder in Almere, ran FestivalPass NL on Firebase Firestore: a platform connecting Dutch independent event organisers with festival ticket buyers. Bills were climbing, and every report meant pulling thousands of documents into the browser to aggregate them there.

12 seconds
For simple analytics queries, because Firestore has no server-side JOIN or GROUP BY.

0 minutes of downtime allowed
Ticket drops for weekend festivals were scheduled throughout the migration period.

4 phases from LaunchStudio
1. A normalised PostgreSQL schema on Supabase, with foreign keys, indexes and RLS protecting organiser financial data.
2. A Node.js ETL pipeline, run against a staging replica first, which surfaced 340 malformed legacy records to clean.
3. 72 hours of dual-writing to Firebase and Supabase, with idempotency keys and correlation IDs.
4. A cutover in under 200 milliseconds behind a feature flag, after hash-comparison parity checks, with instant rollback ready.

2 hidden revenue leaks closed
A unique constraint on promo code redemption per order, and seat holds rebuilt with Postgres row locks and a cleanup job.

12,400 users, 38,000 tickets, 450 organisers
Migrated with zero downtime and zero dropped payments.

12.4 s → 85 ms
Dashboard query time.

€25/month
Flat Supabase cost afterwards, plus automated organiser payout reports that were impossible in Firestore.

8 business days, €2,600
Launch Ready Package.

"I was having nightmares about losing customer tickets or crashing our checkout in the middle of a festival ticket drop. LaunchStudio migrated our entire database with zero downtime while we were literally selling tickets. It felt like changing the engine of a plane while flying." - Ruben Schipper

What would a database migration cost you if it meant downtime?

https://launchstudio.eu/en/blog/non-technical-founder-migrates-firebase-supabase-case-study

#LaunchStudio #Manifera #DatabaseMigration #Supabase #Firebase #PostgreSQL #ZeroDowntime
