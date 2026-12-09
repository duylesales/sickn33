CASE FILE: Seven gates, two failures, one expensive near-miss

SUBJECT: Kantoorplan, a desk-booking and office-capacity tool built with Cursor over four months by Ruben Aksoy, a founder in Rotterdam, about to be sold to three Rotterdam co-working operators on annual contracts.

CONTEXT: Ruben is a competent developer. The code was well organised and readable, and he passed five of seven gates on the first pass.

EVIDENCE (Gate 2, authorisation):
- Twenty-three API routes, written across roughly forty Cursor sessions, in three different authorisation idioms.
- Nineteen were correct.
- Three used a helper that checked the user's organisation but not their role, so any employee could delete a colleague's booking.
- One, a CSV export added late for a demo, took an orgId query parameter and checked nothing, so a user at one operator could export another operator's full booking history.

EVIDENCE (Gate 4, schema): The Prisma diff against production returned eleven statements.

REMEDY (LaunchStudio, Launch Ready, six working days, €2,900):
- Authorisation consolidated into a single assertCan(user, action, resource) layer called by all twenty-three routes.
- The export endpoint rewritten to derive the org from the session, not the query string.
- Schema reconciled with a squashed baseline migration.
- No front-end changes.

VERDICT: Ruben had a written findings document to show the operators' IT contacts.

STATEMENT: "Nineteen out of twenty-three routes were right. That's the part that scared me - I wasn't sloppy, I just wrote them across four months and Cursor had no idea what I'd decided in August. The wrong ones looked exactly like the right ones." - Ruben Aksoy

How many authorisation idioms are hiding in your codebase?

https://launchstudio.eu/en/blog/your-cursor-codebase-works-production-readiness-review

#IndieHacker #AICoding #LaunchStudio #Manifera #ProductionReady #SaaS
