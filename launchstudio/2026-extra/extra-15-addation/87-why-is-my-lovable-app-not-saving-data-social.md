Urenbriefje said "Saved". It wasn't. Here's the before and after.

Ruben Smeets built Urenbriefje with Lovable and Supabase: technicians at small installation companies log hours per job on their phones, and the office turns them into invoices. Six companies with around 70 technicians used it daily. Then one customer's month-end invoices came out 140 hours short, while technicians insisted they had logged everything.

BEFORE ➜ AFTER

Technicians invited after a team-access prompt had no membership row, so the insert policy refused every entry ➜ Missing membership rows added, and invitations now create them automatically
The code ignored the error and showed "Saved" anyway ➜ Every save checks the server response, keeps the form contents on failure and shows a clear message
A "travel time" field in the form that didn't exist in the production database ➜ The missing migration applied and staging synchronised with production
Ownership and team columns set by the frontend ➜ Set by database defaults
Phones left open overnight sent early-morning entries as anonymous users ➜ Fixed session refresh: expired sessions ask the technician to log in again without losing the entry
Failures nobody could see ➜ Failed writes reported to error monitoring
140 hours missing ➜ Most entries reconstructed from API logs, for the customer to review

The result: the next month's invoices matched the technicians' records. Failed saves now show up in monitoring within minutes, and Ruben was alerted twice in the following quarter to problems fixed before any customer noticed.

6 business days. €2,200.

"The worst part wasn't the bug. It was that my app told people everything was fine." - Ruben Smeets

Does your app check the server's answer before it says "Saved"?

https://launchstudio.eu/en/blog/why-is-my-lovable-app-not-saving-data

#Lovable #Supabase #RowLevelSecurity #FieldService #AIFounder #LaunchStudio #Manifera
