Myths about "login works, so we're secure".

Niels Achterberg, a former HR consultant in Nijmegen, built TeamPulse with Lovable: an employee engagement survey tool for small Dutch companies.

MYTH: Solid authentication means users only see their own data.
FACT: TeamPulse had solid authentication: company-specific credentials, JWT tokens, a personalised dashboard. Then a beta tester from one company changed the survey_id parameter in the URL and saw another company's survey results. Authentication worked. Authorisation didn't.

MYTH: If the frontend only shows your company's data, the data is safe.
FACT: The frontend did show only the user's own company. But the API returned every survey, every response and every aggregated result across all companies when asked directly. One call with a different survey ID returned complete, identifiable employee engagement data for a company the requester had no relationship with.

MYTH: Testing login thoroughly covers it.
FACT: Niels tested login thoroughly. He never tested whether User A could see User B's data by changing a URL parameter.

MYTH: Fixing it means reworking the app.
FACT: LaunchStudio implemented three layers: Supabase RLS policies on surveys, responses and results, filtered by company membership; API middleware verifying the requester's company before any data request; and a company-scoped API key system making cross-company access structurally impossible, not merely filtered. Launch Ready Package: live in 4 business days, €1,400, zero frontend code touched. TeamPulse then passed its first enterprise prospect's security review with zero authorisation findings.

"I tested login thoroughly. I never tested whether User A could see User B's data by changing a URL parameter. That one test would have found the gap - but I didn't know to run it." - Niels Achterberg

Have you tried changing an ID in your own app's URL?

https://launchstudio.eu/en/blog/authentication-vs-authorization-prototype-confusion

#LaunchStudio #Manifera #IDOR #RLS #VibeCoding #MVPSecurity #SupabaseSecurity
