A letter to the founder who has daily backups and has never restored one

Dear founder,

Rehearse the restore before the morning you need it.

Bas Oosterhuis runs Sportief, a membership and scheduling platform used by six amateur sports clubs around Almere. On a Tuesday evening, a migration meant to normalise membership types was generated, reviewed and run against production. It transformed the wrong column, overwriting eleven days of renewals with default values.

On Wednesday morning, treasurers from two clubs reported members showing as unpaid. Bas had daily backups. He had never restored one.

Recovery took nine hours, not the one he expected:
- the latest backup restored cleanly into a scratch project,
- but the schema had changed since, so the data couldn't be pushed back directly,
- renewals the payment provider recorded after the backup had to be reconciled with the restored rows by hand,
- uploaded logos and member photos, stored separately, were unaffected, which he confirmed only after two hours of worry, having never checked what was in scope.

Afterwards:
- point-in-time recovery enabled,
- file storage backed up on its own schedule,
- a written restore procedure, rehearsed and timed at 40 minutes,
- a staging environment, so migrations never run first against production,
- alerts on backup failure.

Four months later, another migration error was resolved in 50 minutes using the written procedure, with no customer noticing. Recovery configuration, file backup, rehearsed restore and staging: €1,850, completed in 5 business days.

"I had backups. What I didn't have was any idea what restoring one involved, and I found out on the morning I could least afford to." - Bas Oosterhuis

Time your restore,
The LaunchStudio team

P.S. Do you know what your backups don't include?

https://launchstudio.eu/en/blog/the-restore-test-proving-recovery-before-you-need-it

#DevOps #Backups #DisasterRecovery #Database #LaunchStudio #Manifera
