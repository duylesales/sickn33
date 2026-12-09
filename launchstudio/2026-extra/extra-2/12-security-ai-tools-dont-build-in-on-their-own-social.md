Password myths, from the founder of a security monitoring tool.

Iris van Dongen, a former IT compliance officer in Apeldoorn, built WachtPost with Cursor: an AI-assisted security-alert monitoring dashboard for small businesses, with self-service signup and an admin-assisted onboarding path for less technical clients.

MYTH: If one signup path hashes passwords, they all do.
FACT: Preparing for a client's own vendor security audit of WachtPost, Iris's technical advisor asked how passwords were hashed. Self-service signup was hashed correctly. Accounts created through admin-assisted onboarding, added later in development, stored the client's chosen password directly in plaintext.

MYTH: A security-focused founder won't have security gaps.
FACT: The whole point of WachtPost is telling other businesses about exactly this kind of gap. It was in her own product.

MYTH: Plaintext passwords mean starting over.
FACT: LaunchStudio audited every account-creation path, applied consistent hashing across all of them, and safely migrated the affected plaintext passwords, before the client's audit. Full authentication path audit and password migration: 9 business days, €2,600.

"The whole point of WachtPost is telling other businesses about exactly this kind of gap. Finding it in my own product before a client did was a genuinely humbling moment." - Iris van Dongen

How many different ways can an account be created in your app, and are they all hashed?

https://launchstudio.eu/en/blog/security-ai-tools-dont-build-in-on-their-own

#IndieHacker #LaunchStudio #Manifera #AISecure #VibeCoding
