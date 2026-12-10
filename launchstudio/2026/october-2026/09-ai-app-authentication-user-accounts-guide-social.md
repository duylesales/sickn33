A login screen isn't security. Noor's journaling app, in numbers.

1 coach
Noor, a mental health coach in Rotterdam, built a journaling and habit-tracking app in Cursor for her private clients. A calm, beautiful UI for logging daily reflections.

1 week
Into onboarding, a client logged in and immediately saw another client's highly personal journal entries.

1 flag
`loggedIn = true`, set in the browser's local state. That was the whole login.

0 server-side checks
The Supabase database was fully open. The frontend requested all journal entries, then filtered them client-side using a user ID stored in plain text in localStorage.

4 changes from LaunchStudio's Ho Chi Minh City development centre
- Proper Supabase Authentication.
- httpOnly cookies for sessions, with short-lived, rotating tokens.
- RLS policies so the database only returns entries matching the verified auth.uid() of the user asking.
- A rebuilt password reset flow with single-use, time-limited tokens.

0 UI changes
The frontend looks exactly as Noor designed it. The engine underneath is now secure enough for sensitive health data.

€950
The Security Hardening module.

4 business days
To complete it.

"I thought a login screen meant the app was secure. LaunchStudio showed me the difference between a locked door and a picture of a locked door." - Noor

Does your database decide who sees what, or does the browser?

https://launchstudio.eu/en/blog/ai-app-authentication-user-accounts-guide

#LaunchStudio #Manifera #AISaaS #SecuringAuthenticati #TechFounders
