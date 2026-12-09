CASE FILE: The password reset that never slept

SUBJECT: OnboardIQ, an AI-assisted employee onboarding platform built by Bram Willemsen, a former HR coordinator in Eindhoven, with Cursor. Launched to a handful of small businesses managing new-hire paperwork.

INCIDENT: A month in, Bram's email-sending costs spiked overnight.

EVIDENCE:
- Logs showed tens of thousands of password reset emails triggered against a single account within hours.
- Not a targeted attack: an automated bot scanning for exactly this kind of unprotected endpoint.
- LaunchStudio's review confirmed the password reset endpoint had no rate limiting whatsoever.

REMEDY (LaunchStudio, endpoint hardening and rate limiting, 4 business days, €1,150):
- Rate limiting on the password reset endpoint.
- Rate limiting on every other sensitive, unauthenticated route.
- Basic abuse-pattern monitoring.
- OnboardIQ's onboarding logic untouched.

VERDICT: Gap closed.

STATEMENT: "I didn't even know 'rate limiting' was a thing I needed until it cost me money overnight." - Bram Willemsen

Which of your public endpoints could a bot hit ten thousand times tonight?

https://launchstudio.eu/en/blog/your-ai-database-isnt-as-persistent-as-it-looks-in-demo

#AINativeFounder #LaunchStudio #Manifera #AISecure #ProductionReady
