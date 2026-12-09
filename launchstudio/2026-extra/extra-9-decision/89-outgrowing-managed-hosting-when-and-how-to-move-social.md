A letter to the founder planning a weekend migration

Dear founder,

Before you move platforms, check that the platform is the problem.

Niels Kuiper runs Statushub, a status-page tool for small SaaS teams, on Vercel and Supabase. Past 400 accounts, he hit repeated "too many connections" errors, and his monthly bill had crept past €600. His plan: a solo weekend migration to a self-managed VPS on Hetzner, cutting costs and fixing the connection issue in one go.

A friend suggested a second opinion first. A conversation with a LaunchStudio engineer reframed the problem:
- the connection errors were a connection-pooling gap, not proof he'd outgrown the platform, solvable with PgBouncer in front of the existing Supabase database in under a day,
- the cost growth was driven largely by an inefficient, unindexed query running on every dashboard load, unrelated to the hosting platform at all.

Niels added connection pooling and fixed the query. His monthly bill dropped to roughly €180, and the connection errors disappeared entirely.

No migration. No downtime risk. No lost weekend spent on a move that wouldn't have solved the problem.

"I was about to spend a weekend migrating off a platform that wasn't actually the problem. The real fix took an afternoon once someone looked at what was actually happening." - Niels Kuiper

Look before you move,
The LaunchStudio team

P.S. Which query runs on every dashboard load in your app, and is it indexed?

https://launchstudio.eu/en/blog/outgrowing-managed-hosting-when-and-how-to-move

#IndieHacker #SaaS #DevOps #Hosting #LaunchStudio #Manifera
