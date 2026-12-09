One missing WHERE clause away from a breach. VlootSlim, phase by phase.

PHASE 1: The pilots
Liesbeth Koeman, a founder in Rotterdam, built VlootSlim: a fleet telematics and vehicle maintenance SaaS, with 8 small logistics pilot customers.

PHASE 2: The big prospect
A national transport carrier with 180 vehicles requested a pilot. First, an external cybersecurity architecture review before connecting their fleet API.

PHASE 3: The finding
VlootSlim's vehicle locations table relied on client-side filtering. By modifying the API payload in browser DevTools, any logged-in driver could query GPS coordinates for vehicles belonging to rival transport companies.

PHASE 4: The re-architecture
Liesbeth engaged LaunchStudio to rebuild the multi-tenant foundation:
- every database table restructured to enforce strict tenant_id foreign keys,
- PostgreSQL Row-Level Security restricting all reads, inserts and updates to the authenticated organisation,
- a secure workspace-switching mechanism so fleet managers can oversee multiple subsidiaries cleanly.
Launch Ready Package, multi-tenant database restructuring, RLS policies and workspace switching: completed in 6 business days, €2,400.

PHASE 5: The re-audit
VlootSlim passed the enterprise security re-audit with zero findings.

PHASE 6: The contract
A €32,000 annual recurring contract with the national logistics provider.

"We were one missing WHERE clause away from a catastrophic privacy breach. LaunchStudio turned our fragile prototype into a fortress where tenant data is isolated at the database level. That gave our enterprise clients the confidence to sign." - Liesbeth Koeman

Is your tenant isolation enforced in the database, or filtered in the browser?

https://launchstudio.eu/en/blog/multi-tenant-trap-saas-architecture-isolation

#LaunchStudio #Manifera #SaaSSecurity #MultiTenant #RowLevelSecurity #Supabase #B2BSaaS
