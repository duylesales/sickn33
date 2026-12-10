CASE FILE: The dashboard total that included everyone

SUBJECT: Huurbeheer, property management software built with Lovable by Pieter Blom, used by nine letting agencies across Dordrecht, Zwijndrecht and Sliedrecht. Roughly 2,300 rental units.

DESIGN: Records belonged to the user who created them. Fine while each agency was one person. As agencies grew, several shared one login among three or four staff, the only way colleagues could see each other's properties.

THE LEAK: Not the property list, which was filtered correctly. The dashboard.
- "Total units under management", added in a later session, counted every row in the table.
- One agency saw a number far bigger than its portfolio and asked whether tenants' details were visible too. They weren't.
- But the arrears total and average rent beside it were also unfiltered, so every agency could see competitors' portfolio size and rent levels.

REMEDY (completed in 12 business days, €6,800):
- An organisation and membership model, with agent, manager and owner roles.
- A tenant column on all nineteen tables, backfilled with each agency, then made required.
- Policies rewritten per table and per operation against membership, not creator.
- Every dashboard figure and report rewritten with an explicit tenant filter, each tested.
- Eleven privileged server-side queries inventoried; three were missing a tenant filter.
- Tenancy documents in tenant-scoped storage with signed links.
- Invitations, role changes and ownership transfer, splitting shared logins into 31 individual accounts.
- Cross-tenant access tested from three agencies.

VERDICT: Shared logins gone, which also answered agencies' question about who had entered a payment. Two agencies evaluating an alternative stayed.

STATEMENT: "Nothing leaked through the part I had been careful about. It leaked through a number on a dashboard that counted the whole table." - Pieter Blom

Do your dashboard totals filter by customer, or count the whole table?

https://launchstudio.eu/en/blog/lovable-supabase-multi-tenancy-without-leaking-data

#Lovable #Supabase #MultiTenancy #PropTech #LaunchStudio #Manifera
