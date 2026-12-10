CASE FILE: Reminders that went out three times, then not at all

SUBJECT: Bezetting, a room-booking and occupancy tool on Replit by Sanne Kuipers, used by two shared workspaces and a physiotherapy practice in Deventer. Members book rooms; a reminder goes out the evening before.

INCIDENT 1: Some members got the same reminder three times. It looked careless in front of paying customers.

INCIDENT 2: A month later, reminders stopped for eleven days. Nobody noticed until a member missed a booking and phoned to complain.

CAUSE (both): The reminder was a timer inside the web application.
- When the deployment ran multiple copies during busy periods, every copy fired it: three emails.
- When traffic was quiet and the app scaled down, the timer never ran: eleven silent days.

INCIDENT 3: Payment provider cancellation notices reached an endpoint that was asleep, so two cancelled memberships kept active access.

REMEDY (completed in 5 business days, €2,400):
- Reminders moved to a scheduled deployment running once nightly, every run recorded, with an alert if none is logged by a set hour.
- The booking app left scaling to zero, which suits its office-hours traffic.
- The payment webhook moved to a reliably reachable endpoint with signature verification and event deduplication, tested by replaying stored events.
- Public information pages split out as static files.
- The two stale memberships reconciled against the provider.

VERDICT: Nine months with no duplicate reminders and no missed nights. The workspace that had complained renewed.

STATEMENT: "The same reminder went out three times, then it stopped for eleven days, and both were the same mistake: I had put a scheduled job inside a website." - Sanne Kuipers

Is any scheduled job of yours running inside your web app?

https://launchstudio.eu/en/blog/replit-deployments-which-type-fits-your-app

#Replit #Deployment #Webhooks #SaaS #LaunchStudio #Manifera
