Does your app have an AI security feature? Tick what's true:

☐ You point to that feature as proof the app is secure
☐ Nobody tracks security advisories for your dependencies
☐ Nobody is assigned to patch them
☐ You haven't reviewed who has admin access since early testing
☐ Nothing monitors for unusual account activity

How many did you tick? Levi Uithoorn ticked all five.

Levi, a founder in Uithoorn, built VeiligMeld with Bolt: an incident-reporting tool. It shipped with a genuinely useful AI-powered flagging feature that highlighted reports likely to need urgent follow-up. In investor conversations and to early users, Levi pointed to it as proof the app was secure. A reasonable-sounding shorthand, and wrong. The flagging feature and the system's security posture were two unrelated things wearing the same word.

Months after release, a routine dependency in VeiligMeld's stack turned out to have a known vulnerability. Nobody had been tracking advisories, because nobody had been assigned to. By the time Levi learned about it, the vulnerable version had been running in production for weeks, reachable by anyone who knew where to look.

LaunchStudio engineers:
✔ Patched the vulnerable dependency
✔ Set up an ongoing monitoring and patch-review cadence, so the next known vulnerability won't sit unnoticed for weeks
✔ Ran an access review, trimming a handful of stale admin accounts from early testing that nobody remembered granting

Dependency patch, access review and monitoring setup: 4 business days, €900. VeiligMeld now has a documented monthly review cycle.

"I thought having an AI security feature meant we were covered. It meant we had one good tool. The practice was the part nobody had built yet." - Levi Uithoorn

Is security in your app a feature, or a practice someone owns?

https://launchstudio.eu/en/blog/ai-and-security-feature-vs-practice

#AINativeFounder #LaunchStudio #Manifera #AppSecurity #SecurityPractice
