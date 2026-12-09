Two weeks from launch, the tracking plan was "add Google Analytics to the landing page". Ferra, step by step.

STEP 1: The product
Wouter Dijkstra built Ferra, a scheduling tool for small physiotherapy practices, mostly in Bolt with a Supabase backend.

STEP 2: The plan
Google Analytics on the landing page. Nothing inside the authenticated app. His co-founder assumed usage would be "obvious" once the first ten clinics signed up.

STEP 3: The pre-launch review
Nobody could say whether a clinic that signed up had booked a single appointment through Ferra, or logged in once and gone back to its paper diary. No activation event. No difference between a completed booking and an abandoned one. No record of where users dropped off in onboarding.

STEP 4: The fix
Under two days: six events defined and wired server-side, sent to PostHog, with account ID and plan tier attached to each.

STEP 5: Launch
The first cohort of eleven clinics launched with tracking live from their very first login.

STEP 6: Three weeks in
The data showed 6 of 11 clinics had never completed calendar sync, the real activation moment.

STEP 7: The pattern
All six had signed up through the same referral partner. A briefing gap, not a product problem.

Instrumentation reviewed and rebuilt alongside a Launch Ready engagement, delivered in 9 business days.

"If we'd waited to add tracking until we 'had enough users,' we would have fixed the wrong thing. The partner conversation happened because we could see exactly where those six clinics stopped." - Wouter Dijkstra

Could you tell today whether your newest customer has reached your activation moment?

https://launchstudio.eu/en/blog/what-to-instrument-before-you-launch-not-after

#SaaSAnalytics #ProductInstrumentation #IndieHacker #StartupMetrics #LaunchStudio #Manifera
