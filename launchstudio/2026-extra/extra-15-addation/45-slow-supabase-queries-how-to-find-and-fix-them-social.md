⏱️ Storingsboek, in numbers

180,000 work orders at Wessel Hofman's largest customer, a maintenance company serving several housing associations. Storingsboek, built with Lovable and Supabase, logs repair requests, assigns technicians and tracks work orders.

9 seconds to load the main dashboard.

Hundreds of requests per page: one for each work order's technician and one for its property.

Every column loaded for every open work order, long descriptions and history included, then filtered in JavaScript.

1 RLS policy calling a function that queried team membership for every row, without an index on the membership table.

0 indexes on organisation_id, status or assigned_to.

1 search box using ilike '%term%' on descriptions.

What LaunchStudio changed (8 business days, €3,100):
→ Composite indexes for the most common filters and sorts
→ The policy rewritten with (select auth.uid()) and an indexed membership lookup, plus explicit organisation filters
→ A view returning exactly the needed columns, names joined in
→ Keyset pagination for long lists
→ Counts per status from a summary table updated by triggers
→ Search on a trigram index for titles and addresses
→ Everything tested on staging with production-scale synthetic data

The after:
400 milliseconds for the dashboard.
Under half a second for technicians' lists on mobile networks.
More than half less database CPU during working hours.
0 compute upgrades needed, for now.

"I was ready to blame Supabase. It turned out my app was asking the database to do the same work hundreds of times on every page." - Wessel Hofman

Slow Supabase queries? Here's how to find them:

https://launchstudio.eu/en/blog/slow-supabase-queries-how-to-find-and-fix-them

#Supabase #Postgres #Performance #PropTech #AIFounder #LaunchStudio #Manifera
