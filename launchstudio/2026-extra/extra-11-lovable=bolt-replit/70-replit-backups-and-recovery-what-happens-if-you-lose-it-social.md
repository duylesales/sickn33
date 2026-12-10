Myths about backups and agent-generated migrations.

Daan Poelman built Voorraadje on Replit, a stock-tracking tool for six specialist shops around Venlo: a bicycle dealer, two bookshops, a lighting retailer and two hardware stores.

MYTH: An agent tidying your schema only removes what's unused.
FACT: A session asked to tidy the schema dropped a column it judged unused. It held the purchase price for each stock movement, shown on no screen but used by the annual valuation report. Fourteen months of values, across roughly 90,000 movements.

MYTH: Automated backups have you covered.
FACT: Daan found out nine days later, when a shop's valuation report came back as zeros. Backups kept seven days. Point-in-time recovery wasn't enabled on his tier.

MYTH: If it's gone from the backups, it's gone.
FACT: A manual export he'd taken three months earlier and left on his laptop saved three months of prices. Six weeks were rebuilt from supplier invoices for four shops, and written off for the other two after a hard conversation.

MYTH: The fix is just better backups.
FACT: The fix was also about permissions and process. Point-in-time recovery enabled. A weekly export to a second provider. Versioned file storage. Soft deletion and an audit trail on stock tables. App credentials separated from a set holding destructive rights, so no agent session can drop anything. Data-touching migrations read by Daan and preceded by a manual snapshot. A restore rehearsed, timed at 34 minutes. €3,800, completed in 7 business days.

Both shops stayed. Nothing has been lost since, and the restore has been rehearsed twice more.

"My backups were seven days old and the mistake was nine days old. Two days. The only reason I recovered anything was a file I had forgotten about on my own laptop." - Daan Poelman

How long would it take you to notice a missing column, and is that inside your backup window?

https://launchstudio.eu/en/blog/replit-backups-and-recovery-what-happens-if-you-lose-it

#Replit #Backups #DisasterRecovery #DataLoss #LaunchStudio #Manifera
