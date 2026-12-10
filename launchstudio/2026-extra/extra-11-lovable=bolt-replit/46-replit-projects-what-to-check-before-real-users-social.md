Selma Bouhali's platform lost two weeks of student assignments. No error appeared anywhere.

Selma built Leerpunt on Replit, a platform where independent trainers around Nijmegen publish short courses and learners upload assignments. It ran for four months with about 200 learners.

Assignment files were written to the filesystem, right beside the application. In testing, and for the first three months, that worked flawlessly.

Then a redeploy rebuilt the environment. Roughly two weeks of uploaded assignments, the ones not yet marked, were gone. The files simply weren't there.

The review that followed found three more problems. The platform-managed database had no row-level rules, so any trainer could read any other trainer's learner list. A model API key for automatic feedback sat in client-side code. And two collaborators from the first month still had project access.

Seven business days of work fixed it. File storage moved to an external object store with per-owner paths and signed access. The database migrated to a managed EU-region Postgres, with daily backups and a tested restore. Access rules were written and verified across every table. The model call moved server-side, with rate limits and a spending cap. Keys were rotated, collaborator access removed, and deployment given a staging path, so redeploys are tested before they reach learners. €3,100.

The lost assignments couldn't be recovered. Selma told the eleven affected learners, with an apology and an extension. No data has been lost in the fourteen months since.

"The files were sitting next to my code. It never occurred to me that redeploying was the same as throwing them away, because for three months it wasn't." - Selma Bouhali

Where do your users' uploaded files actually live, and do they survive a redeploy?

https://launchstudio.eu/en/blog/replit-projects-what-to-check-before-real-users

#Replit #CloudMigration #EnterpriseSaaS #DevOps #LaunchStudio #Manifera
