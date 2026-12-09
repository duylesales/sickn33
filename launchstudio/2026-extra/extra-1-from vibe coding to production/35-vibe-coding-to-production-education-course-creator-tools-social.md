The paywall that only existed in the interface. ChemieCursus, before and after.

Daniël Post, a former high school chemistry teacher in Zwolle, built ChemieCursus with Lovable: structured chemistry courses with video lessons and practice problems for secondary school students preparing for exams. A free-preview tier, and a paid tier unlocking the full course library. His own testing confirmed both tiers behaved correctly.

Because the users are minors, LaunchStudio's pre-launch review tested content access directly against the API: a free-tier account's credentials, requesting a paid course's content by its ID. The request succeeded.

BEFORE ➜ AFTER

The subscription check lived only in the frontend's choice of which links to show ➜ Server-side subscription verification on every content request
The content-serving API never verified the requester's subscription ➜ Every request checked independently
Any registered user could pull the entire paid library ➜ Paid content only for paying accounts
A direct threat to the core business model ➜ A closed gap before launch, plus a minor-data compliance review

Launch Ready Package, content access control and minor-data compliance review: live in 11 business days, €2,700.

"The interface never showed anyone a way to see paid content without paying. It turns out that had nothing to do with whether someone could just ask for it directly. If I'd launched without catching this, I would have essentially been giving away the entire thing I was trying to sell." - Daniël Post

If someone asked your API for paid content directly, would it say no?

https://launchstudio.eu/en/blog/vibe-coding-to-production-education-course-creator-tools

#EdTech #LaunchStudio #Manifera #AINativeFounder #VibeCoding
