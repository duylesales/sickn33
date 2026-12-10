Where do your business rules actually live? Tick what's true:

☐ Approval limits are checked only in the submission screen
☐ Required attachments are checked only in the browser
☐ Nothing stops the same record being submitted twice
☐ An import or bulk path skips the screen entirely
☐ Status can be changed after approval
☐ No foreign keys, no uniqueness, every column nullable

How many did you tick? Carola Mudde's product had all six.

Carola built Declaratie with Lovable, expense claim handling for two small municipalities, a housing foundation and four cultural organisations around Sittard and Geleen, about 1,400 claims a month. The rules: no claim over €500 without approval, a receipt above €50, one submission per claim. All enforced in the browser.

What happened:
✔ A finance officer used Carola's own spreadsheet import, which enforced nothing: 60 claims imported without receipts
✔ A double-click on a slow connection submitted eleven claims twice; eight were paid twice before anyone reconciled
✔ An intern found amounts could be edited after approval; two claims were altered, one innocently and one not

Nine business days of work: the rules written in plain language and confirmed by all seven organisations; existing violations queried, finding 214 rows breaching at least one rule, including 31 claims with no valid organisation reference; data corrected; constraints and foreign keys across eleven tables; a uniqueness constraint that makes double submission impossible rather than unlikely; a check constraint on amounts and a trigger enforcing receipts regardless of entry path; approval made immutable, with changes logged to an append-only audit table; the import rewritten through the same validated path. €4,900.

The eight double payments were recovered over two months. No duplicate or unsupported claims in fourteen months since, and one municipality's accountant asks for the audit trail at every year end.

"My rules were written in a screen, and three different ways into the data did not go through that screen. One of them was an import I had built myself." - Carola Mudde

How many ways into your data skip your screens?

https://launchstudio.eu/en/blog/lovable-supabase-where-business-logic-belongs

#Supabase #Lovable #Database #FinTech #LaunchStudio #Manifera
