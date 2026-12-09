RouteCheck's quiet rounding error, in numbers.

One pricing engine
Ruben Achterberg, a founder in Gouda, built RouteCheck with Lovable: a fleet inspection app that calculates per-vehicle inspection fees on a tiered pricing structure. The AI-generated calculation ran without errors, returned plausible numbers, and passed his own casual testing on a handful of accounts.

One tier boundary
Where a small rounding flaw lived.

A subset of customers
Those whose usage landed exactly on certain thresholds. They were quietly overcharged by a modest but real amount.

Week after week
For several weeks, with nothing in the interface suggesting anything was wrong.

One sharp-eyed customer
Who compared their invoice against their own usage log and spotted the discrepancy.

Every tier boundary
LaunchStudio corrected the rounding logic, then audited the whole pricing engine for similar boundary conditions instead of patching just the reported case.

Every affected customer
Identified and refunded the difference.

6 business days, €1,150
Pricing logic audit, correction and affected-customer reconciliation. No further billing discrepancies were reported the following quarter.

"It ran, it gave me a number, and the number looked right. That was exactly the problem - I never actually checked if it was right." - Ruben Achterberg

Have you verified your pricing logic at every tier boundary, or just checked that it runs?

https://launchstudio.eu/en/blog/how-much-ai-output-should-you-trust

#AINativeFounder #LaunchStudio #Manifera #AICodeReview #TechnicalFounders
