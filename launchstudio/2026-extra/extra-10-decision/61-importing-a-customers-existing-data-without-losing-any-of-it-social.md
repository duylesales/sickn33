The import worked on one file: the founder's own. Ledenlijst, step by step.

STEP 1: The product
Pieter Vandenberghe launched Ledenlijst, a membership-administration tool for Belgian sports clubs, built in Lovable. The import worked flawlessly in testing, with a file he'd made himself.

STEP 2: Customer one
1,240 members exported from Excel on a Dutch-language Windows machine: semicolon-separated, Windows-1252 encoded, dates as DD/MM/YYYY, a summary row at the bottom. The import read it as one column, failed, and left nothing behind. As it turned out, the better of the two outcomes.

STEP 3: Customer two
A comma-separated file that parsed. It failed on row 380, at a member with no email address, after writing 379 records.

STEP 4: The retry
She fixed that row and re-imported, creating 379 duplicates.

STEP 5: Two days later
Eleven attempts. Roughly 3,000 records for a club of 620 members. Then she asked to cancel.

STEP 6: The rebuild
Encoding and separator detection. A validate-then-write structure. A mapping and preview step. Duplicate matching on email, with a stated behaviour. Transactional writes. Per-import tagging, enabling undo.

STEP 7: The outcome
The customer who'd asked to cancel migrated successfully at the second attempt, and stayed. Import rebuild: 4 business days, fixed price.

"My import worked on my file. It turned out that was the only file in the world it worked on." - Pieter Vandenberghe

Have you tested your import with a real customer's Excel export?

https://launchstudio.eu/en/blog/importing-a-customers-existing-data-without-losing-any-of-it

#SaaS #DataMigration #IndieHacker #FounderLife #LaunchStudio #Manifera
