Week two of a weekend-built app (dramatized, real facts)

NOA: I built TrouwPlan with Bolt in one weekend. It's an AI-assisted wedding planning tool. Small local launch coming up.
FRIEND: Nice. Is the code on GitHub?
NOA: Yes, I published it a month ago. Public, I think. I didn't think much about it.
FRIEND: Mind if I take a quick look? Habit.
NOA: Go ahead.
FRIEND: There's a cloud storage service account key in one of your early commits.
NOA: Visible to anyone?
FRIEND: The whole month.

LaunchStudio's review confirmed it: the key had broad storage access and had never been rotated since the initial commit. The fix:
- the exposed key rotated immediately,
- all remaining secrets moved to proper environment configuration,
- the repository set to private.

No changes to TrouwPlan's actual features. Noa Bergsma, a former wedding coordinator in Middelburg, got the secrets audit, key rotation and repository hardening in 4 business days, for €1,200.

"A month of that key just sitting there in a public repo, and I found out purely because a friend happened to look. That's not a system I want to rely on going forward." - Noa Bergsma

When did you last check your repository's history for secrets?

https://launchstudio.eu/en/blog/you-can-build-an-app-with-ai-in-a-weekend-heres-week-two

#AINativeFounder #LaunchStudio #Manifera #AISecure #VibeCoding
