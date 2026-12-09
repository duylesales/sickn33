CASE FILE: Ownership that was only on paper

SUBJECT: ConsultIQ, the first SaaS product of Iris Willems, a former management consultant in Amsterdam. Built by a freelance developer who assured her she owned the code.

TRIGGER: The freelancer took a new full-time job and became unavailable for three months. Iris tried to hire a different developer to add features.

EVIDENCE:
- The Git repository sat on the freelancer's GitHub account. Iris was a collaborator but couldn't transfer it without the owner's approval.
- The app was deployed on the freelancer's Heroku account. Iris had no credentials and couldn't redeploy elsewhere.
- The database lived in the freelancer's Supabase project. Her data was on someone else's infrastructure.
- No environment variables were documented, so the new developer couldn't run the app locally.

REMEDY (LaunchStudio, Launch Ready Package, infrastructure migration, ownership transfer and production hardening, live in 9 business days, €2,600):
- Step 1, technical extraction: repository cloned, database migrated to Iris's own Supabase account, app redeployed to her own Vercel account, every environment variable documented.
- Step 2, the hardening she originally wanted: security fixes, payment integration and deployment configuration.

VERDICT: Full practical ownership: repository, database and deployment under her own accounts, every credential documented, plus the production-ready infrastructure she'd been waiting three months for.

STATEMENT: "I 'owned the code' for eight months. I couldn't deploy it, couldn't access my own database, and couldn't give it to another developer. I owned a piece of paper. Now I own a product." - Iris Willems

Whose accounts are your repository, hosting and database actually on?

https://launchstudio.eu/en/blog/what-code-you-own-actually-means

#LaunchStudio #Manifera #CodeOwnership #VibeCoding #AINativeFounder #ProductionReady #StartupAdvice
