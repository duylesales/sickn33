KlantWacht: secure by every checkbox she knew, step by step.

STEP 1: The homework
Mila Verstappen, a founder in Arnhem, built KlantWacht with Lovable: a queue management SaaS for small service businesses. HTTPS everywhere. A proper login screen. Hashed passwords. By every definition she'd been taught, it was secure, and she launched to her first pilot customers with confidence.

STEP 2: The unchecked part
Nothing in the build process flagged what happened after login. Any customer account could query any other customer's queue data just by changing an ID in the request. The frontend only showed your own queue by default, but the backend would hand over anyone's if asked directly. Not a sophisticated attack. A missing "if" statement.

STEP 3: The discovery
A pilot customer, poking around out of curiosity, spotted another business's live queue in a network request.

STEP 4: The fix
LaunchStudio added server-side authorisation checks on every data endpoint, tying each request to the authenticated account's own records at the database level instead of trusting the frontend to hide things. The rest of the schema was audited for the same missing pattern.

STEP 5: The proof
KlantWacht now enforces ownership checks on every query, verified by automated tests that attempt exactly the cross-account access that used to work. Authorisation audit and fix across all endpoints: 4 business days, €950.

"I thought I'd done everything right because I'd checked the boxes I knew about. I didn't know there were boxes I hadn't heard of." - Mila Verstappen

Which security boxes haven't you heard of yet?

https://launchstudio.eu/en/blog/security-means-different-things

#AINativeFounder #LaunchStudio #Manifera #AppSecurity #Authorization
