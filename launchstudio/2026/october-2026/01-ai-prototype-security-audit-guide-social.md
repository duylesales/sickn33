From three weekends in Cursor to a passed penetration test. Elena's path, step by step.

STEP 1: The idea
Elena, a former HR manager at a mid-size recruitment agency in Rotterdam, saw room for a better employee feedback tool.

STEP 2: The build
Over three weekends in Cursor she built a working web app: anonymous feedback forms, manager dashboards, and sentiment analysis through the OpenAI API. It looked professional and worked perfectly in local testing.

STEP 3: The pilots
She began onboarding two pilot companies.

STEP 4: The discovery
A pilot user found they could see feedback submitted by employees at the other company. Elena's Supabase tables had no Row Level Security policies enabled, the default when AI generates a database schema. Her OpenAI API key was also hardcoded in the frontend JavaScript, visible to anyone who opened browser DevTools.

STEP 5: The audit
LaunchStudio ran a 10-point security audit against the prototype. Six items failed.

STEP 6: The fix, not a rebuild
- Supabase RLS policies, so each company sees only its own feedback.
- Every API key moved to server-side environment variables.
- Input validation added.
- Proper authentication flows configured.
€1,600 with the Launch Ready package, completed in 4 business days.

STEP 7: The result
Both pilot companies are live. Elena's app passed a third-party penetration test commissioned by one of the pilot clients.

"I had no idea my API key was visible in the browser. That alone could have killed the entire project." - Elena

Have you opened DevTools on your own app to see what's exposed?

https://launchstudio.eu/en/blog/ai-prototype-security-audit-guide

#LaunchStudio #Manifera #AISaaS #10PointAISecureProto #TechFounders
