⏰ Saturday, 10:00. 4,000 festival shifts open at once. Here's how the countdown went.

THE APP
Vrijwilligersrooster, built by Tim Hoogland with Bolt and Supabase. Festival organisers publish volunteer shifts, volunteers claim them and earn free tickets. A large summer festival near Nijmegen would open all 4,000 shifts at exactly 10:00 on a Saturday, to around 9,000 registered volunteers.

BEFORE THE TEST
The most Tim had ever seen at once: about 40 users.

THE SPIKE TEST
LaunchStudio ran it on a staging copy with synthetic data and 9,000 test accounts. At around 600 concurrent users, the shift list took over 12 seconds and claims started failing.

THE DIAGNOSIS
• Every user loaded all 4,000 shifts with their claims
• The RLS policy on shifts called a function that queried the volunteer's teams for every row
• No index on shift date and team
• Claims checked in the browser, so two people could take the last spot
• Confirmation emails sent synchronously on every claim

THE FIXES
• Shift list paginated by day and team, only needed columns
• Composite indexes and a policy rewritten around an indexed membership lookup
• Claiming in a database function that locks the shift row and checks capacity in a transaction
• Emails in a background queue, connection pooling configured

THE RETEST
1,500 concurrent users. 95th percentile under 800 milliseconds. No errors.
(10 business days, €4,300.)

SATURDAY, 10:00-10:10
Around 5,200 volunteers open the app.

10:47
All 4,000 shifts claimed. No overbooking, no downtime.

AFTERWARDS
The festival renewed and recommended Vrijwilligersrooster to two other events.

"I had tested my app with friends. The festival tested it with nine thousand volunteers. Doing the load test first meant the festival never found out how close it came." - Tim Hoogland

Expecting a rush?

https://launchstudio.eu/en/blog/load-testing-an-ai-built-app-before-launch

#LoadTesting #Supabase #Performance #EventTech #AIFounder #LaunchStudio #Manifera
