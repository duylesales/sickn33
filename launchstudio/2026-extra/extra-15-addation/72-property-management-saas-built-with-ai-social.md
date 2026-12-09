An open letter to every property manager who built their own tenant portal

Dear property manager,

Rachid Amrani is one of you. In Den Haag he manages around 600 rental homes for private owners, and he built Huurdersloket with Bolt and Supabase: applicants apply for available homes, tenants report maintenance issues, owners see monthly reports. It saved his team hours every week, and two other management companies asked to use it.

Before onboarding them, a review found this:
- Applicants' payslips, employer statements and full passport copies sat in a public bucket with predictable file names.
- A policy let any authenticated user read all applications, so applicants could see each other's income.
- Contractors received full tenant profiles, with phone numbers and payment status.
- Rejected applications were never deleted.
- Rent was tracked in a spreadsheet and exported to the portal by hand.

Over 18 business days, for €7,200, LaunchStudio redesigned it. Income information is now collected only for shortlisted applicants. Identity is verified without storing full passport copies, and documents of rejected applicants are deleted after four weeks. Documents live in private storage with signed links. Row Level Security separates management companies, owners, tenancies, applications and work orders, and contractors see only work order details and access instructions. Rent is collected by SEPA direct debit through Mollie Connect, with reminders for failed collections. Service cost statements come from recorded costs with an audit trail, photo location metadata is stripped, and staff and owners use MFA.

The outcome: both management companies onboarded after a privacy review, bringing the platform to around 1,900 homes. Arrears dropped noticeably. And the deletion policy became a selling point in privacy conversations with owners.

In Rachid's words: "I built the portal to save my team time. I hadn't realised I'd also built a warehouse of other people's payslips that anyone could walk into." - Rachid Amrani

With care for your applicants' data,
The LaunchStudio team

P.S. Who can read your applications table right now?

https://launchstudio.eu/en/blog/property-management-saas-built-with-ai

#PropTech #PropertyManagement #GDPR #Mollie #AIFounder #LaunchStudio #Manifera
