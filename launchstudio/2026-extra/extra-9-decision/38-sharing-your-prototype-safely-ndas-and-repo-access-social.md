About to give developers access to your repo so they can quote? Tick what you've done:

☐ Run a secret scan over the full git history, not just the current files
☐ Rotated every key it found, even ones in long-deleted files
☐ Created a fresh set of test credentials
☐ Given candidates read-only access
☐ Asked each one where your code will be stored, who sees it, and what happens to their copies afterwards

How many did you tick? Nadia el Amrani had ticked none, until a friend suggested the first one.

Nadia, a former recruitment consultant in Rotterdam, built TalentLoop with Lovable: an app matching contract researchers to short university projects. She was about to invite three developers to quote. Her worry was someone stealing the idea.

The scan took eleven minutes and found four secrets: a Supabase service role key, a Resend API key and two versions of an OpenAI token, all committed in week two and all still live, though the files had been deleted months earlier. The service role key was the serious one: it bypasses every database permission rule, so anyone holding it could read or delete every candidate profile.

What she did next:
✔ Rotated all four
✔ Generated fresh test credentials
✔ Gave the three candidates read-only access
✔ Asked each of them the storage question: two answered in a paragraph within a day, one never answered

TalentLoop's backend was then hardened over nine working days for €2,650, including moving candidate visibility rules into database policies, with a data processing agreement signed alongside the contract because real applicant data was involved from day one.

"I was worried someone would steal the idea. Meanwhile my master database key had been sitting in a public-ish history for four months. The scan took eleven minutes." - Nadia el Amrani

What would a secret scan find in your git history?

https://launchstudio.eu/en/blog/sharing-your-prototype-safely-ndas-and-repo-access

#AIFounder #NoCode #LaunchStudio #Manifera #GDPR #CyberSecurity
