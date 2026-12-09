🎬 "Monday Morning, 120 Advisers" (dramatized, real facts)

SCENE 1. Rosa Jacobs at her laptop. Klantdossier, her Lovable and Supabase CRM for small insurance and mortgage advisers, is used daily by about 120 of them.

ROSA: Rename client_name to full_name. And split addresses into separate columns.
LOVABLE: Done. Applied to the database.
ROSA: Which database?
LOVABLE: Production.

SCENE 2. Forty minutes of error pages.

ADVISER: Every client page is broken.
(The rename breaks every query in the app version still open in browsers. The address split rewrites the large clients table while holding a lock. An index in the same change blocks writes.)

SCENE 3. Rosa digs in. The repository's migration history no longer matches production. Several RLS policies exist only in the dashboard.

CUT TO: LaunchStudio, 9 business days, €3,400.
• Service restored with a compatibility view and a frontend redeploy
• A clean migration baseline rebuilt from production, policies and functions included
• Production separated from the Lovable-connected staging project
• Migrations through GitHub, with review
• The address split redone with expand and contract: new columns, a batched backfill, writes to both, then switched reads
• Indexes created concurrently, a lock timeout on migrations, and a short guide in the repo

EPILOGUE. Over forty schema changes since, without downtime.

LATER SCENE.
AI MIGRATION: Drop and recreate this table.
REVIEW STEP: Not in production.

ROSA: "I used to think a database change was like editing a spreadsheet column. Now I know it's more like changing a tyre while the car is driving."

Changing your schema with an AI builder?

https://launchstudio.eu/en/blog/zero-downtime-database-migrations-in-supabase

#Supabase #Postgres #DatabaseMigrations #Lovable #AIFounder #LaunchStudio #Manifera
