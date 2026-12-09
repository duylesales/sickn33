CASE FILE: The keys left in the frontend

SUBJECT: BoxBruxelles, built by Aurélie Dupont, a founder in Brussels, with Lovable. A curated local food subscription box matched to neighbourhood producers. Polished, and working exactly as demoed to the first pilot customers, who joined through a private beta link shared with friends and a local business network.

TIP-OFF: Before opening signups publicly, Aurélie asked a developer friend to glance over the project, just out of caution.

EVIDENCE:
- Third-party API keys, used for delivery routes and product data, embedded directly in the frontend JavaScript bundle. Visible to anyone who opened the browser's developer tools.
- No rate limiting on the signup endpoint: a script could have created thousands of fake accounts in minutes.

ACTION: Aurélie brought the project to LaunchStudio before opening the public waitlist.

REMEDY (5 business days, €1,100):
- Every API key moved into secure server-side environment variables.
- Rate limiting on all public-facing endpoints.
- Authorisation checks so customer delivery addresses and order history stay scoped per account.
- Not a single screen of Aurélie's design changed.

VERDICT: Caught before launch, not after.

STATEMENT: "I almost opened this to the public the way it was. A friend catching it before launch, not after, is the only reason this wasn't a much worse story." - Aurélie Dupont

Have you opened your own app's developer tools and looked for keys?

https://launchstudio.eu/en/blog/handling-security-with-ai-generated-code-before-your

#AINativeFounder #LaunchStudio #Manifera #AISecurity #APIKeyExposure
