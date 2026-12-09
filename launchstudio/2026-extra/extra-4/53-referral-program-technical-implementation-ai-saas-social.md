The referral program that was running on one person (dramatized, real facts)

ANNE-FLEUR: GroeiBoost's referral program is fine. Codes generate correctly. The signup page shows "You were referred by" with the name. There's a credits table in the database.
ENGINEER: And how do credits get applied?
ANNE-FLEUR: Well... I've been adding them by hand. Cross-referencing support emails and my memory of who referred whom.
ENGINEER: How long?
ANNE-FLEUR: Months. Since launch.
ENGINEER: Here's why. The signup handler reads the ref parameter to display it on the form. It never writes it to the new user's account record.
ANNE-FLEUR: So the automation has never worked.
ENGINEER: Not once. We'll capture the referral code server-side so it survives both email signup and Google sign-in, reconstruct the missing referral relationships from signup timestamps and marketing link data where possible, and add a weekly reconciliation job that flags any referral-link signup that wasn't attributed.

Anne-Fleur Timmer, a founder in Oosterhout, built GroeiBoost with Bolt: marketing automation SaaS with a referral program offering account credits to both referrer and new signup. LaunchStudio's referral attribution fix, alternate signup path audit and reconciliation job took 8 business days and cost €1,300. Referrals are now attributed and credited automatically.

"I genuinely thought the referral program was running itself. Finding out I'd been the referral program, by hand, for months, was not a fun afternoon." - Anne-Fleur Timmer

Is your automation actually automated, or are you quietly doing it by hand?

https://launchstudio.eu/en/blog/referral-program-technical-implementation-ai-saas

#AINativeFounder #LaunchStudio #Manifera #SaaSGrowth #ReferralProgram
