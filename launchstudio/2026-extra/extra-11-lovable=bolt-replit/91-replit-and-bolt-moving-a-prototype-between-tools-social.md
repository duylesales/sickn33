The weekend migration that looked finished (dramatized, real facts)

MONDAY, 09:00
TIES: Moved everything over the weekend. It all works.
COLLEAGUE: Good. The payment integration can go server-side now.

DAY 19
SWIMMING SCHOOL: Why are parents suddenly phoning to ask about lesson times?
TIES: ...Let me check the reminder email.

Ties Kroeze built Zwemles with Bolt, swimming lesson scheduling for four swimming schools around Purmerend and Volendam, roughly 1,900 children in weekly groups. He moved to a full development environment for server-side payment code and a part-time colleague. Three things hadn't come along.

CONSULTANT: The nightly reminder job lived in the old platform's scheduler. Not in your code. It just stopped.
TIES: And nobody noticed, because a missing email looks like nothing.
CONSULTANT: The instructors' attendance photographs were written beside the app on the old platform. Not in the export.
TIES: And the third?
CONSULTANT: Your payment webhook still pointed at the old address. It answered for eleven days, then the old environment was shut down, and cancellations stopped being recorded.

Eight business days of work. The reminder job rebuilt as a scheduled task, every run logged, with an alert if none is recorded by a set hour. A retrospective inventory of platform settings, which found two more that had reverted to defaults: a file size limit, and a timezone setting showing lesson times an hour out for some parents. Photographs moved to object storage with per-school access, and the lost ones re-requested from instructors' phones. The webhook repointed with signature verification and deduplication, and the missed days reconciled, which found three families still charged for cancelled lessons. Secrets rotated, configuration documented. €3,600.

The three families were refunded within the week.

"Everything I could see worked on Monday morning. What had not moved was everything I could not see: a nightly email, a timezone, and a webhook still answering at an address I was about to delete." - Ties Kroeze

What does your platform do for you that isn't in your code?

https://launchstudio.eu/en/blog/replit-and-bolt-moving-a-prototype-between-tools

#Replit #Bolt #Migration #Webhooks #LaunchStudio #Manifera
