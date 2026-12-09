CASE FILE: The list that ended a six-week standoff

SUBJECT: Rondje, a Utrecht-based booking tool for neighbourhood sports clubs, built with Lovable by co-founders Femke Doornbos and Tim, with Tim handling the technical work in Cursor.

THE DEADLOCK: Femke had a €2,900 hardening quote. Tim had a plan involving three weekends. For six weeks they circled it, and the product launched in neither direction.

THE MOVE: Instead of committing to work, they asked for a free review.

EVIDENCE (a split neither predicted):
- Tim had handled more than Femke expected: sessions, password reset and a sensible database structure were all sound.
- Club-level authorisation existed in exactly two of eleven API routes.
- The mapping API key was visible in the browser.
- The Mollie integration accepted payment notifications without verifying they came from Mollie, so a crafted request could mark a club as paid.

REMEDY (LaunchStudio, Launch Ready Package, authorisation sweep, secrets and payment verification, live in 11 business days, €2,900):
- All eleven routes brought under one club-scoped policy.
- The key rotated and moved server-side.
- Notification verification and duplicate handling added.
- Meanwhile, Tim spent those two weeks shipping the waiting-list feature three clubs had asked for.

VERDICT: Rondje launched eighteen days later with nine paying clubs. The next month, Tim used the documented changes as a template when adding two new routes, checking club scope on both without being reminded.

STATEMENT: "I wasn't wrong that I could do it. I was wrong about how many places it needed doing. Seeing the list of eleven was worth more than the argument." - Femke Doornbos

How many of your API routes actually check who owns the data?

https://launchstudio.eu/en/blog/when-your-co-founder-says-we-can-build-it-ourselves

#IndieHacker #FounderLife #LaunchStudio #Manifera #AICoding #StartupGrowth
