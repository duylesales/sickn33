OffertePlan and the bid nobody could prove, phase by phase.

PHASE ONE: The build
Bas Wolters, a founder in Apeldoorn, built OffertePlan with Cursor: a construction bid management tool for small and mid-sized contractors. Draft a bid, send it, revise it if the client pushes back on price. A clean, simple interface that looked polished in every early demo.

PHASE TWO: The dispute
Months after launch, a contractor customer's client insisted a specific lower price had been agreed verbally and then confirmed in the tool. The contractor's current bid record showed a higher number.

PHASE THREE: No evidence
The revision had silently overwritten the original. Nothing in OffertePlan's database preserved what the bid looked like before the edit. Bas had no evidence either way, and the dispute escalated into a strained conversation the software was supposed to prevent.

PHASE FOUR: The root cause
LaunchStudio's review found it quickly: bid edits ran as direct row updates, with no history table.

PHASE FIVE: The fix
A proper versioned bid model. Every revision writes a new immutable record with a timestamp and editor. The current version stays clearly marked. Contractors can pull up the full revision history in one click and export it as a PDF for exactly this kind of dispute. Bid versioning and audit trail implementation: 7 business days, €1,450.

Customers can now settle pricing disagreements by pointing to a specific, timestamped version of the bid.

"I didn't think about version history until a customer's dispute made it obvious we had no way to prove either side's story. Now every bid edit leaves a trail - it's the feature nobody asks for until they desperately need it." - Bas Wolters

If a customer disputed an old price, could your app show what it said before the edit?

https://launchstudio.eu/en/blog/construction-bid-ai-tool-version-control-disputes

#AINativeFounder #LaunchStudio #Manifera #ConstructionTech #AIDatabase
