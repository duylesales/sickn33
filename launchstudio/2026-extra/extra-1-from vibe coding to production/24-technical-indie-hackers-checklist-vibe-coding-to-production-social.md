ServerWacht: the two tests a DevOps engineer didn't run himself (dramatized, real facts)

NIELS: I'm a former DevOps engineer. I built ServerWacht with Cursor: it monitors uptime and performance of small businesses' websites and sends plain-language alerts. I ran the secrets, error handling and CI checks myself in an evening. I trust those results.
ENGINEER: So why are you here?
NIELS: Authorisation and concurrency. Not because I can't run those tests. Because I'd be reviewing my own implementation, and that's a blind spot no amount of care fully removes.
ENGINEER: Then let's run exactly those two. Starting with your alert-configuration endpoint.
NIELS: What do you see?
ENGINEER: It trusts a client-supplied account ID instead of checking it against the authenticated session.
NIELS: Meaning?
ENGINEER: Any logged-in user, with a modified request, can view or modify another customer's monitoring configuration.
NIELS: My own review never tested for that.
ENGINEER: That's the blind spot you described.

Niels Verheij, based in Delft, scoped the engagement to just those two items: targeted authorisation and concurrency verification, 4 business days, €1,100.

"I could genuinely run most of this checklist myself and trust my own results. The two items I skipped weren't because I couldn't technically do them - it's that I knew reviewing my own authorization logic has a blind spot no amount of care fully removes. Getting someone else to run exactly those two tests found a real gap." - Niels Verheij

Which part of your own code should someone else test?

https://launchstudio.eu/en/blog/technical-indie-hackers-checklist-vibe-coding-to-production

#IndieHacker #LaunchStudio #Manifera #VibeCoding #TechFounder
