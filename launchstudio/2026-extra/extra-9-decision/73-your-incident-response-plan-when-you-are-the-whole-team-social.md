CASE FILE: The key that leaked in a public repo

SUBJECT: RouteWise, a route-optimisation tool for small delivery fleets, built largely solo with Cursor by Thijs Bakker.

EXPOSURE: Eleven days earlier, Thijs pushed a config file containing a live Google Maps API key to a public GitHub repository, without noticing.

DETECTION: Not a security tool. A billing alert flagging unusual usage volume, at 11pm on a weeknight.

RESPONSE PLAN AT THE TIME: "Check the Google Cloud console and figure it out."

TIMELINE:
- Nearly 90 minutes spent trying to identify the source of the usage.
- Only then the check that a runbook would have made step one: had the key itself ever been exposed publicly?
- Rotating the key: four minutes.

DAMAGE: Roughly €340 in unauthorised API usage, and a night's sleep.

REMEDY: Immediately afterwards, Thijs rebuilt his response process around a written five-phase runbook and a break-glass document stored in Bitwarden.

FOLLOW-UP: Three months later, a second, unrelated incident, an expired SSL certificate on a third-party webhook, was detected, communicated and resolved in under twenty minutes using the new process.

VERDICT: The fix took four minutes. Finding the problem took an hour and a half of the pressured, unstructured debugging a runbook exists to prevent.

STATEMENT: "The first incident cost me money and a night's sleep because I was inventing my process live. The second one barely registered - I just followed the steps I'd written down when I wasn't panicking." - Thijs Bakker

If something broke at 11pm tonight, what would your step one be?

https://launchstudio.eu/en/blog/your-incident-response-plan-when-you-are-the-whole-team

#IndieHacker #SaaS #LaunchStudio #Manifera #AICoding #ProductionReady
