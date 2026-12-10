Three weeks of perfect testing, then sign-in failed for everyone. Baanplanner, step by step.

STEP 1: The app
Ilja Verweij built Baanplanner in Lovable, a court-booking tool for six tennis and padel clubs around Amersfoort. Members signed in with Google, which worked perfectly for three weeks of testing.

STEP 2: Launch morning
The clubs sent the link to roughly 1,400 members. Google sign-in failed for everyone, with a provider error page nobody could interpret.

STEP 3: The cause
The provider's redirect configuration still listed the preview URL. The app now lived on the club's own domain.

STEP 4: The second problem
Email confirmation was disabled. The accounts created in the first hour sat on unverified addresses, including four obvious typos that would never receive a booking confirmation.

STEP 5: The third problem
The fallback magic link stayed valid for a day and could be used repeatedly.

STEP 6: The repair
Redirect addresses corrected across every provider and environment, and the site URL aligned. Email confirmation enabled, with the post-signup flow reworked so members didn't land on a blank screen. Magic links limited to fifteen minutes and single use. Rate limiting on login and reset. Account merging defined for members whose Google address matched an existing account.

STEP 7: The relaunch
Four days later, 900 sign-ins went through on the first evening without incident. The four typo accounts were found and corrected before anyone booked a court they couldn't be told about. Authentication configuration and fixes: €2,150, completed in 4 business days.

"It worked for three weeks and failed for everyone at once, because the thing that broke was a setting in a dashboard I had never opened." - Ilja Verweij

Do your login provider's redirect URLs match your live domain?

https://launchstudio.eu/en/blog/lovable-supabase-auth-social-login-and-magic-links

#Supabase #Auth #Lovable #OAuth #LaunchStudio #Manifera
