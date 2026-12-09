"Remove his access immediately." What happened next at Rotaflow, phase by phase.

PHASE 1: The build
Tomasz Nowak and his co-founder built Rotaflow, a shift-scheduling tool for small hospitality businesses, in Bolt over six weekends. Supabase Auth out of the box: the JWT stored in localStorage, a thirty-day expiry, no refresh rotation. Fine through the first eight pilot customers.

PHASE 2: The request
A pilot customer's manager left the company on bad terms. The owner asked Tomasz to remove his access immediately.

PHASE 3: The "fix"
Tomasz deleted the user from the Supabase dashboard, confident that was the end of it.

PHASE 4: The test
The former manager's browser session kept working, for the rest of its thirty-day token lifetime. Deleting the user record didn't invalidate a JWT that had already been signed and handed out. There was no revocation mechanism at all.

PHASE 5: The engagement
- The token moved into an httpOnly cookie.
- Access token lifetime cut to twenty minutes, backed by a revocable refresh token.
- A role column that, for now, only holds owner or staff, but exists, and is checked everywhere an authorisation decision is made.

PHASE 6: The result
Rotaflow can now kill any account's access within twenty minutes worst case, instead of thirty days. Adding a read-only accountant role next quarter is a one-line addition, not an audit of every route. Launch Ready engagement, auth hardening scope: live in 6 business days.

"I genuinely thought deleting the user was the fix. Finding out the old token just kept working was the moment I understood we'd never actually chosen an auth model - Bolt had chosen it for us." - Tomasz Nowak

If you deleted a user right now, how long would their session keep working?

https://launchstudio.eu/en/blog/the-authentication-decision-your-prototype-quietly-deferred

#IndieHacker #AICoding #ProductionReady #SaaS #LaunchStudio #Manifera
