KlantOverzicht's slow dashboard, in numbers.

A handful
Of sample records in every test account. Yara Simons, a founder in Vlaardingen, built KlantOverzicht with Cursor: customer dashboard SaaS that lists customers and, for each one, shows related activity records inline. In every demo for early prospects, it loaded near-instantly.

Roughly 4,000
Records already in a real customer's account when they onboarded from a prior system.

14 seconds
The dashboard's new load time. Yara first suspected a hosting or network issue.

Hundreds
Of individual database queries per page load, one per record, instead of a single batched query. A textbook N+1 pattern that test data had been small enough to hide.

One joined query
Per page load after LaunchStudio rewrote the core dashboard queries with eager loading.

Under 400 milliseconds
The new load time for the same 4,000 records.

One regression guard
A lightweight query-count check in the test suite, so future N+1 patterns get caught in development instead of in front of a customer.

5 business days, €750
Query optimisation across core dashboard views plus automated query-count regression testing.

"I kept assuming it was a server problem. It never occurred to me that the code itself was quietly asking the database for the same thing thousands of times." - Yara Simons

Have you tested your app with a real customer's volume of data?

https://launchstudio.eu/en/blog/n-plus-one-query-ai-generated-orm

#AINativeFounder #LaunchStudio #Manifera #DatabasePerformance #ORMOptimization
