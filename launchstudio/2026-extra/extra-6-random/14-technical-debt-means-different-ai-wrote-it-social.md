Nina Bosch fixed a permissions bug, tested it and shipped it. Weeks later, a customer reported the exact same bug.

Nina, a founder in Groningen, built ArchiefKoppel with Cursor: a document management SaaS for small legal and administrative firms, with document tagging, version control and access permissions. The codebase looked clean by most measures: well-organised files, sensible naming, readable functions.

So when a customer reported the same permission bug in a different part of the product, it made no sense. She'd already fixed it.

Except she'd fixed one copy. Cursor had implemented near-identical permission-checking logic in eight different files, instead of building it once as a shared function the whole app called. Nobody cut a corner on purpose. The AI simply had no instinct to notice it had already solved the problem elsewhere, and Nina hadn't thought to look for that pattern.

She brought ArchiefKoppel to LaunchStudio for a structural review. Engineers:
- searched the codebase systematically for duplicated logic,
- consolidated the eight permission-checking implementations into one shared function,
- added a check to catch similar duplication in future AI-generated additions.

ArchiefKoppel now has one authoritative source for permission logic instead of eight. Codebase-wide duplication audit and consolidation: 5 business days, €1,150.

"I kept fixing the same bug in different clothes. It took someone else pointing out it was never one bug - it was eight copies of the same mistake." - Nina Bosch

How many copies of your most important logic exist in your codebase?

https://launchstudio.eu/en/blog/technical-debt-means-different-ai-wrote-it

#AINativeFounder #LaunchStudio #Manifera #TechnicalDebt #CodeQuality
