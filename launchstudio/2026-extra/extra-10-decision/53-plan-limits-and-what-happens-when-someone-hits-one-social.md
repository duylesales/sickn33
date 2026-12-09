The plan limit that held until the first bulk import (dramatized, real facts)

ANOUK: Three tiers, separated by monthly invoice volume. Works exactly as designed. Four months, no problems.
(A customer migrating from another system imports 340 invoices in one afternoon. Their plan allows 100.)
ANOUK: How did that get through?

Anouk Verstraeten launched Factuurly, an invoicing tool for freelance collectives, built in Lovable.

ENGINEER: The limit check reads the count, compares, inserts. Once per invoice.
ANOUK: That sounds fine.
ENGINEER: With dozens of requests in flight at once, every check saw a stale count and passed.
ANOUK: Is it just that one account?
ENGINEER: Four others are sitting between 104 and 190, through ordinary two-tab usage.
ENGINEER: And the counting query counts every invoice ever created, not the current period, on a table with no index for that filter. It's slowing down for your three largest accounts.
ANOUK: So my pricing page...
ENGINEER: ...was describing something the product didn't actually do.

The fix: enforcement moved into the database with an atomic counter per billing period, a proper index, and an 80% warning email. The five over-limit accounts were offered a prorated upgrade instead of retroactive enforcement, and three of the five upgraded. Invoice creation also got measurably faster for the largest accounts. Usage-limit enforcement and metering rebuilt in 3 business days.

"My pricing page had been describing something my product did not actually do. It only became visible when someone used it seriously." - Anouk Verstraeten

What happens to your plan limits when someone imports in bulk?

https://launchstudio.eu/en/blog/plan-limits-and-what-happens-when-someone-hits-one

#SaaS #Pricing #ProductEngineering #IndieHacker #LaunchStudio #Manifera
