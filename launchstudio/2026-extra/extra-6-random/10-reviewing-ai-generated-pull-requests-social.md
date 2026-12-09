The same unsafe pattern in twelve files. BuurtHulp, before and after.

Puck Willemsen built BuurtHulp so neighbours in Haarlem could post and answer small help requests: moving furniture, watering plants while someone's away. She built the comment and request-detail features with Lovable and planned a public launch within the week. LaunchStudio's review found unescaped user input across twelve separate files, in comments, request descriptions and profile fields, each following the same unsafe rendering pattern Lovable had generated independently in different parts of the app.

BEFORE ➜ AFTER

Any user could submit a comment containing code that would run in another user's browser ➜ A single shared sanitisation utility
Twelve separate risky spots ➜ Every existing call site routed through that one utility
One-off patches would have left the pattern in place ➜ Future text-rendering components inherit the safe pattern by default
A serious risk for an app built on connecting strangers in the same neighbourhood ➜ The whole class of unescaped-input risk closed, not just the first instance noticed
Puck's UI as Lovable built it ➜ Still exactly as Lovable built it

Repo-wide input sanitisation review and fix: 4 business days, €1,050. BuurtHulp launched publicly on schedule.

"I had no idea the same mistake was sitting in twelve different places. I thought I was reviewing one feature. Turns out I was reviewing a pattern." - Puck Willemsen

Is the bug you fixed also sitting in eleven other places?

https://launchstudio.eu/en/blog/reviewing-ai-generated-pull-requests

#AINativeFounder #LaunchStudio #Manifera #PullRequestReview #ProductionReady
