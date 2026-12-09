Kenniswijzer, from Kennispark to customer one, phase by phase.

PHASE ONE: A two-week sprint
Sanne Bruggeman, a University of Twente graduate, built Kenniswijzer with Lovable: a peer-tutoring marketplace connecting students across Enschede's higher-education institutions. Clean UI, a working booking flow, Stripe checkout wired up. A genuinely impressive demo.

PHASE TWO: The pre-launch review
Before her public launch, LaunchStudio reviewed the codebase. The Supabase database had no row-level security policies at all. Any authenticated user could read every other user's booking history, phone number and payment metadata just by inspecting API calls in the browser console.

PHASE THREE: The rebuild underneath
LaunchStudio rebuilt the authorisation layer with RLS policies scoped to each user's own records, added server-side validation on every write and set up rate limiting on the public API routes. The app looked and felt identical to what Sanne had built. 6 business days, €1,100.

PHASE FOUR: Launch week
Kenniswijzer launched to 400 University of Twente students in its first week, with zero data exposure incidents.

PHASE FIVE: Next
Sanne now runs the same Supabase backend as she expands to Saxion University students across the city.

"I thought 'it works' meant it was ready. LaunchStudio showed me the difference between a demo and a product - and fixed it without touching a single line of my UI." - Sanne Bruggeman

What could a user see if they opened the browser console on your app?

https://launchstudio.eu/en/blog/ai-software-developers-enschede

#AINativeFounder #LaunchStudio #Manifera #Enschede #ProductionReady
