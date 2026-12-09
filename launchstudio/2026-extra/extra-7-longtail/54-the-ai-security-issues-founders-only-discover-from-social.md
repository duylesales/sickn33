CASE FILE: The bug report that wasn't about the bug it named

SUBJECT: LeaseDeck, built by Lukas Brandner, a founder in Vienna, with v0. Lease and document management for small landlords: landlords upload lease documents, tenants view their own. Two months of quiet, steady use.

REPORT: An ordinary-looking support email from a tenant. A document preview "looked wrong": the wrong lease PDF loaded when they clicked their own.

INITIAL ASSESSMENT: A rendering bug.

ACTUAL FINDING:
- Document IDs were sequential and predictable.
- The preview endpoint never verified that the requesting tenant owned the lease. It served whatever document ID was in the URL.
- The tenant had done nothing malicious. They had clicked a stale link that happened to point at a neighbouring tenant's document, and it loaded without complaint.

REMEDY (LaunchStudio, the same week; 6 business days, €1,800):
- Server-side ownership verification on every document request.
- Non-guessable identifiers instead of sequential IDs.
- A review of every other endpoint for the same missing-check pattern, before it could surface through another bug report.

STATEMENT: "The tenant thought they were reporting a display glitch. They were actually reporting a security hole, and neither of us realized it at first." - Lukas Brandner

Which of your "display glitch" reports might be something else?

https://launchstudio.eu/en/blog/the-ai-security-issues-founders-only-discover-from

#AINativeFounder #LaunchStudio #Manifera #AISecurity #Authorization
