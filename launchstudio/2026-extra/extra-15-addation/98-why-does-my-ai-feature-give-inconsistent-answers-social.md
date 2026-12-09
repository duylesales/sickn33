An open letter to every founder who thinks the AI is the clever part of their feature

Dear founder,

Iris Dekker thought so too. She built Bonnetjesbak with Lovable and Supabase: freelancers and small businesses photograph receipts, an AI model extracts supplier, date, amount and VAT and assigns a bookkeeping category. Around 1,300 users relied on it for their quarterly VAT returns.

Then the complaints came. The same kind of receipt landed in different categories. VAT amounts sometimes didn't add up. Occasionally a receipt was saved with no data at all.

Here's what was underneath:
- One loose prompt, "read this receipt and return the details", with the code splitting the text answer by line. When the model added an introduction, every field shifted.
- VAT and totals calculated by the model, wrong on about one in fifteen receipts with mixed VAT rates.
- Categories from the model's own judgement, with no list of allowed values.
- A general model alias, updated a month before the first complaints.

What LaunchStudio did in 9 business days, for €3,100: a structured-output request with a strict schema, a fixed category list matching Dutch bookkeeping practice, and examples for hard cases like fuel, mixed-rate supermarket receipts and foreign suppliers. Every response validated, retried once on failure, then marked for user review instead of saved blank. VAT and totals calculated in code from extracted line amounts and rates, with a mismatch flag against the printed total. The model version pinned. An evaluation set of 220 anonymised receipts run before every prompt or model change, and one-tap category corrections feeding new examples into it.

The result: category accuracy on the evaluation set rose from about 81% to 96%. VAT calculation errors dropped to zero. Blank records disappeared. Support messages about wrong receipts fell by more than 70% in the next quarter, around the busy VAT deadline.

In Iris's words: "I thought the AI was the clever part. The reliable part turned out to be everything around it." - Iris Dekker

Reliably yours,
The LaunchStudio team

P.S. Is your AI feature pinned to a model version, or to whatever the alias points at today?

https://launchstudio.eu/en/blog/why-does-my-ai-feature-give-inconsistent-answers

#LLM #AIEngineering #StructuredOutput #FinTech #AIFounder #LaunchStudio #Manifera
