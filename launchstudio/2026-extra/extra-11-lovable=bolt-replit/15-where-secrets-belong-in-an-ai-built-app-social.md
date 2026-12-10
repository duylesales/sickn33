A key in the frontend bundle vs a key behind a server. Bezorgroute, before and after.

Stefan Rombouts built Bezorgroute in Cursor, a delivery route optimiser for small catering companies around Tilburg. It called a commercial mapping API, with the key in a prefixed environment variable published into the frontend bundle at build time.

BEFORE ➜ AFTER

Month two's invoice forty times larger than month one ➜ Mapping costs proportional to subscriber count, for fourteen months since
Requests from addresses across three continents ➜ Key revoked and reissued with domain restrictions and a hard monthly spending cap
Mapping calls straight from the browser ➜ All calls behind a server-side function that authenticates the caller, checks for an active subscription, and rate-limits per account
Two more credentials committed eight months earlier, an email provider key and a database connection string ➜ Both found in a git history audit and rotated
Nothing stopping it from happening again ➜ A build-time check that fails deployment if a credential pattern appears in the client bundle
No evidence to show the provider ➜ Part of the fraudulent usage credited, after Stefan showed the key was restricted and the architecture changed

The build check has since blocked one more attempt to expose a key during a rushed feature release. Credential audit, key rotation, server-side proxy and pipeline check: €1,650, completed in 4 business days.

"I was paying for someone else's product. The key was in my own website, visible to anyone who pressed the right button in their browser." - Stefan Rombouts

Which of your API keys could someone find with your browser's developer tools?

https://launchstudio.eu/en/blog/where-secrets-belong-in-an-ai-built-app

#Cybersecurity #APISecrets #Cursor #WebDevelopment #LaunchStudio #Manifera
