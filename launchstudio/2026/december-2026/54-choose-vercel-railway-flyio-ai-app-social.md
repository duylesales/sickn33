CASE FILE: One nightly job that didn't fit its platform

SUBJECT: Liv Dijkema, wildlife photography tour operator in Drachten.

PRODUCT: NatuurGids, built in Lovable. AI-personalised wildlife-spotting recommendations by location, season and time of day. Deployed on Vercel by default, because that's what Lovable's deployment flow suggested.

SYMPTOM: A nightly background job that processes and cross-references large wildlife-sighting datasets kept hitting Vercel's serverless execution time limits, and failed intermittently for weeks.

PRIOR ATTEMPTS: Several workarounds tried by Liv herself. None worked.

DIAGNOSIS (LaunchStudio):
- The frontend and typical request patterns fit Vercel well.
- The nightly background processing fundamentally didn't fit a serverless model with strict time limits.

REMEDY (hosting architecture remediation, €1,850, 7 business days):
- No full platform move.
- A hybrid setup: frontend and typical API routes stay on Vercel.
- Only the background processing job migrates to Railway, where it runs without those execution time constraints.

OUTCOME:
- The nightly job, after weeks of intermittent failure, ran reliably every night after the migration.
- Zero disruption to the user-facing frontend, which stayed on its original Vercel deployment throughout.

STATEMENT: "I assumed I had to move everything to a different platform. LaunchStudio explained I only needed to move the one piece that didn't fit - the nightly job - and leave everything else exactly where it was working fine." - Liv Dijkema, NatuurGids

Which part of your app is fighting its hosting platform?

https://launchstudio.eu/en/blog/choose-vercel-railway-flyio-ai-app

#Vercel #Railway #LaunchStudio #Manifera #AINativeFounder #DevOps
