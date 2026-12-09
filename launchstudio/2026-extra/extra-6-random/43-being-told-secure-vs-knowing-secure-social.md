"Your data is encrypted." (dramatized, real facts)

JULIA: Lovable told me the data is encrypted. So we're good to onboard the clinics?
ENGINEER: Encrypted where?
JULIA: ...Is there more than one where?
ENGINEER: Two. In transit, while it travels between the browser and your server. And at rest, once it sits in the database.
JULIA: And KliniekAfspraak has...
ENGINEER: In transit only. Once patient appointment details reach the database, they sit there unencrypted. Readable by anyone with direct database access: a misconfigured integration, a compromised credential, an overlooked permission setting.
JULIA: For healthcare appointment data.
ENGINEER: Which is why it's not a minor technical footnote.

Julia Mertens, a founder in Renkum, built KliniekAfspraak so a small network of clinics could manage patient appointments without juggling phone calls and paper calendars. She took the encryption sentence, reasonably, as a green light to onboard real clinics and real patient records. LaunchStudio reviewed the project ahead of that onboarding.

The fix:
- encryption at rest implemented across the database,
- access permissions reviewed clinic by clinic,
- a plain-language summary of exactly what was now protected and how.

Encryption-at-rest implementation and access review: 8 business days, €1,100. KliniekAfspraak now protects patient data at both stages, and Julia has a written explanation she can hand to any clinic's IT contact who asks.

"I didn't know there was a difference until someone explained it to me. Now it's the first thing I ask about anything I build." - Julia Mertens

When a tool says "it's secure", do you know exactly which part it means?

https://launchstudio.eu/en/blog/being-told-secure-vs-knowing-secure

#AINativeFounder #LaunchStudio #Manifera #DataSecurity #AISecure
