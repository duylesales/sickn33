One user per account vs a second person logging in. Cliëntlijn, before and after.

Ravi Kumar built Cliëntlijn, a small-practice CRM for independent accountants, in Lovable, and launched it to individual users. Six weeks in, three customers asked to add colleagues, so he built an invitation flow himself over a weekend. The invitation worked. The access rules didn't.

BEFORE ➜ AFTER

A database policy on client records reading "allow if the requesting user is authenticated", a placeholder from an early prompt never tightened ➜ Database-level policies rewritten and tested with multiple accounts
Invisible while every account had one user who only saw their own data through interface filtering ➜ Organisation-scoped ownership across every table
A second user able to reach any client record in the system through direct requests, including other accounting practices' ➜ Access limited to the user's own organisation
Invitation tokens not tied to anyone ➜ Tokens bound to the invited address
Removed users keeping their sessions ➜ Immediate session revocation on removal
A bug waiting since the first week ➜ Caught by a pre-expansion review four days after invitations went live, before any customer discovered it

Existing accounts were migrated without data loss. Multi-tenant restructure and access-rule rebuild: 5 business days, fixed price.

"The permission bug had been sitting there since the first week. It could not do any harm while everyone was alone in their own account, and it became a data breach the day I added the feature customers were asking for." - Ravi Kumar

What can a second user in the same account reach through a direct request?

https://launchstudio.eu/en/blog/invite-and-team-accounts-what-breaks-when-a-second-person-logs-in

#SaaS #DataSecurity #MultiTenant #ProductEngineering #LaunchStudio #Manifera
