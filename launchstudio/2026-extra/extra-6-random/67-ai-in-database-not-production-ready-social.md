An AI search feature that locked every booking. SchemaWacht, before and after.

Willem Kloppers, a founder in Montfoort, built SchemaWacht with Cursor: a maintenance scheduling tool. He added an AI-assisted vector search directly inside the production database, so users could find similar past maintenance jobs by description. In testing, with a handful of records and no concurrent traffic, it worked exactly as expected.

BEFORE ➜ AFTER

A vector column that was never properly indexed ➜ A proper index built for the vector column
Each search compared against every stored record's full embedding ➜ Search queries restructured
That full scan locked the tables the booking system needed ➜ Searches no longer hold locks on the shared booking tables
Bookings timing out whenever someone used search ➜ No measurable impact on booking availability
Support messages about timeouts clustering around search usage, a correlation that took digging to confirm ➜ A fix load-tested against realistic concurrent usage before being called resolved
Tests with one user and no traffic ➜ Verified under simulated concurrent load

The two features looked completely unrelated on the surface, which is why the pattern took time to spot. Willem brought SchemaWacht to LaunchStudio to resolve it. Vector indexing and query isolation fix: 5 business days, €1,300.

"The feature worked in every test I ran. I just never ran a test where someone was also trying to book something at the same time." - Willem Kloppers

What else is running against your database while users search?

https://launchstudio.eu/en/blog/ai-in-database-not-production-ready

#AINativeFounder #LaunchStudio #Manifera #VectorSearch #DatabasePerformance
