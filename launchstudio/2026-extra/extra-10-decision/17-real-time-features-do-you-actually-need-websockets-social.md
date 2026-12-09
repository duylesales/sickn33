A letter to the founder who just scoped a WebSocket rewrite

Dear founder,

Before you build "live", ask how many seconds live really needs to be.

Casper Vermeer runs Fleetnest, a SaaS tracking delivery van locations and statuses for small logistics companies, originally built with Bolt and now past its first fifty paying customers. His team had scoped a WebSocket rewrite of the "live van status" view, assuming live meant WebSockets by default. The rough estimate: several weeks of work, plus an ongoing Ably subscription.

A closer look at the requirement changed everything:
- dispatchers glancing at the dashboard didn't need sub-second updates,
- a van going from "in transit" to "arrived" mattered within several seconds, not milliseconds,
- nothing needed to flow from the dashboard back to the vans, which ruled out the bidirectional requirement that would justify WebSockets.

So the team implemented SSE instead: one persistent connection per dashboard session, updates pushed the moment a van's status changed server-side, running on the same server already handling the rest of the API. No new hosting infrastructure, no third-party real-time vendor.

It shipped in under a week instead of several, with no new monthly infrastructure cost. Dispatchers say the dashboard "feels instant", using a mechanism an order of magnitude simpler than planned. Launch & Grow engagement, real-time architecture review and SSE implementation: delivered in 6 business days.

"We'd already budgeted for Ably before anyone asked what 'live' actually needed to mean in seconds. Turns out the answer was 'a few,' and that changes everything about what you build." - Casper Vermeer

Ask the question first,
The LaunchStudio team

P.S. Does your "real-time" feature actually need data flowing both ways?

https://launchstudio.eu/en/blog/real-time-features-do-you-actually-need-websockets

#IndieHacker #SaaS #ProductionReady #ScaleUp #LaunchStudio #Manifera
