Myths about prompting your way out of a bug.

Sanne Duijvestein built Roosterly, a shift-scheduling tool for hospitality teams, in Lovable. It worked beautifully in her testing. Then two pilot restaurants reported the same thing: occasionally, a published schedule showed some staff the previous week's shifts.

MYTH: If the fix makes the bug stop, the fix worked.
FACT: She spent three weeks and forty-one prompts across two AI tools, each giving a confident explanation: caching, then timezones, then state management. Every fix seemed to work, because the bug appeared roughly once in fifty schedule views and she could never trigger it on purpose.

MYTH: Extra attempted fixes are harmless.
FACT: The codebase picked up three separate caching layers, two of which no longer did anything.

MYTH: An engineer would take just as long.
FACT: A senior engineer found the real cause in ninety minutes, and it was none of the three guesses. The shifts query had no constraint tying it to the requesting user's venue when one optional filter was absent, a path that ran only when a manager opened the schedule without selecting a date range first. Roughly one view in fifty.

MYTH: The fix is the expensive part.
FACT: The fix was four lines plus a test reproducing the exact condition. Removing three weeks of accumulated attempts took longer, about six hours of the engagement, which Sanne calls "the most expensive part of trying to save money". Diagnosis and cleanup: 3 business days, fixed price agreed in advance.

"I kept going because every single fix looked like it had worked. Nobody tells you that with this kind of bug, 'it stopped happening' and 'it's still there' look exactly the same." - Sanne Duijvestein

How many prompts have you spent on a bug you still can't reproduce?

https://launchstudio.eu/en/blog/cant-i-just-keep-prompting-until-its-fixed

#IndieHacker #ProductionReady #SaaS #FounderLife #LaunchStudio #Manifera
