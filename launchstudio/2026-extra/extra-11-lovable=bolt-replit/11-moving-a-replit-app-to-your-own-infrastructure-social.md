One procurement question moved a platform off Replit. Leerlijn, phase by phase.

PHASE 1: The platform
Sander Vos ran Leerlijn, selling exam preparation courses to secondary school students, built and hosted entirely on Replit. About 600 paying students, eight months without incident.

PHASE 2: The question
A school in Arnhem wanted licences for a whole year group, and asked: where is student data stored, and who has access to it? Sander couldn't answer either in a form the school's privacy officer would accept.

PHASE 3: The environment
Made explicit with a container definition and a build pipeline.

PHASE 4: The database
Exported and restored into a managed EU-region PostgreSQL instance, with daily backups and a tested restore.

PHASE 5: The secrets
Seventeen environment variables rebuilt in proper secret storage. Three turned out to be credentials shared in a workspace with a former contractor. They were rotated.

PHASE 6: The deploys
A repository-driven pipeline with staging and one-command rollback. The old environment stayed live and read-only for a week.

PHASE 7: The answer
Two weeks later, the school's privacy officer approved the platform. Leerlijn signed its first institutional contract, worth more than four times the migration cost. Migration, EU database move, secrets rotation and deployment pipeline: €3,600, completed in 11 business days.

"Nothing was broken. I just couldn't answer a question that any serious customer was eventually going to ask me." - Sander Vos

Could you tell a school, in writing, where your users' data lives and who can reach it?

https://launchstudio.eu/en/blog/moving-a-replit-app-to-your-own-infrastructure

#Replit #CloudMigration #DevOps #Infrastructure #LaunchStudio #Manifera
