One compromised key, no map of where it lived. FactuurKoppel, before and after.

Sophie Lammers, a founder in Meppel, built FactuurKoppel with Lovable: accounting integration SaaS. Over months of features (payment processing, bank feeds, email notifications, accounting software connectors), more than a dozen API keys and config values piled up across different files. Then a third-party vendor flagged unusual activity on one account, and Sophie suspected its API key had been exposed. Rotating one key took an entire afternoon of searching file by file under time pressure, with no confidence she'd found every instance.

BEFORE ➜ AFTER

Keys scattered across .env files and hardcoded in integration functions ➜ Every credential consolidated into one properly scoped configuration per deployment environment
No central list of what existed or where ➜ A documented list of every key, its purpose and its issuing service
Hardcoded keys in code ➜ All of them removed
.env files at risk of being committed ➜ .env excluded from version control
Only the flagged key rotated ➜ Every key that ever touched the git history rotated as a precaution
A stressful afternoon per rotation ➜ A five-minute task

Full secrets audit, consolidation into centralised environment configuration and precautionary key rotation: 5 business days, €750.

"Rotating that one key took me an entire afternoon of grepping through files I hadn't opened in months. I had no idea how scattered everything had become until I was forced to go find it all." - Sophie Lammers

If one of your keys leaked today, how long would it take to find every place it's used?

https://launchstudio.eu/en/blog/env-variable-sprawl-config-debt-ai-tools

#AINativeFounder #LaunchStudio #Manifera #IndieHacker #AppSecurity
