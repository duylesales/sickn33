An internal tool with a company_id column vs a product that enforces tenancy. Rittenboek, before and after.

Ruben de Wit, a founder in Zwolle, built Rittenboek with Cursor over two winters: a trip-logging and driver-hours tool for his family's transport company. A competitor's operations manager asked to buy access, and within four months five companies were paying. Ruben added a company_id column, filtered his queries, and shipped. Then a driver who moved between two customer firms reported seeing his old employer's routes in a report.

BEFORE ➜ AFTER

A report joining through child rows with no tenancy, so the parent-level filter pulled everything ➜ Composite foreign keys carrying company_id through every child table
Three more paths to the same class of leak ➜ Postgres row-level security on all owned tables
No proof isolation works ➜ A cross-tenant access test suite in CI
A global unique index on driver number that blocked a customer's onboarding ➜ Tenant-aware constraints
A Slack webhook still pointing at the family company's channel, among eleven hardcoded values ➜ A tenant settings record
Two days of manual setup per new customer ➜ Onboarding in under an hour, plus an audit log with impersonation support

Nothing had been hacked. A naming convention just wasn't the same as enforcement. Fixed price €4,100, delivered in 11 business days. Rittenboek then passed its first procurement questionnaire, a 40-question spreadsheet, without Ruben guessing at a single answer.

"I'd read about multi-tenancy and assumed I had it because I had a company_id column. What I actually had was a naming convention. The database wasn't enforcing anything until we made it." - Ruben de Wit

Is your tenancy enforced by the database, or by a naming convention?

https://launchstudio.eu/en/blog/turning-an-internal-tool-into-a-product-you-sell

#IndieHacker #SaaS #LaunchStudio #Manifera #MultiTenancy #AICoding
