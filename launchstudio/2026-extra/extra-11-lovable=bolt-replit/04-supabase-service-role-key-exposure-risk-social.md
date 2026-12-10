Three midnight lines of code vs a build that refuses admin keys. Factuurly, before and after.

Thomas de Wit built Factuurly, a lightweight invoicing tool for Dutch freelancers, largely in Cursor with a Supabase backend. At about 180 paying users he asked for a pre-scaling review, mainly for database performance advice. Performance was fine.

BEFORE ➜ AFTER

A client-side dashboard widget using the service role key, added months earlier to make a permissions error go away ➜ The widget rebuilt as an Edge Function that verifies the caller's session and aggregates only their own data
All 180 users served a key with full read and write access to other freelancers' client names, addresses and unpaid invoice amounts ➜ Key rotated immediately
The key in repository history, which had briefly been public ➜ Git history cleaned, secrets moved into managed storage
Missing access policies ➜ Row level security written and tested across all invoice tables
Nothing to stop it happening again ➜ A test that fails the build if a service_role token appears in any client bundle
Guessing about notification duties ➜ Legal advice taken, because logs couldn't tell legitimate server calls from possible misuse

No evidence of misuse was found. The exposure was closed inside a week, and the build check has since caught one more attempt to reintroduce a privileged key during a feature sprint. Security remediation: €1,900, completed in 5 business days.

"It was three lines of code I wrote at midnight to make a red error go away. It sat in production for seven months handing out admin access to everyone who loaded my dashboard." - Thomas de Wit

Is any privileged key reachable from your app's browser code?

https://launchstudio.eu/en/blog/supabase-service-role-key-exposure-risk

#Supabase #Security #VibeCoding #DevOps #LaunchStudio #Manifera
