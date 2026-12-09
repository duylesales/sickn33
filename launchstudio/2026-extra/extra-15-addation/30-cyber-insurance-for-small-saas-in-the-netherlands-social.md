🛡️ Myths about cyber insurance for a small SaaS

MYTH: "The insurance form is just paperwork."
FACT: Lotte Brink built Huurdersportaal with Lovable and Supabase, a portal where tenants report maintenance issues, upload documents and receive announcements. A housing association in Gelderland with around 3,000 homes required cyber insurance in the contract. Her honest answers on the insurer's application brought back a conditional offer, a high premium and a list of issues to fix within 60 days.

MYTH: "Passwords are enough for admin dashboards."
FACT: Hosting, domain registrar and database dashboards had no MFA.

MYTH: "Old collaborators don't matter."
FACT: A former freelancer still had access to the repository and the Supabase project.

MYTH: "Generated apps stay up to date."
FACT: Dependencies hadn't been updated since the app was generated. Backups had never been restored. Email went out without DMARC.

MYTH: "Logged-in means authorised."
FACT: Tenant documents, including identity documents, sat in a bucket readable by any logged-in user.

What LaunchStudio fixed in 8 business days (€2,900):
• MFA on every critical service, named accounts instead of shared logins, the freelancer's access removed
• Tenant documents in private storage with per-tenant Row Level Security and signed links
• Secrets scanned and rotated, dependencies updated with vulnerability alerts
• SPF, DKIM and DMARC configured
• A documented restore test, monitoring and alerts, and a one-page incident procedure

Lotte updated her application with evidence for each answer. The insurer removed the conditions and offered a substantially lower premium. The housing association signed.

"The insurance form was the first honest security review my product ever had. Fixing what it found made the product safer and the policy cheaper." - Lotte Brink

Applying for cyber insurance?

https://launchstudio.eu/en/blog/cyber-insurance-for-small-saas-in-the-netherlands

#CyberInsurance #Cybersecurity #PropTech #SaaS #AIFounder #LaunchStudio #Manifera
