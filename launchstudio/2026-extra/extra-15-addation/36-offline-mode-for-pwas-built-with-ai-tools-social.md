🏠 Dakcontrole, by the numbers

1 former roofer turned building inspector: Hendrik Bos. He built Dakcontrole with Lovable and Supabase so inspectors can complete roof and facade checklists, take photos and generate reports for housing associations.

0 service workers. Open the app without signal and you got a browser error.

1 save per ticked checklist item, sent straight to Supabase. When the connection dropped on a rooftop or in a stairwell, saves failed silently.

Photos taken offline: lost when the app reloaded.

2 inspections instead of 1, sometimes, when an inspector retried after reconnecting.

And some inspectors kept paper notes, just in case.

What LaunchStudio built (15 business days, €5,700):
→ A PWA with a precached app shell and stale-while-revalidate caching for checklist templates
→ 3 days of assignments per inspector, with addresses and previous findings, stored in IndexedDB
→ Inspections created locally with client-generated UUIDs, which the server uses to prevent duplicates
→ Photos compressed and stored as blobs
→ A sync queue with retries and a visible status per inspection
→ Inspections locked to the assigned inspector, Row Level Security checking every synced record
→ Logout clearing local data only after everything has synced

The results:
0 lost reports since.
Around 2,800 inspections in the following quarter, many without signal.
0 paper backup notes.
2 housing associations cited the reliability when extending their contracts.

"On a roof you don't have time to wait for a connection. Now the app waits for the connection instead of my inspectors." - Hendrik Bos

Does your app work in a basement?

https://launchstudio.eu/en/blog/offline-mode-for-pwas-built-with-ai-tools

#PWA #OfflineFirst #PropTech #FieldService #AIFounder #LaunchStudio #Manifera
