CASE FILE: A fake payment that almost worked

SUBJECT: RailDock, built by Femke Bosman with v0 over roughly three weeks of evenings. A freight scheduling and carrier-matching platform for transport companies around Meppel. It connects local carriers with shippers and takes booking deposits through Stripe.

FINDING (pre-launch review by LaunchStudio): The webhook endpoint that marked a booking as "paid" never verified that incoming requests actually came from Stripe.

EXPLOIT PATH: Anyone who knew or guessed the endpoint URL could send a fake "payment succeeded" event and get a booking marked paid without transferring any money. In other words, book freight for free.

SECONDARY FINDING: Role-based access, with carriers seeing only their bookings and shippers only theirs, needed to be confirmed on the backend, not just hidden in the UI.

WHY IT WAS MISSED: Both flows worked flawlessly in Femke's own testing.

REMEDY (4 business days, €1,050):
- Signature verification on every incoming webhook request.
- A backend pass confirming role-based access is enforced server-side.

VERDICT: RailDock launched with verified payment handling and correctly isolated carrier data.

STATEMENT: "I tested my checkout flow probably fifty times and it always worked. It never occurred to me that 'always works for me' and 'can't be faked by someone else' are two completely different things." - Femke Bosman

Does your app check who is really sending a "payment succeeded" message?

https://launchstudio.eu/en/blog/ai-vulnerabilities-meppel

#AINativeFounder #LaunchStudio #Manifera #AIVulnerabilities #Meppel
