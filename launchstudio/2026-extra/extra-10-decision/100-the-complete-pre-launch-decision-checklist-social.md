Myths about being ready for a big customer.

Bram Kooij built Wachtrij, a queue-management tool for municipal service desks, in Lovable. It worked. Three municipalities had piloted it. A fourth, considerably larger, asked for a security assessment before signing.

MYTH: If pilots haven't complained, the product is ready.
FACT: None of the following had produced a complaint, because no pilot had been large or curious enough to find it.

MYTH: Access rules in the interface are access rules.
FACT: They were enforced only in the interface. Any authenticated user could retrieve any municipality's visitor records by changing an identifier.

MYTH: Daily backups mean everything is backed up.
FACT: Backups covered the database, but not the uploaded identity documents. And there was no audit trail, which the assessment required.

MYTH: Small inaccuracies don't matter.
FACT: Reporting boundaries were computed in UTC, so daily visitor counts missed everyone between 23:00 and midnight. And one unindexed query made the largest pilot's dashboard take nineteen seconds.

MYTH: Getting ready for enterprise takes months.
FACT: Nine business days covered database-level access control, backup scope, an append-only audit trail, timezone-correct reporting, indexes and pagination, self-service export and a written data-flow document. Fixed price, agreed in advance.

The assessment passed at the second submission. The contract signed six weeks later, worth roughly nine times the three pilots combined.

"Nothing on that list was something a customer had complained about. Every single item was something that would have ended the contract if the assessment had found it and I had not." - Bram Kooij

What would a security assessment find in your product that no pilot ever has?

https://launchstudio.eu/en/blog/the-complete-pre-launch-decision-checklist

#ProductionReady #SaaS #GovTech #FounderLife #LaunchStudio #Manifera
