Three weeks after real shipping companies started using VrachtBundel, one of them changed a number in the page URL and saw another company's pending freight.

Milan de Boer ran a small logistics consultancy in Zaandam. He'd built VrachtBundel, a freight-consolidation tool matching small shippers with available truck capacity, in Lovable with its default Supabase integration. With his own test accounts, it worked well.

But Supabase's Row Level Security had never been properly enabled. Every "protected" query could be read by any authenticated user who knew, or guessed, another user's record ID. In testing, with only Milan's accounts, there was nothing to leak. With real customers, there was.

After the incident, Milan searched for "Supabase security audit" and found LaunchStudio. LaunchStudio audited every RLS policy, found and fixed the missing isolation policies across all of VrachtBundel's tables, and added database-level tests to confirm cross-tenant leakage was fully closed. Additional indexing came along too, and improved query performance as a side benefit. €1,800 with the Launch Ready Package for a security audit, resolved in 4 business days.

The exposure was fully closed within 48 hours of Milan's first contact. VrachtBundel resumed onboarding shipping companies, now with a documented security audit to show any prospect who asked about data protection. A near-crisis became a trust signal.

"I had no idea Row Level Security was even a setting I needed to check. LaunchStudio didn't just fix it - they showed me exactly what had been exposed and made sure it could never happen again." - Milan de Boer, VrachtBundel

Have you logged in as one customer and tried to open another customer's record?

https://launchstudio.eu/en/blog/supabase-vs-firebase-vs-planetscale-2027

#Supabase #Firebase #LaunchStudio #Manifera #DatabaseSecurity #AINativeFounder
