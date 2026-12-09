CASE FILE: A real login, used as a launchpad for phishing

SUBJECT: ClubHub, an AI-assisted sports club management tool built by Amber Willems, a former club secretary in Amstelveen, with Bolt. Used by several local amateur clubs to manage memberships, schedules and payments.

INCIDENT: A member received what looked like a legitimate ClubHub login link from a teammate. After logging in successfully, she landed on an unfamiliar page asking her to "re-verify" her payment details.

EVIDENCE:
- The login itself was completely real. Nothing in ClubHub's login flow had been compromised.
- The post-login redirect accepted any destination URL passed as a parameter.
- No restriction to ClubHub's own domain.
- The genuine login added credibility to an otherwise suspicious request.

REMEDY (LaunchStudio, open redirect remediation and allow-list implementation, 4 business days, €1,300):
- Redirect destinations restricted to a verified allow-list of ClubHub's own internal pages.
- Support for Amber in notifying affected clubs about the specific phishing attempt.

VERDICT: Open redirect closed entirely.

STATEMENT: "The login itself was completely real and legitimate the whole time, which is exactly what made the attempt afterward so convincing. Nothing about our actual login flow had been compromised - it was just being used as a launchpad." - Amber Willems

Where can your login page send users after they sign in?

https://launchstudio.eu/en/blog/what-using-ai-in-app-development-doesnt-automatically-solve

#AINativeFounder #LaunchStudio #Manifera #AISecure #Phishing
