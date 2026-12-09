"Are you sure?" vs a delete you can actually undo. Adresboek Pro, before and after.

Tomas Rietveld runs Adresboek Pro, a contact-management tool for recruitment agencies, built in Lovable. A customer asked for bulk delete to clean up dormant contacts. It was added in an afternoon: checkboxes, select-all, a delete button and an "Are you sure?" dialog.

A recruiter filtered to contacts untouched for two years, saw 43 results, ticked select-all and deleted.

BEFORE ➜ AFTER

Select-all sending every contact ID the frontend had loaded: 214 records, including active clients ➜ Explicit page-versus-filter selection, with the affected count stated
Permanent deletion ➜ Soft delete with a 30-day recovery window
Notes and placement history removed by cascade rules nobody had reviewed ➜ Recoverable records
An "Are you sure?" dialog that couldn't count ➜ Typed confirmation for deletions over 50 records
Running inside the request, timing out after 180 of 214, prompting a second click on what remained ➜ Background execution with progress and partial-failure reporting
No record of what was affected ➜ Operation tagging enabling one-click undo
No per-record checks ➜ Per-record authorisation
Recovery by restoring a morning backup into a separate database, losing notes added since ➜ Undo in one click

Bulk operation rebuild with soft delete and undo: 4 business days.

"The dialog said 'Are you sure?'. It could not tell her she was about to delete 214 records instead of 43, because nobody had asked it to count." - Tomas Rietveld

Does your bulk action act on what the user sees, or on everything loaded?

https://launchstudio.eu/en/blog/bulk-actions-and-the-undo-that-should-come-with-them

#SaaS #ProductSafety #IndieHacker #FounderLife #LaunchStudio #Manifera
