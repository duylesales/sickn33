Myths about your database schema.

Elin Andersson built Ferndesk, a booking tool for small therapy practices, with Cursor and a Postgres database on Supabase. The appointments table had a client_id column, populated correctly by the AI-generated code in every normal flow.

MYTH: If the code uses the relationship correctly, the relationship is enforced.
FACT: There was no actual foreign key constraint linking client_id to the clients table. The database itself didn't know the relationship was supposed to exist.

MYTH: Without a constraint, you'd notice when something breaks.
FACT: Elin built a "merge duplicate client" feature for clients who'd signed up twice. The merge deleted the duplicate row and moved its data across. Nothing stopped it, and nothing warned her that fourteen appointment records still pointed at the deleted client_id. They silently disappeared from every practice's calendar view, which joined against clients and dropped any row the join couldn't match.

MYTH: Adding a constraint later is risky.
FACT: Adding the missing foreign key with ON DELETE RESTRICT immediately surfaced the fourteen orphaned rows already in production, so they could be reassigned by hand. It also made it structurally impossible for a future merge, import or admin action to repeat the problem.

MYTH: It's a one-off fix.
FACT: The fourteen appointments were recovered within a day, and the constraint has since blocked three further deletes-with-dependents, each logged instead of executed. Launch Ready engagement, schema and migration audit: delivered in 4 business days.

"The AI wrote code that used the relationship correctly every time I tested it. It just never told me the database itself didn't know the relationship was supposed to be enforced." - Elin Andersson

Do your tables have the foreign keys your code assumes they have?

https://launchstudio.eu/en/blog/database-schema-decisions-that-outlive-your-prototype

#IndieHacker #Postgres #ProductionReady #SaaS #LaunchStudio #Manifera
