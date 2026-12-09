Can a stranger's web page change your users' settings? Tick what's true for your app:

☐ Users manage sensitive settings, like payout bank details, through a simple form
☐ The form works with any request from a logged-in session
☐ You've never added CSRF tokens
☐ You've never tested a request without a valid token
☐ You'd only find out when a user complained

How many did you tick? Eva Willems found out the hard way.

Eva, a former events coordinator in Breda, built TicketFlow with Lovable: an AI-assisted event ticketing tool where organisers manage their own account and payout settings. A user reported that their payout bank details had changed without their knowledge. Support logs showed no login from an unfamiliar device, just a normal, authenticated session.

LaunchStudio's review found the settings form had no CSRF protection. Any external page could have silently triggered the same change while the user was simply logged in elsewhere.

What was fixed, in 6 business days for €1,800:
✔ CSRF tokens on every state-changing form in TicketFlow
✔ Verified rejection of any request missing a valid token
✔ No change to the settings page's design or workflow

"The idea that just being logged in somewhere else on the internet could let a totally unrelated page change my bank details is honestly terrifying, and I had no idea it was even possible until this happened." - Eva Willems

Which of your forms change something important, and are they protected?

https://launchstudio.eu/en/blog/building-an-ai-saas-product-part-lovable-doesnt-finish

#AINativeFounder #LaunchStudio #Manifera #AISecure #SaaS
