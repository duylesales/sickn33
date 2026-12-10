Paying coaches for cancelled sessions (dramatized, real facts)

ELIN: My fitness coaching marketplace onboarded 60 coaches in its first month.
LAUNCHSTUDIO: Congratulations. What's worrying you?
ELIN: My Stripe dashboard. Coaches are being paid out for sessions clients cancelled.
LAUNCHSTUDIO: Where does your cancellation logic run?
ELIN: In the browser.
LAUNCHSTUDIO: And before a payout fires, does anything check the charge in Stripe?
ELIN: ...No.

Elin built the marketplace with Replit Agent, with AI-generated workout-plan matching on a Supabase backend. She called LaunchStudio before the discrepancy grew big enough to threaten her margins.

LAUNCHSTUDIO: Replit Agent scaffolded payouts to trigger on a database flag alone. No webhook verifies the charge settled, or that it wasn't refunded.
ELIN: So what changes?
LAUNCHSTUDIO: The flow gets rebuilt around a signed Stripe webhook that checks live charge status before any payout fires.
ELIN: And the mismatches I've been hunting by hand?
LAUNCHSTUDIO: A reconciliation job that flags any difference between recorded sessions and actual Stripe events for manual review.

€1,900 with the Launch & Grow Package, completed in 7 business days.

Zero incorrect payouts in the eight weeks after the fix. Instead of auditing her Stripe dashboard by hand every week, Elin now gets an automated reconciliation report.

What does your app check before money leaves your account?

https://launchstudio.eu/en/blog/no-code-mvp-migration-case-study

#LaunchStudio #Manifera #AISaaS #NoCodeMigration #ProductionArchitecture
