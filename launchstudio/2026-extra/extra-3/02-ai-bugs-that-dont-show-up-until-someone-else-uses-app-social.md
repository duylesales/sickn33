Myths about testing your own app, from an invoicing tool that was quietly wrong for months.

Marloes Verstappen, a former bookkeeper in Roosendaal, built FactuurTel with Cursor: an AI-assisted invoicing summary tool for small freelancers. She tested it extensively with her own sample invoices, all entered in a consistent, careful format.

MYTH: If it works with your test data, it works.
FACT: A client pasted invoice amounts copied straight from a bank export, with a currency symbol inside the pasted string instead of a clean number.

MYTH: Bad input causes an obvious error.
FACT: FactuurTel's total calculation silently treated the malformed field as zero. No error.

MYTH: Someone would notice quickly.
FACT: It understated that client's monthly total by several hundred euros for two consecutive months, until the client spotted the mismatch against their own bank statement.

MYTH: Fixing a calculation bug means reworking the calculation.
FACT: LaunchStudio added explicit input validation that rejects non-numeric amount fields with a clear error message instead of defaulting to zero. A targeted fix to the parsing logic, with no change to the interface or the core calculation approach. Input validation hardening: 3 business days, €650.

"My own test invoices were always clean numbers because I typed them myself. The bug only existed the moment someone pasted something my own testing had never once produced." - Marloes Verstappen

What happens when a user pastes something you never typed yourself?

https://launchstudio.eu/en/blog/ai-bugs-that-dont-show-up-until-someone-else-uses-app

#AINativeFounder #LaunchStudio #Manifera #InputValidation #AIBugs
