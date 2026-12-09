CASE FILE: A design studio that kept the whole project

SUBJECT: Studio Koppel, an 8-person branding and interactive design studio in Utrecht, led by co-founder and Creative Director Maarten van Leeuwen.

THE BRIEF: A longstanding client, a sustainable energy consultancy with over 150 corporate accounts, wanted an interactive carbon footprint audit portal: client logins, automated PDF report generation and subscription billing. Budget: €38,000.

THE RISK: Turning down the development portion meant handing the client to an outside technical agency that might eventually poach the branding retainer too.

DIVISION OF WORK:
- Studio Koppel designed the full UI in Figma and built interactive components with Lovable and React.
- LaunchStudio built the architecture underneath: a multi-tenant PostgreSQL database on Supabase with granular organisational permissions, a server-side carbon calculation engine, a background worker generating signed, tamper-evident PDF audit certificates, multi-currency billing via Stripe and Mollie with automated tax, and enterprise SSO (Google Workspace and Microsoft Azure AD).

KEY DETAILS:
- Row-Level Security scoped to each account's organization_id, so one client's audit data is never queryable from another session, even if the application layer has a bug.
- Certificates rendered server-side in a Supabase Edge Function and signed with a detached cryptographic signature, a requirement the consultancy's compliance team called non-negotiable.

VERDICT: Delivered in 6 weeks, two weeks ahead of schedule. LaunchStudio's fixed-price backend: €7,200 (Launch & Grow Custom Scope). Studio Koppel captured over €30,000 in gross margin and kept 100% of the client relationship.

STATEMENT: "Before LaunchStudio, we were leaving tens of thousands of euros on the table every quarter because we were terrified of botching backend security. Now, we pitch custom web applications with complete confidence, knowing we have 120+ senior engineers backing up our designs." - Maarten van Leeuwen

Which client projects is your studio handing away because of the backend?

https://launchstudio.eu/en/blog/creative-agency-uses-launchstudio-as-backend-department

#LaunchStudio #Manifera #CreativeAgency #WhiteLabel #AgencyLife #WebDevelopment #SaaS
