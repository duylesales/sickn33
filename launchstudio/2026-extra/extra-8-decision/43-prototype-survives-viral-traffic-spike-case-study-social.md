"About 1,200 attendees." (dramatized, real facts)

CONFERENCE ORGANISER, ON A PLANNING CALL: For the main-stage keynote, we're expecting roughly 1,200 attendees voting live at the same time.
KASIMIR: (after the call) StreamSurge has never handled more than a few hundred concurrent users.

Two weeks before the event. Kasimir brings StreamSurge to LaunchStudio for an emergency load-readiness review.

ENGINEER: Your database connection pool is capped well below what 1,200 concurrent voters would generate.
KASIMIR: And the polling endpoint?
ENGINEER: No rate limiting, no caching. A keynote poll is a synchronised voting moment. It would hit the database with a spike far beyond its configured limit.
KASIMIR: How sure are you?
ENGINEER: We simulated it against your current configuration. The pool exhausted itself within roughly ninety seconds of concurrent voting, well before the keynote's expected two-minute polling window would close.
KASIMIR: And with two weeks?
ENGINEER: Connection pooling, a caching layer in front of the polling endpoint, and basic rate limiting.

Kasimir Odendaal, a growth-stage founder from Cape Town, built StreamSurge with Bolt and a Supabase backend: a live-event audience polling tool for conference organisers. It had run smoothly for months across dozens of small events. Then a mid-sized tech conference in Lisbon booked it for its keynote. Launch & Grow Package, load and scaling hardening: live in 9 business days, €2,800. StreamSurge handled the live vote from all 1,200 attendees without a single failed request.

"I'd built for the events I'd already run, not the one I was about to run. Two weeks earlier, I didn't even know what a connection pool limit was, let alone that mine was about to become the reason my biggest booking failed on stage." - Kasimir Odendaal

Has your app been tested at the scale of your next big booking?

https://launchstudio.eu/en/blog/prototype-survives-viral-traffic-spike-case-study

#SaaS #ScaleUp #LaunchStudio #Manifera #ViralGrowth #ProductionReady
