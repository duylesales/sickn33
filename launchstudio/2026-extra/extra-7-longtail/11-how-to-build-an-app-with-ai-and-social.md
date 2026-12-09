Werkbon's road from "it works when I test it" to paying users.

PHASE ONE: Three weeks of evenings
Wouter Hendriks, a founder in Eindhoven, built Werkbon entirely in Bolt: a job-quoting tool where independent contractors draft quotes, send them to clients and track which ones are accepted. It looked finished.

PHASE TWO: The friendly test
He sent the link to two contractor friends. Both used it without a hitch.

PHASE THREE: What the test couldn't see
Underneath the demo:
- The database was a temporary development instance with no backup schedule. A redeploy would have wiped every quote.
- No server-side check that contractors could only view their own quotes. The ID in the URL was all that stood between one account's client list and another's.
- Quote-notification emails went through a sandbox mail configuration that would have silently stopped delivering past a few dozen messages a day.
Neither friend had any reason to look for someone else's data or redeploy mid-session, and the two test emails went through fine.

PHASE FOUR: The fix before going public
Wouter brought Werkbon to LaunchStudio before opening it up. In 6 business days, for €1,800, engineers migrated the database to a persistent, backed-up instance, added server-side ownership checks on every quote and client endpoint, and set up a basic deployment pipeline so future changes wouldn't risk the same reset. The frontend Wouter built was untouched.

PHASE FIVE: Two weeks later
The pilot list grew past his two friends to nine paying users. For Wouter, the difference was less about any single fix than about no longer feeling one unlucky click away from an embarrassing support email.

"I genuinely thought 'it works when I test it' meant it was done. I had no idea the database could just disappear on redeploy, or that any contractor could technically pull up anyone else's client list." - Wouter Hendriks

What would your friendly testers never think to try?

https://launchstudio.eu/en/blog/how-to-build-an-app-with-ai-and-still-launch-something-secure

#AINativeFounder #LaunchStudio #Manifera #BuildWithAI #AppSecurity
