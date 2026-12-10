A letter to the founder who deploys with a button

Dear founder,

Your hosting probably works. Can you describe how a change reaches production?

Tessa van Dijk runs Zorgmaatje, a care-coordination tool built in Lovable and used by nine small home-care organisations around Apeldoorn. She had no complaints about platform hosting, until a customer's procurement questionnaire asked for a documented deployment and change process. What she had was a button and a habit.

The move took three business days:
- build configuration written into the repository,
- deployment to a host with preview builds per change,
- a staging environment with its own database, so schema changes can be tested on realistic data,
- the domain and certificates moved,
- payment and authentication callbacks repointed, one of which still referenced the original preview URL and had been silently failing for a subset of users.

Two benefits she hadn't planned:
- preview deployments let her check every change on her own phone first, which caught two layout problems in the first month,
- rollback meant a bad Friday change was undone in under a minute, not fixed live.

The questionnaire was answered with a documented process, and the contract signed. Tessa says preview builds changed how she works more than anything else in the move. Repository and build configuration, hosting with staging and rollback, domain move and callback sweep: €1,750.

"I moved because a form asked me to. I stayed moved because I stopped being afraid of deploying on a Friday." - Tessa van Dijk

Write the process down,
The LaunchStudio team

P.S. Could you undo your last deploy in under a minute?

https://launchstudio.eu/en/blog/lovable-hosting-vs-vercel-and-netlify

#Hosting #Vercel #Lovable #DevOps #LaunchStudio #Manifera
