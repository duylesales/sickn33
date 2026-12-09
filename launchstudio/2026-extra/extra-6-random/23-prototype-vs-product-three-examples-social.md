CASE FILE: The first version built for real money

SUBJECT: GastVrij, a Bolt-built MVP with eight hosts actively using it, run by Yara Smeets, a founder in Dordrecht.

TRIGGER: Yara realised the app was now handling something neither the weekend prototype nor the MVP was designed for: real payments and real guest data at the same time, across multiple properties. Before opening bookings to the public, she brought in LaunchStudio.

EVIDENCE:
- No row-level security on the booking database.
- Any authenticated host could query another host's guest list and payment history by changing an ID in a request.
- No handling for a card declined mid-booking, which would leave a room marked unavailable with no payment collected.

REMEDY (LaunchStudio, security audit, row-level security implementation and payment webhook hardening, 9 business days, €2,100):
- Row-level security policies scoped to each host's account.
- Proper webhook handling for failed and delayed payments.
- Structured error logging, so Yara sees problems before guests report them.
- The frontend Yara and her hosts were attached to left untouched.

VERDICT: Public bookings opened across all eight properties, with zero data-exposure incidents in the first three months live.

STATEMENT: "The weekend version worked. The Bolt version worked for real people. But this was the first version that would still work if something went wrong - and something always eventually goes wrong." - Yara Smeets

Would your app still work if a payment failed halfway through?

https://launchstudio.eu/en/blog/prototype-vs-product-three-examples

#AINativeFounder #LaunchStudio #Manifera #ProductionReady #AIPrototype
