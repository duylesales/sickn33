Myths about routine deploys, tested against Routewise's 47-minute outage.

Ines Almeida built Routewise, a logistics route-optimisation SaaS, with Bolt. A routine feature deploy took the platform offline for 47 minutes, during her largest customer's peak dispatch window.

MYTH: A small migration is a safe migration.
FACT: It added a required column with no default value, and that collided with an instant-cutover deploy.

MYTH: If something goes wrong, you just roll back.
FACT: There was no staging environment, no gradual rollout and no reliable rollback path.

MYTH: Zero downtime is only for big teams.
FACT: Ines brought in LaunchStudio's Relaunch & Scale package for a focused sprint under her existing frontend:
- a staging environment mirroring production data,
- gradual rollouts with automatic error-rate monitoring instead of instant cutover,
- migrations rebuilt around a two-phase pattern: add nullable first, then enforce,
- one-click rollback with automatic schema-compatibility checks.
€3,100, production-ready in 12 business days.

MYTH: The next risky deploy will go the same way.
FACT: The next comparable deploy, a new required field on a different table, shipped with zero customer-visible downtime. The gradual rollout also caught an unrelated minor bug affecting 2% of traffic within ninety seconds, before it reached the rest of Routewise's users.

Does your next migration go to everyone at once?

https://launchstudio.eu/en/blog/fragile-deploy-pipeline-rebuild-case-study

#LaunchStudio #Manifera #AISaaS #DeployPipeline #ZeroDowntime
