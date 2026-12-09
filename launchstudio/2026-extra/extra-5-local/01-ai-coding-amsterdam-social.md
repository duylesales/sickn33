Ledgerly, from "looks finished" to safe to use, in five steps.

STEP ONE: Six weeks in Cursor
Sanne de Wit, a solo founder in Amsterdam, built Ledgerly almost entirely inside Cursor: a shared expense-tracking tool for freelancers who split project costs. Clean dashboards, working auth, a polished onboarding flow.

STEP TWO: A remark in passing
A beta tester mentioned, almost casually, that they could see a stranger's grocery receipts.

STEP THREE: The cause
Cursor hadn't generated row-level security on the database. The queries weren't scoped to the authenticated user, so any logged-in user could reach anyone's expense records by changing an ID in the URL.

STEP FOUR: The fix
LaunchStudio's engineers traced it to a single missing policy layer in the database and rebuilt the authorisation logic without touching Sanne's frontend. They also added rate limiting on the API and moved her Stripe secret key out of a client-exposed environment file. Security audit, RLS, key rotation and load testing: 6 business days, €1,850.

STEP FIVE: Relaunch
Nine days later, Ledgerly relaunched with proper data isolation and passed a follow-up penetration check with no critical findings.

"I knew enough to build fast. I didn't know enough to know what I'd missed - and that's a scary gap when it's other people's financial data." - Sanne de Wit

Has anyone tried changing an ID in your app's URL?

https://launchstudio.eu/en/blog/ai-coding-amsterdam

#AINativeFounder #LaunchStudio #Manifera #AICoding #Amsterdam
