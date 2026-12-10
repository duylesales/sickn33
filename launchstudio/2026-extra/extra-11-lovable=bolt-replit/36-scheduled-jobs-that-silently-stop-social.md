Huurmaat's silent scheduled jobs, in numbers.

~90 businesses
Use Steven Bogaerts's Huurmaat, built in Lovable, to manage short-term equipment rentals across Gelderland.

2 key jobs
A nightly job sending return reminders the day before equipment was due, and a weekly job reconciling payments with the provider.

1 deploy
On a Tuesday in March, it renamed the function both jobs pointed at. Both stopped.

5 weeks
Before anyone noticed. The app itself worked perfectly.

2 double charges
Missed, because the reconciliation job that would have caught them wasn't running. Late returns climbed, because nobody was reminded. A complaint about a late fee was the first hint.

7 jobs
Found in the inventory. Three nobody remembered existed. One had never run successfully.

7 heartbeat monitors
Alerting when a successful run is overdue. Plus idempotency, so a repeated run can't duplicate reminders or charges, locking against overlap, batching and resumability for the reconciliation job, which had outgrown its execution window, and a manual trigger for each job.

1 clock change
Had caused an earlier double-send. Scheduling now runs on a fixed reference time.

Within an hour
How fast two later failures, a credential rotation and a provider timeout, were detected. Not weeks.

A fortnight
Until late returns fell back to their previous level.

5 business days, €2,400

"My app was up the whole time. It just quietly stopped doing three of the things it was for, and nothing anywhere was capable of telling me." - Steven Bogaerts

Would you know if one of your scheduled jobs stopped running tonight?

https://launchstudio.eu/en/blog/scheduled-jobs-that-silently-stop

#BackgroundJobs #CronJobs #DevOps #Monitoring #LaunchStudio #Manifera
