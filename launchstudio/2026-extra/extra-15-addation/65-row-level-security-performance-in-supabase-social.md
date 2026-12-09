Servicedesk Lite, by the numbers.

400,000
Tickets for one growing customer. Lars Willemsen built Servicedesk Lite with Lovable and Supabase: a helpdesk for small IT service providers, where engineers handle tickets for many client organisations. He had followed security advice carefully, with policies on every table.

Over six seconds
The ticket list's load time. Sometimes it timed out.

Four tables
Joined by the select policy on tickets: tickets, client organisations, teams and team memberships, with auth.uid() called inside the join without a subselect. No indexes on the join columns. A memberships policy that queried memberships again, causing heavy recursive evaluation. And unfiltered queries sorted on an unindexed column.

One dangerous shortcut
A freelancer suggested switching the list to the service role key. That would have removed tenant isolation entirely.

8 business days, €3,000
LaunchStudio first wrote access tests for every role and table. Then organisation_id and team_id went directly on tickets and were backfilled. Policies checked team membership through a small security definer function in a private schema with a fixed search path, auth.uid() was wrapped in subselects, and policies were limited to the authenticated role. Composite indexes for team, status and update time, matching frontend filters, keyset pagination and a simplified memberships policy followed. Access tests ran before and after every change.

About 200 milliseconds
The ticket list's load time now, for the largest customer, with identical access rules verified by tests.

Around 60%
The drop in database CPU during office hours.

Zero
Times the service role shortcut was needed.

"I thought I had to choose between secure and fast. It turned out my policies were secure and badly written, and they could be both." - Lars Willemsen

How long does your biggest customer's list take to load?

https://launchstudio.eu/en/blog/row-level-security-performance-in-supabase

#Supabase #RLS #Postgres #Performance #AIFounder #LaunchStudio #Manifera
