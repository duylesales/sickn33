CASE FILE: The invoice that quietly went stale

SUBJECT: Uurlijst, built by Thijs Overkamp, a founder in Nijmegen, with Lovable. Freelancers log hours, categorise them by client and generate a weekly summary. It worked exactly as Thijs had asked Lovable to build it.

THE BUG: When a freelancer edited a logged hour after the invoice for that week had been generated, the invoice total silently stayed the same. The app showed one thing, the freelancer had billed another.

WHY NOBODY SAW IT: It wasn't a crash. It was a quiet, compounding accuracy bug. Nobody demos editing an entry after generating an invoice from it, and Thijs never asked Lovable to handle it, because he didn't know to ask.

RELATED FINDING: The same audit found that hours could be logged with a future timestamp, so a week's summary could include time that hadn't happened yet if a date was entered wrongly. No visible damage yet, but the same category of issue: a rule Thijs understood intuitively and never told Lovable to enforce.

REMEDY (LaunchStudio, 8 business days, €2,400):
- Invoicing logic rebuilt so edits after generation trigger a recalculation flag instead of going stale.
- A lock on finalised invoices, editable only with an explicit override.
- Automated tests covering the edit-after-invoice sequence.
- A server-side check rejecting any time logged later than the current moment.

STATEMENT: "I thought I'd built the whole thing. I hadn't even thought about what happens if someone edits an entry after I've already sent the invoice for it - because why would I have tested that myself?" - Thijs Overkamp

Which rules in your business does your app know only because you never broke them in a demo?

https://launchstudio.eu/en/blog/the-real-role-of-ai-in-software-engineering-teams-today

#AINativeFounder #LaunchStudio #Manifera #LovableAI #SoftwareEngineering
