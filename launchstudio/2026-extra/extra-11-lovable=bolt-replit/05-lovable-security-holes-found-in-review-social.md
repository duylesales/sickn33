Ilse Kramer's app had been sending insurers links to photos anyone could find. Nothing had gone wrong yet.

Ilse built ScheldeScan in Lovable for a network of independent car-damage assessors around Dordrecht. Assessors photograph vehicle damage, the app stores the images with a claim reference, and insurers get a report link.

The review found four separate holes.

Claim pages loaded by reference number with no ownership check. Any assessor could open any other assessor's claims.

Photo uploads accepted any file type, at any size, stored under predictable names in a publicly readable bucket. The images, including registration plates and in several cases visible house numbers, could be retrieved by anyone who guessed an address.

The report link never expired.

And the login form told you whether an email was unknown or the password was wrong.

Seven business days closed all of it. Ownership checks enforced at database level for every claim record. Uploads restricted by type and size, with randomised names and per-account bucket policies. Report links reissued as signed URLs with an expiry. Rate limiting on login and report generation. Uniform login responses.

Five weeks later, ScheldeScan passed its first insurer's supplier security questionnaire, which it had postponed twice because nobody could answer the access-control question. Launch Ready Package: €3,200.

"We had been sending insurers links to photos of their customers' cars that anyone with a browser could have found. Nothing had gone wrong yet. That was luck, not design." - Ilse Kramer

Could someone guess the address of a file in your storage bucket?

https://launchstudio.eu/en/blog/lovable-security-holes-found-in-review

#Cybersecurity #Lovable #VibeCoding #AppSecurity #LaunchStudio #Manifera
