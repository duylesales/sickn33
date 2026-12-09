"I'll deal with the technical stuff once I have more users." Eight months of waiting, stage by stage.

STAGE 1: The tool
Bram Willemsen, a former clinic operations manager in Utrecht, built a booking and patient-notes tool for small physiotherapy practices using Lovable.

STAGE 2: The plan
Fix the technical stuff once more than a handful of practices signed up. Reasonable, at first.

STAGE 3: Eight months later
Still only six practices. But the tool worked well enough that they used it for real, entering patient names, appointment histories and treatment notes for roughly 340 patients.

STAGE 4: The discovery
During an unrelated feature request, an engineer surfaced the real state of things: row-level security on the patient notes table had never been enabled. Any of the six practice accounts could read every other practice's patient records just by changing an ID in the request. Nobody had exploited it. But it had been open the whole time, while the number of real, identifiable people at risk grew from zero to 340.

STAGE 5: The fix
Proper row-level policies scoped to each practice, a migration to backfill an ownership field missing from the original schema, and a maintenance window on a Tuesday evening when usage was lowest. The migration and downtime planning was work that simply wouldn't have existed against an empty database.

STAGE 6: The result
Closed in 9 business days on the Launch Ready package, toward the upper end of its range because of the live-data migration. Bram now reviews access control before onboarding any new practice cohort, not after.

"I thought I was being sensible by not spending money before I had real users. I just hadn't noticed I already had real users - I'd redefined the word to mean 'enough users that it's convenient to admit it.'" - Bram Willemsen

How many real people's data are you holding while you wait for "more users"?

https://launchstudio.eu/en/blog/ill-wait-until-i-have-more-users-what-that-costs

#IndieHacker #ProductionReady #SaaS #FounderLife #LaunchStudio #Manifera
