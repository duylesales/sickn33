How many customers do you really have? Tick what's true:

☐ Your duplicate check runs in the browser
☐ It only matches exact names
☐ A double tap on mobile can submit a form twice
☐ Imports skip the duplicate check
☐ You can't merge two records without losing history

How many did you tick? Marijke Sanders ticked all five.

She launched Offertepro, a quoting tool for construction subcontractors, built in Bolt. Nine months in, a customer complained they'd sent the same quote to one client twice, at different prices, from two records that both showed up in search.

The review found:
✔ 1,847 client records covering roughly 1,100 real companies
✔ Around 60% of duplicates from double-submitted forms on mobile connections: two requests reached the server before either check finished
✔ The rest from imports, and from name variations the exact-match check never caught
✔ Several companies with their history split across three or four records, so no single one showed the full picture
✔ No duplicate could just be deleted, because quotes, invoices and notes referenced them

The fix: normalised email plus account-scoped unique constraints in the database, protection against double submission at the button and request level, a fuzzy warning on similar names at creation, and a merge function repointing quotes, invoices, notes and attachments. Existing duplicates were merged over two days, with a report for the customer to review before anything was applied. Deduplication, constraints and merge tooling: 4 business days.

"My product had been telling me I had 1,847 clients. I had about 1,100, and I had been making decisions with the bigger number for most of a year." - Marijke Sanders

How many of your records are the same customer twice?

https://launchstudio.eu/en/blog/duplicate-records-and-the-cleanup-you-will-eventually-need

#SaaS #DataQuality #IndieHacker #FounderLife #LaunchStudio #Manifera
