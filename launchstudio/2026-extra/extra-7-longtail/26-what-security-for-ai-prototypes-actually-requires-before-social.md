PetPals, in numbers.

One box ticked
HTTPS. Wouter Claeys, a founder in Mechelen, built PetPals with Lovable: a local pet-sitting marketplace connecting owners with vetted sitters. He had read enough to know HTTPS mattered and configured it correctly. By his understanding, that was security handled.

Twenty
Pilot users he then opened the app to, with sitters' home addresses and owners' pet care instructions inside.

Zero
Encryption on sensitive profile fields. Home addresses, entry instructions for sitters and emergency contact numbers sat in the database as plain text.

Zero
Rate limiting on the API.

A few hundred requests
What a technically curious pilot user scripted against the public API. It returned far more profile data than intended. The user pointed it out, politely but pointedly.

The same week
When Wouter brought PetPals to LaunchStudio.

4 business days, €990
Sensitive fields encrypted at rest, rate limiting on every public endpoint, and the missing server-side ownership checks on profile and booking data added. The interface didn't change.

"I genuinely thought HTTPS meant I'd handled security. I hadn't even heard of half of what was actually missing until someone showed me." - Wouter Claeys

Is HTTPS the only security box your app ticks?

https://launchstudio.eu/en/blog/what-security-for-ai-prototypes-actually-requires-before

#AINativeFounder #LaunchStudio #Manifera #DataEncryption #AISecurity
