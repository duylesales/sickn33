CASE FILE: Checking isolation before customer two

SUBJECT: Roos Willemsen, accountant with a small bookkeeping practice in Hilversum.

PRODUCT: BoekhoudHub, built with Bolt. Client document collaboration and expense tracking for other small independent bookkeepers.

DECISION: Having read about data-isolation failures at other AI-native startups, Roos deliberately paused before onboarding her second bookkeeping client and had the architecture reviewed.

EVIDENCE:
- Bolt had generated reasonable tenant-identifier columns in most tables.
- Two newer features, an expense-receipt upload and a client-notes feature, had been built without proper tenant filtering.
- Any bookkeeper could, in theory, reach another bookkeeper's uploaded client receipts by adjusting a URL parameter.
- No incident yet, because Roos had been the only real user.

REMEDY (LaunchStudio, Launch Ready Package for a multi-tenant architecture audit, €2,100, 9 business days):
- Consistent row-level isolation across all tables.
- Supabase RLS policies configured correctly on the features that had been missed.
- Automated tests that verify tenant isolation on every future code change.

OUTCOME:
- BoekhoudHub launched to 14 independent bookkeepers within two months.
- Zero data-isolation incidents.
- Future isolation gaps now get caught by tests before they reach production.

STATEMENT: "I'd read horror stories about data leaks at other AI startups and didn't want to learn that lesson the hard way. LaunchStudio found two real gaps before a single client was affected." - Roos Willemsen, BoekhoudHub

When did you last check that your newest features filter by tenant?

https://launchstudio.eu/en/blog/multi-tenant-architecture-ai-saas

#MultiTenant #LaunchStudio #Manifera #DataSecurity #AINativeFounder #SaaS
