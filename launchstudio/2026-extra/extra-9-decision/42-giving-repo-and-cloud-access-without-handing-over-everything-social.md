Eight months of moving fast vs scoped access. Routewise, before and after.

Thijs Bakker, a solo founder in Eindhoven, built Routewise with Cursor, a Supabase backend and Stripe subscriptions: a route-planning and proof-of-delivery tool for independent couriers. Before bringing in outside help for security and payment hardening, he ran a credential audit as part of setting up scoped access.

BEFORE ➜ AFTER

A Firebase service account JSON from an abandoned early version, still in git history, key still enabled in IAM eight months later ➜ Firebase key disabled at source
The Supabase service_role key pasted into a Cursor chat and a Discord thread while debugging ➜ Supabase keys rotated
A former freelance designer still holding Write access to the repo ➜ Stale collaborator removed
A 2025 deploy key nobody could account for ➜ Deploy key removed
Broad access by default ➜ Write on a protected main, Developer on a dedicated Supabase org, and a restricted Stripe key limited to Checkout and Customers
No offboarding plan ➜ Offboarding on the final day in eleven minutes, against a written list

None of it was malicious. Every one was a real exposure he would have carried into launch without noticing. Launch Ready package, RLS hardening, webhook verification and credential rotation: live in 9 business days, €2,900.

"None of what I found was malicious. It was just eight months of moving fast, and every one of those credentials was a real exposure I'd have carried into launch without noticing." - Thijs Bakker

Who still holds a key to your repo or database that shouldn't?

https://launchstudio.eu/en/blog/giving-repo-and-cloud-access-without-handing-over-everything

#IndieHacker #SupabaseSecurity #LaunchStudio #Manifera #AICoding #DevSecOps
