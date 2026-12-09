How do you deploy? Tick what's true:

☐ You push to the hosting platform, then run migrations by hand
☐ There's a short window after each deploy where requests fail
☐ You've explained it away as "the platform being slow"
☐ You've never tried a rollback
☐ A half-applied migration has no way back

How many did you tick? Ilja Pietersen ticked all five.

Ilja runs Contractbeheer, a contract-renewal tracker for facility management firms, built in Lovable. What it cost:
✔ Every deploy with a schema change left 60 to 120 seconds where new code ran against an unchanged database, and every request failed
✔ Eleven times in four months, each blamed on the platform
✔ Then a migration failed halfway, leaving the new code running against a database it didn't match
✔ The product returned errors for 40 minutes while the cause was found
✔ Reverting the code wouldn't have undone the partial migration, and nobody had ever attempted a rollback

The fix: a pipeline running tests and build checks before deployment, migrations applied automatically as an ordered step with additive changes separated from destructive ones, an automated post-deploy verification check, and a one-command rollback tested on purpose and timed at 90 seconds.

Deploys went from roughly weekly to several times a week, and the deploy-window failures stopped entirely. Deployment pipeline and rollback capability: 3 business days.

"I had been deploying in a way that broke the product for ninety seconds every single time, and I had explained it away eleven times because it always fixed itself." - Ilja Pietersen

How long does your rollback take, and have you ever actually timed it?

https://launchstudio.eu/en/blog/deploying-changes-without-holding-your-breath

#SaaS #IndieHacker #DevOps #CICD #LaunchStudio #Manifera
