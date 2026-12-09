Reviewing a backend you didn't write line by line (dramatized, real facts)

WESSEL: An agent wrote most of Merkwacht over five weeks. I directed every session and reviewed the plans. I've read maybe 20% of what shipped.
ENGINEER: Then we start by listing every entry point.
ENGINEER: (later) Thirty-one. Do you recognise all of them?
WESSEL: ...Not four of them. What's /api/_debug/reindex?
ENGINEER: A route from an early session. It accepts a client ID and triggers a full re-scrape. Unauthenticated.
WESSEL: Each re-scrape costs real money in proxy fees.
ENGINEER: It's been live for a month. Next, the isolation pass. Your mentions export scopes results by a clientId query parameter, not by the session.
WESSEL: So any agency user could export another agency's competitive monitoring data.
ENGINEER: Yes. The rest is routine: an empty catch block around Stripe signature verification, a JWT secret with a literal fallback, two abandoned date libraries.
WESSEL: What changes?
ENGINEER: One assertClientAccess layer for all thirty-one endpoints. The debug route removed. Strict, idempotent webhook verification. And a cross-tenant isolation test in CI that automatically checks every endpoint that accepts an ID.

Wessel Duijn, a founder in Nijmegen, built Merkwacht with an agentic coding tool: a brand-monitoring service scraping mentions across forums and marketplaces, sold at €149 a month to six agencies in private beta. Launch Ready: five working days, €2,600. His front end and agent workflow stayed exactly as they were.

"The debug endpoint was the one that got me. I didn't forget about it - I never knew it existed. It was in a plan I approved at 1am in week one and it had been sitting there, live, costing me proxy credits, for a month." - Wessel Duijn

Do you recognise every endpoint your agent has shipped?

https://launchstudio.eu/en/blog/when-an-ai-agent-wrote-your-backend-how-to-review-it

#IndieHacker #AICoding #LaunchStudio #Manifera #ProductionReady #SaaS
