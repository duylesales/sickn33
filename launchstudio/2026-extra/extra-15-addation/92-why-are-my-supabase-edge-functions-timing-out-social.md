Is your edge function doing a day's work in one breath? Tick what's true:

☐ One function call does extraction, AI analysis and summarising while the user waits.
☐ A whole document goes to the AI model in a single request.
☐ Scanned PDFs are processed in the same function as text PDFs.
☐ A batch upload loops over every file inside one function call.
☐ One failure stops the rest of the batch.
☐ Users get no progress, just a spinner.

How many did you tick? Joost van Leeuwen's Huurcheck ticked them all.

Huurcheck, built with Lovable and Supabase, analyses commercial lease contracts for property managers with an AI model, flagging unusual clauses, indexation terms and notice periods. Pilots with three property management firms went well with short contracts. Then one firm uploaded a batch of 60 long leases for an annual review, and nearly every analysis timed out. Long contracts exceeded the wall-clock limit. Scanned PDFs pushed text extraction over the CPU limit.

What LaunchStudio built in 9 business days, for €3,200:
✔ One job per contract, with an immediate response on upload
✔ A queue processing contracts one by one
✔ Text extraction as its own step
✔ Contracts split into sections analysed in parallel, with timeouts and retries
✔ A final step combining the results
✔ A dedicated OCR service for scanned PDFs
✔ Progress per contract, and an email when a batch is complete
✔ Failed contracts retried twice, then marked for manual review with the reason

The result: the 60-lease batch completed in about 25 minutes without a single timeout. Since then, batches of up to 300 contracts have run reliably, and two of the pilot firms became paying customers on annual plans.

"My function tried to do a day's work in one breath. Splitting it into jobs made it boring, and boring is exactly what my customers wanted." - Joost van Leeuwen

What happens when your biggest customer uploads their biggest batch?

https://launchstudio.eu/en/blog/why-are-my-supabase-edge-functions-timing-out

#Supabase #EdgeFunctions #AIEngineering #PropTech #AIFounder #LaunchStudio #Manifera
