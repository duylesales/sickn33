Startbewijs before and after launch-day load.

Thijs Damen built Startbewijs with Lovable, race entry for running and cycling events, used by eleven organisers around Doetinchem and Arnhem. Entries usually trickled in over weeks. Then a popular regional half marathon with a fixed cap opened entries at 20:00 on a Tuesday, with roughly 4,000 people waiting. The product lasted eleven minutes, then stayed down for fifty. The organiser closed entries and rescheduled for the following week.

BEFORE ➜ AFTER

A database connection per request, the limit hit at around 90 concurrent users ➜ Pooled connections, the ceiling measured at over 2,000
Remaining places counted by scanning an unindexed entries table on every refresh ➜ A maintained counter updated by a trigger, plus indexes on the two columns the entry flow filters by
The landing page 4,000 people loaded at once, rendered by the application ➜ Event landing pages served statically, images optimised
The email provider's rate limit hit in four minutes, so hundreds of successful entrants got nothing and re-entered ➜ Confirmation emails in a background queue respecting the limit, with a higher limit requested in advance
Duplicate entries possible ➜ A uniqueness constraint making them impossible
No brakes ➜ Spending caps and alerts, a feature flag to switch off the live counter under load, a status page
No idea of the limits ➜ A load test at 5,000 concurrent users on realistic data

Seven business days, €4,400, before the second attempt.

The rescheduled opening took 4,100 entries in nine minutes with no downtime and a 1.2-second peak response time. The 31 duplicate entries from the first attempt were identified and refunded. The organiser has since brought three more events.

"Four thousand people had my product open at the same moment, and it lasted eleven minutes. The thing that killed it was a page that could have been a file." - Thijs Damen

Which page on your launch day could be a static file?

https://launchstudio.eu/en/blog/lovable-hosting-surviving-a-launch-day-spike

#Scalability #Lovable #LoadTesting #Events #LaunchStudio #Manifera
