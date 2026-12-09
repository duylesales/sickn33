The €400 fix (dramatized, real facts)

BRAM: I need secure file access added to ClientPortal.
MARKETPLACE FREELANCER: €400. Done in four days.
BRAM: (four days later) Downloads work, and the access restrictions look right.

Six weeks later.

ACCOUNTING-FIRM CUSTOMER: One of our clients got a download link. They changed the URL slightly and it opened a different client's tax documents.

(Bram brings ClientPortal to LaunchStudio.)

ENGINEER: The €400 fix enforced access checks only in the frontend file browser. Not on the file storage requests themselves.
BRAM: So the screen looked locked, and the storage wasn't.
ENGINEER: A Row Level Security gap the original fix never addressed. We enforce access control directly at the storage and API layer, not just the interface.
BRAM: And the customer?
ENGINEER: You disclose and resolve it with them now, before it escalates.

Bram Oosterhuis, a founder in Apeldoorn, built ClientPortal with Cursor: a document-sharing tool for small accounting firms. Launch Ready Package, storage-layer access control remediation: live in 8 business days, €2,000. Bram resolved the incident with his affected customer before it escalated further. Between both fixes, the total cost came to roughly four times what doing it correctly the first time would have cost.

"I saved €1,600 on paper. Then I spent the next month finding out what that gap actually cost - in the incident, the disclosure call, and the fix I should have paid for the first time." - Bram Oosterhuis

Is your file access enforced at storage, or only on the screen?

https://launchstudio.eu/en/blog/free-trap-cheap-ai-app-fixes-cost-more

#AINativeFounder #TechnicalDebt #StartupMistakes #LaunchStudio #Manifera #ProductionReady
