The interview question that saved HireGrip from an unneeded rebuild, step by step.

STEP 1: The situation
Merijn Aaldering, a former recruiter turned indie hacker in Hattem, built HireGrip with Cursor: an AI-assisted candidate screening tool for small agencies, with heavy AI-generated scaffolding around the parts he didn't have time to write by hand. He could read code well enough to get by, not well enough to trust his own judgment on security.

STEP 2: The job post
He posted a freelance job to finish hardening HireGrip before his first paying agency client went live.

STEP 3: The strongest candidate
On paper: the right stack experience and a competitive rate.

STEP 4: The question
What would you do about code you didn't write yourself? The answer: "probably just rebuild the backend cleaner". Four weeks, at an hourly rate roughly triple Merijn's budget, for work he hadn't identified as broken.

STEP 5: The push for specifics
Asked what exactly was wrong with the existing backend, the answers stayed general: architectural preferences dressed up as necessity, not named, specific risks.

STEP 6: The scoping call
Merijn brought HireGrip to LaunchStudio instead. Exactly two real gaps: an authorisation check missing at the API layer, and an unrate-limited login endpoint. Both fixable without touching the backend structure the candidate wanted to rebuild.

STEP 7: The launch
Launch Ready Package, authorisation and rate-limiting hardening: live in 8 business days, €1,450. Done within his original two-week plan, at a fraction of the rebuild quote, and his first agency client went live with an audit report he could actually point to.

"The question that saved me wasn't about his skills. It was asking what he'd do with code he didn't write himself - and hearing 'rebuild it' when nothing was actually broken." - Merijn Aaldering

What does your next developer plan to do with code they didn't write?

https://launchstudio.eu/en/blog/three-questions-ask-any-developer-before-hire

#TechnicalDueDiligence #IndieHacker #LaunchStudio #Manifera #HiringDevelopers #ProductionReady
