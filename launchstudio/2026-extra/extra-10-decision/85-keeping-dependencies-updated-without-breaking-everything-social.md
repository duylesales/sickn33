Two years without a dependency update, in numbers.

2 years
Since Sam Verhagen launched Zaalplanner, a room-booking tool for community centres built in Lovable. Dependencies never updated. Lockfile never committed.

6 weeks
The notice: the runtime version would stop being supported, after which the app couldn't be redeployed.

1 runtime version forward
Required updating the web framework.

6 other libraries
Required by that framework update.

3 of them
Had breaking changes across two major versions each.

0 certainty
About which versions were running in production, because the lockfile wasn't committed. A rebuild produced a subtly different set.

1 abandoned library
A date utility with 40 usages in the code, abandoned 18 months earlier, with an unpatched advisory and no compatible maintained successor.

0 tests
So checking that anything still worked meant clicking through every flow by hand, repeatedly.

8 critical flows
Now covered by a test suite. The lockfile is committed, runtime and framework brought current one major upgrade at a time, the abandoned library replaced with the platform's own capabilities, and a monthly routine set up with grouped automated proposals.

9 business days
In total. Most of it on work a monthly hour would have avoided.

"Two years of not updating anything cost me nine days and a deadline I did not choose. The individual updates would have taken about an hour a month." - Sam Verhagen

When did you last update your dependencies, and is your lockfile committed?

https://launchstudio.eu/en/blog/keeping-dependencies-updated-without-breaking-everything

#SaaS #IndieHacker #DevOps #SoftwareMaintenance #LaunchStudio #Manifera
