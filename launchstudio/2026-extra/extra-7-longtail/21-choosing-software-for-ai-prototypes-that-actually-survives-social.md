WerfPlan, from clean demo to a database you can run a business on.

STEP ONE: The demo
Thibault Van Damme, a founder in Antwerp, built WerfPlan with v0: a scheduling tool showing which job site each worker on a small construction crew is assigned to each day. Crews could be added, schedules updated, everything synced in real time on screen.

STEP TWO: The first customers
He started onboarding his first three contracting firms, confident the hard part was done.

STEP THREE: The hidden setup
The data layer ran on a free development tier that periodically reset during idle periods. No automated backups were configured at all.

STEP FOUR: The overnight reset
Two weeks in, an overnight reset wiped a week of schedule changes for one of his pilot firms. Nothing malicious happened. The app was simply never built to persist data the way a production tool needs to.

STEP FIVE: Before it happened again
Thibault brought WerfPlan to LaunchStudio before a second customer could be hit. In 6 business days, for €1,450, engineers migrated the app to a proper managed Postgres instance with automated daily backups, added connection pooling for concurrent crew updates, and load-tested it. The scheduling calendar Thibault designed himself stayed completely untouched.

"I thought the app just worked. I didn't know 'working in the demo' and 'safe to actually run a business on' were two different questions until I'd already lost a week of someone else's data." - Thibault Van Damme

Do you know which tier your database is running on, and when it last backed up?

https://launchstudio.eu/en/blog/choosing-software-for-ai-prototypes-that-actually-survives

#AINativeFounder #LaunchStudio #Manifera #SoftwareForAI #ProductionReady
