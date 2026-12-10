At half past four on a Thursday, a retailer phoned Mark Oudshoorn. The per-till breakdown was empty.

Mark built Kassakoppeling with Lovable, point-of-sale integration syncing sales into stock and accounting systems for 34 independent shops around Gorinchem and Leerdam. For a year he had deployed straight to production from his working environment. No staging. He'd never done a rollback.

That afternoon he'd asked an agent session to tidy up the sales table. The migration it generated dropped the column recording which till each transaction came from. Nothing errored, and the app still worked. But the breakdown eleven retailers used for staff reconciliation came back empty, and the accounting export now put every sale on a single till.

He reverted the code. Nothing changed, because the data was gone. The backup was from that morning, and restoring it would have wiped a day of trading for all 34 shops. He couldn't simply restore either.

The next six business days rebuilt it properly. The till column reconstructed for that day by matching transactions to retailers' own till receipts; two shops couldn't fully supply theirs, and that part was written off with their agreement. A staging environment with anonymised data, blocked from indexing. Reproducible builds from a repository, every deploy tied to a commit, rollback tested at 40 seconds. Expand-and-contract for schema changes, with a rule that Mark reads any migration touching data before it runs, after a manual snapshot. A simple feature flag mechanism. Database credentials separated so the app's ordinary account can't drop anything. And a five-line release routine, stuck to the side of his monitor. €3,400.

Eleven months without an incident. The change Mark values most is the smallest one, reading data migrations before they run. It has caught two more destructive suggestions since.

"Reverting the code took thirty seconds and changed nothing, because the column was gone. That was the afternoon I learned that undo and rollback are not the same thing." - Mark Oudshoorn

Do you read the migrations your AI writes before they run?

https://launchstudio.eu/en/blog/lovable-hosting-releases-you-can-undo

#DevOps #Lovable #Migrations #Retail #LaunchStudio #Manifera
