VoorraadKoppel: one database, one migration script, in numbers.

1 database
Amber Schouten, a founder in Winterswijk, spent months iterating on VoorraadKoppel's inventory sync logic in Cursor against sample data. As real customers connected their inventory systems, the same database kept growing: real records in the same tables as her test data. Nothing in the setup separated the two.

1 migration script
To adjust how inventory quantities were tracked, she ran a script she had used successfully before during testing.

Every row
It worked exactly as designed, updating every row matching its criteria. But "every row" now included live customer inventory counts alongside the test data it was written for.

Several customers
Had their stock levels silently altered before Amber noticed the discrepancy during a routine check.

3 fixes from LaunchStudio
1. Rebuilt the data layer with a genuinely separate test environment.
2. Restored the affected records from available backups.
3. Added safeguards so future scripts can't run against production without an explicit, deliberate override.

1 sign-off step
Amber now has a documented process for any future migration, requiring sign-off before touching live data.

9 business days, €1,250
Environment separation, data restoration and safeguard implementation. VoorraadKoppel now runs test and production on fully separated infrastructure.

"I didn't even know the two were sharing anything. I just thought of it as 'the database.'" - Amber Schouten

Are your test data and your customers' data living in the same tables?

https://launchstudio.eu/en/blog/prototype-production-never-share-schema

#AINativeFounder #LaunchStudio #Manifera #DatabaseSchema #AIDevelopment
