🧾 BEFORE ➜ AFTER: the invoice portal with perfect policies nobody used

Ahmed Benali built Factuurportaal with v0, Next.js and Supabase: freelancers and small agencies send invoices, clients view and pay them online. He'd carefully written Row Level Security policies. Then, adding reporting with Cursor, the agent installed Prisma and moved most data access into server actions.

A client changed the invoice number in a URL and saw another freelancer's invoice.

BEFORE: Prisma connected with the postgres role from the default connection string, bypassing every RLS policy
AFTER: one clear pattern. Prisma on the server with authorisation enforced in code through scoped helpers, the browser client only for reads protected by RLS

BEFORE: 14 of 23 server actions and API routes loaded or updated records by ID without an ownership check
AFTER: all 23 rewritten with helpers that require the user's organisation scope, each with negative authorisation tests

BEFORE: schema changes made in both the Supabase dashboard and Prisma migrations
AFTER: one migration history, with RLS policies kept in SQL migrations as a second layer

BEFORE: serverless functions opening direct connections that failed at month-end invoice peaks
AFTER: Prisma through the Supabase pooler with suitable settings

BEFORE: Cursor choosing patterns on its own
AFTER: project instructions telling it which pattern to follow

LaunchStudio closed the exposure within a day. The full cleanup took nine business days, €3,500. Month-end connection errors disappeared, and the tests have since caught two AI-generated changes that would have brought unscoped queries back.

"I had written all the right policies. I just didn't know that the code doing most of the work wasn't using them." - Ahmed Benali

Prisma or Drizzle in an AI-written app?

https://launchstudio.eu/en/blog/prisma-or-drizzle-in-an-ai-written-nextjs-app

#Prisma #Drizzle #NextJS #Supabase #AIFounder #LaunchStudio #Manifera
