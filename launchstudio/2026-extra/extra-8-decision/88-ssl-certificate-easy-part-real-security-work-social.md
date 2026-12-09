CASE FILE: A green padlock is not a security review

SUBJECT: OfferteGenie, an AI tool generating construction project quotes for commercial building contractors, built by Lennart de Boer, a developer in Delft. Deployed on Vercel with automatic SSL.

ASSUMPTION: SSL meant security was complete.

TRIGGER: His first enterprise prospect, a commercial developer with 200 staff, requested an independent security scan before signing an enterprise licence.

EVIDENCE (automated report: 6 High and 4 Medium vulnerabilities), including:
- A missing Content Security Policy, allowing unsafe inline script execution.
- A permissive CORS wildcard, allowing cross-origin API invocation.
- Zero rate limiting on the /api/generate endpoint, allowing unlimited OpenAI quota consumption.
- Supabase storage buckets holding PDF blueprints set to public read.

REMEDY (LaunchStudio, Launch Ready Package, completed in 4 business days, €1,600):
- Strict security headers.
- CORS locked down to the production domains.
- Redis-backed distributed rate limiting on all API routes.
- Supabase storage restructured with time-limited signed URLs.

VERDICT: The re-run enterprise vulnerability scan came back with a clean A+ rating, and OfferteGenie closed a €14,400 annual enterprise contract.

STATEMENT: "I thought Vercel's SSL certificate meant I was secure. When the corporate security scan came back red across the board, I realized how much invisible security work goes beyond encryption in transit. LaunchStudio fixed every vulnerability in four days." - Lennart de Boer

What would an enterprise security scan say about your app today?

https://launchstudio.eu/en/blog/ssl-certificate-easy-part-real-security-work

#LaunchStudio #Manifera #WebSecurity #SaaSSecurity #CyberSecurity #VibeCoding #ProductionReady
