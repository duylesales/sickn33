CASE FILE: The auth provider that didn't need replacing

SUBJECT: Femke, founder of an employee wellness platform built with Lovable on Supabase.

PLAN: Sign a Clerk contract, quoted at roughly €400 a month at her expected user count, on the assumption that her AI-generated auth was too risky to trust.

CONCERN: AI-generated authentication she didn't fully understand, protecting the data of every employee on the platform.

DECISION: Before committing, she asked LaunchStudio to audit the existing implementation instead of migrating straight away.

FINDINGS: The problem wasn't the provider. It was configuration.
- Session tokens with no expiry set.
- Several Row Level Security policies not correctly scoped to auth.uid().
- Google OAuth callbacks not verifying the token signature.

REMEDY (€1,300, Launch Ready Package, audited and hardened in 6 business days):
- Each issue fixed directly inside the existing Supabase Auth setup.
- No provider migration.

OUTCOME:
- A follow-up security review returned zero findings.
- The recurring Clerk subscription avoided entirely.
- Monthly infrastructure spend unchanged.
- An auth setup she now understands, instead of one she was planning to replace out of fear.

Before you pay to replace your auth, has anyone checked how it's configured?

https://launchstudio.eu/en/blog/custom-auth-vs-auth0-clerk-decision

#LaunchStudio #Manifera #AISaaS #Authentication #BuildVsBuy
