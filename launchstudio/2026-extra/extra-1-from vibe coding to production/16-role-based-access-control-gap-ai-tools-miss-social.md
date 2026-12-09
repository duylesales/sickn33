PandBeheer and the request that said "I'm an admin" (dramatized, real facts)

WOUTER: I tested both views. My admin account sees property-wide data. My staff account only sees requests assigned to that staff member, and never sees the admin navigation.
ENGINEER: The screens behave correctly. Now let's skip the screens.
WOUTER: Skip them?
ENGINEER: Take a staff account's request to the API and change it to claim admin-level access.
WOUTER: Why would that matter? The staff user never sees the admin panel.
ENGINEER: Because the backend reads the user's role from a field included in each request. It doesn't look it up from the authenticated session.
WOUTER: So the request just tells the server who it is.
ENGINEER: Exactly. With a trivially modified request, a staff account retrieves property-wide maintenance and tenant data meant only for property managers.
WOUTER: That's tenant information. It's genuinely sensitive.

Wouter Smeets, a former property manager in Purmerend, built PandBeheer with Bolt: maintenance requests and tenant communications for small property management companies, with an admin view for managers and a restricted view for maintenance staff.

The fix, in 9 business days for €2,000 under the Launch Ready Package: role verification re-architected to look up each user's actual role server-side, from the authenticated session, on every request. Done before PandBeheer launched to property management companies.

"My testing confirmed the two views looked right and felt right. It never occurred to me to test what happened if someone just told the system they were an admin directly, bypassing the screens entirely. That's exactly what the review checked for." - Wouter Smeets

Where does your server get a user's role: from the session, or from the request?

https://launchstudio.eu/en/blog/role-based-access-control-gap-ai-tools-miss

#RBAC #AISecure #LaunchStudio #Manifera #IndieHacker
