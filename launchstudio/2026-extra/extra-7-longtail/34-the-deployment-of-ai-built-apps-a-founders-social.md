CASE FILE: The preview link that leaked a key

SUBJECT: ClauseCheck, run by Elke Brandt, a founder in Berlin. For two months it lived on a Vercel preview URL while she onboarded a handful of pilot law firms. It looked live enough that nobody questioned it, Elke included.

TIP-OFF: A pilot user, a lawyer with just enough technical curiosity to open developer tools, spotted a recognisable API key in plain text inside the page source. The email subject line: "is this supposed to be here".

It wasn't.

EVIDENCE:
- An API key exposed in the page source.
- A preview URL instead of a proper custom domain with SSL.
- Development and production sharing a database.
- Debug logging quietly exposing internal error details to anyone who triggered a failed request.

REMEDY (LaunchStudio, the same week; 5 business days, €1,350):
- The exposed key moved server-side, where it belonged.
- A proper custom domain with SSL.
- Separate development and production databases.
- Debug logging switched off in production.
- The interface her pilot firms had started using left unchanged.

STATEMENT: "I genuinely thought a working link meant I was deployed. I didn't know 'deployed' had six other requirements hiding behind it until one of my own users found the gap for me." - Elke Brandt

Is your app "deployed", or just reachable?

https://launchstudio.eu/en/blog/the-deployment-of-ai-built-apps-a-founders

#AINativeFounder #LaunchStudio #Manifera #AppDeployment #SecretsManagement
