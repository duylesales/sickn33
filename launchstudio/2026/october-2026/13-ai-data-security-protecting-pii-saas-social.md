CASE FILE: Dental clinic documents, one changed ID away

SUBJECT: Thomas, a developer in Utrecht. Built a compliance management SaaS for small dental clinics in Bolt: clinic managers upload staff certifications and patient consent logs. A Next.js interface on Supabase, built in two weeks.

DISCOVERY: A week before launch, Thomas ran a basic penetration test himself.

EVIDENCE:
- Changing a user ID in the browser's local storage exposed other clinics' uploaded PDF documents.
- The AI had connected the database but implemented none of the RLS policies needed to isolate tenants.
- API routes returned full patient consent records, including names and treatment notes, to any authenticated session, whatever clinic it belonged to.

RISK: Without the advanced SQL to write multi-tenant policies safely, Thomas was looking at a potential GDPR violation involving patient health data.

REMEDY (LaunchStudio, completed in 5 business days, €2,500, Launch & Grow package):
- The Supabase instance audited.
- The Next.js frontend preserved entirely.
- Strict Row Level Security scoped to clinic_id.
- API routes rewritten to select only the fields each view needs.
- Secure, time-limited signed URLs for PDF uploads, blocking unauthorised direct access.

OUTCOME: Thomas launched securely to his first five dental clinics, avoided a violation that could have ended the business, and keeps full ownership of a secure, documented codebase.

STATEMENT: "I knew how to prompt the UI, but I didn't know what I didn't know about database security. LaunchStudio saved me from a massive liability." - Thomas

Have you tried changing an ID in your own app's browser storage?

https://launchstudio.eu/en/blog/ai-data-security-protecting-pii-saas

#LaunchStudio #Manifera #AISaaS #EssentialAIDataSecur #TechFounders
