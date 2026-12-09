Saying your app "works"? Tick what's true:

☐ You've only ever tested with your own account
☐ Your test account has had admin permissions from the start
☐ Nothing has ever looked broken to you
☐ You've never logged in as a standard user
☐ A failed submission wouldn't show any error message

How many did you tick? Jesse van Dam ticked all five.

Jesse, a founder in Vlaardingen, built MeldPunt with v0: a municipal reporting app. He told early stakeholders confidently that it worked, and he believed it, because it always had, for his own admin-level test account. Then a municipal employee tried it with a standard, non-admin account. The reporting form silently failed to submit for any account type except admin. No error, no feedback: the submission seemed to go through, then vanished.

What LaunchStudio found and fixed, in 5 business days for €890:
✔ A permissions check scoped correctly for admin accounts but never extended to standard roles
✔ Submission logic that failed silently instead of returning a clear error
✔ Role-based permission logic corrected
✔ Structured testing added for every account type MeldPunt actually needs to support

MeldPunt was re-tested under each role before going back to municipal staff, with no further submission failures reported.

"I said it worked and I believed it completely, because it always had - for me. I just never tested it as anyone else." - Jesse van Dam

Have you tested your app as every type of user, not just yourself?

https://launchstudio.eu/en/blog/three-types-of-ai-works-claims

#AINativeFounder #LaunchStudio #Manifera #RoleBasedTesting #ProductionReady
