Offertetool's codebase consolidation, in numbers.

~120 firms
Installation and construction firms across Noord-Holland use Pepijn Aalbers's quotation tool, built in Cursor.

7 months
Pepijn worked on it alone, before hiring a part-time developer.

3 ways
To load a customer record, surfaced in the handover conversation.

2 error-handling patterns
And 2 approaches to validation.

3 tables
Altered directly in the database dashboard and missing from the repository, so the new developer's local environment didn't match production.

0 clear answers
On which pattern was intended. All three had been correct on the day they were written.

1 data access layer
The other two migrated onto it. Validation consolidated into shared schemas used by client and server.

15 lines
The rules file stating the data access, security and validation invariants, plus a one-page architecture note. The three dashboard-only tables were captured as migrations, and tests around quotation calculation let the consolidation be verified.

2 weeks ➜ 3 days
The new developer's first attempt at a feature, versus their first feature after the consolidation.

6 business days, €2,600

"I had been arguing with my own codebase for months and blaming the tool. The tool had no idea what I had decided, because I had never written any of it down." - Pepijn Aalbers

How many ways does your codebase do the same thing?

https://launchstudio.eu/en/blog/cursor-rules-and-context-keeping-code-maintainable

#Cursor #DeveloperTools #CleanCode #SoftwareArchitecture #LaunchStudio #Manifera
