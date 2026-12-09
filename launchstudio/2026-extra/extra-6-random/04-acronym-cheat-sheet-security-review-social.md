"Do you have RLS set up?" FactuurGrip, before and after.

Thijs Overmars, a founder in Tilburg, built FactuurGrip with Bolt: an invoicing tool for freelancers. On a call with a potential technical advisor, he was asked whether FactuurGrip had "RLS set up". He didn't know what RLS stood for, said so honestly, and the advisor suggested getting it checked. It turned out FactuurGrip didn't have it, and the gap was exactly the kind RLS is meant to close.

BEFORE ➜ AFTER

Any logged-in customer could view another customer's invoices by changing a URL parameter ➜ Row-level security policies at the database layer
No database rule stopping the request ➜ Invoice records scoped to the authenticated account, whatever ID appears in the request
Safe-looking in normal use, wide open to anyone who tried ➜ Ownership enforced by the database itself, independent of what the frontend shows
One known gap ➜ All data tables audited, and two more instances closed before anyone found them

Row-level security implementation across all tables: 4 business days, €800.

"I didn't even know what to Google. Once someone explained RLS in plain English, I realized I'd been assuming a protection that simply didn't exist." - Thijs Overmars

Which protections are you assuming your app has, without checking?

https://launchstudio.eu/en/blog/acronym-cheat-sheet-security-review

#AINativeFounder #LaunchStudio #Manifera #RowLevelSecurity #AppSecurity
