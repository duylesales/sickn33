Django Ouder-Amstel checked that the booking flow worked after migrating. He didn't check what came along for the ride.

Django, a founder in Ouder-Amstel, built VaartRooster with Cursor: a boat-rental booking tool. When he decided to move providers, he downloaded the full codebase and focused entirely on making sure the booking flow still worked on the new host. He didn't check for committed secrets. He reasonably assumed anything sensitive lived in environment variables, the way he'd set it up on the original provider.

It didn't, all of it.

An old test API key, left over from an early integration test months earlier, sat directly inside a configuration file. It moved with the code to the new provider, unnoticed, and stayed active there, still valid and callable, for three weeks after the migration. Django only spotted it during an unrelated cleanup, and rotated it.

Afterwards, LaunchStudio ran a full secrets and dependency audit on the codebase. Engineers:
- found and rotated two more stale credentials Django hadn't spotted,
- moved all remaining secrets into properly managed environment variables, so a future migration can't repeat the pattern.

Secrets audit, credential rotation and environment cleanup: 2 business days, €500. VaartRooster now runs a documented pre-migration checklist before any provider change, and no credential has shipped in source code since.

"I checked that the booking flow worked. I never thought to check what quietly came along for the ride in the config files." - Django Ouder-Amstel

What's sitting in your config files that will move with your next migration?

https://launchstudio.eu/en/blog/ai-code-download-what-to-check

#AINativeFounder #LaunchStudio #Manifera #CodeSecurity #AIMigration
