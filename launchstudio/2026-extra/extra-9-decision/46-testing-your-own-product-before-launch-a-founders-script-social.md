Nadia el Amrani nearly skipped her own test. The security work had already been signed off.

Nadia, a former lettings agent in Rotterdam, built Huurhelder with Lovable: a rent tracking and maintenance-request tool for small private landlords. Before launch, she ran a founder test pass on staging with two accounts. She expected it to be a formality.

Tests one to four passed.

Test five passed too, on every normal screen. Logged in as landlord B, pasting landlord A's tenant URL returned a clean "not authorised" page.

Then she tried the monthly statement PDF. A feature she used constantly, generating a downloadable file at its own address.

Landlord B downloaded landlord A's statement. Tenant names, addresses and payment histories, all intact.

The PDF generator ran server-side through an endpoint the new access rules had never covered. It predated them, and lived in a different part of the codebase.

It was fixed in half a day. The same review found two export endpoints with the same weakness. All three were closed, and Huurhelder launched four days later. Launch Ready package, access control, Mollie payments and export endpoint hardening: live in 11 business days, €2,650.

A professional had checked the app. Nobody had checked the PDF, because nobody but Nadia downloads one every month.

"I nearly skipped the test because a professional had already signed the work off. He'd checked the app. Nobody had checked the PDF, because nobody except me actually downloads those every month." - Nadia el Amrani

Which file downloads in your app have never been tested with a second account?

https://launchstudio.eu/en/blog/testing-your-own-product-before-launch-a-founders-script

#AINativeFounder #QATesting #LaunchStudio #Manifera #GDPR #FounderLife
