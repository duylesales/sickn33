The newsletter spike (dramatized, real facts)

(A Dutch fintech newsletter features Ledgerly. 1,200 signups arrive in a single day.)

USER: I signed up an hour ago. Where's my confirmation email?
ANOTHER USER: The dashboard won't load. Giving up.
TIJS: It hasn't crashed. It's just... unusably slow.

Tijs Bakker built Ledgerly, a small-business invoicing tool, in Bolt over six weeks, and grew it to 340 paying users mostly through word of mouth, without touching the backend beyond the AI tool's defaults. For twenty minutes, the app crawled. Confirmation emails arrived up to an hour late. Several users abandoned the flow.

The following week, a LaunchStudio scoping call.

TIJS: I think I need to rebuild the backend.
ENGINEER: Let's look first. Your welcome and invoice-notification emails are sent synchronously, inside the request cycle.
TIJS: Is that bad?
ENGINEER: At your normal traffic, invisible. Under a burst, it's the bottleneck. And your invoices table has no index on user_id, which every dashboard load filters by.
TIJS: So... two things?
ENGINEER: One queue and one index.

A Redis-backed job queue for all outbound email and a single added index resolved both, in a four-day fixed-price engagement. Three months later, a similarly sized feature in a different newsletter produced no slowdown at all.

"I thought I needed to rebuild the backend. It turned out to be one queue and one index - I just had no way to know which two things out of everything actually mattered." - Tijs Bakker

Are your emails sent inside the request, or in a queue?

https://launchstudio.eu/en/blog/infrastructure-decisions-between-user-1-and-user-100

#SaaS #ScaleUp #ProductionReady #StartupGrowth #LaunchStudio #Manifera
