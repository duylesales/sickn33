CASE FILE: The marketplace where every tutor could read every contract

SUBJECT: LesMatch, a marketplace pairing private tutors with families around Eindhoven, built in Lovable in three weeks by Joris Nieuwenhuis. It stored contact details, hourly rates and session notes.

SURFACE: Everything worked.

EVIDENCE:
- Four of the eleven tables had row level security disabled, including the one holding booking agreements.
- Two more had a policy letting any authenticated user select any row.
- Anyone could register as a tutor in under a minute.
- So anyone could read every family's address, every competing tutor's rate and every session note ever written.

REMEDY (Launch Ready Package, completed in 6 business days, €2,750):
- Row level security enabled across all tables.
- Policies rewritten so tutors see only their own bookings, and families only their own children's sessions.
- Session notes behind a stricter policy.
- The project migrated from a US region to an EU one, with a verified restore.
- A test suite that logs in as two different users and asserts neither can read the other's rows.

VERDICT: Three weeks later, LesMatch passed a data-protection review from a school partnership in Eindhoven, the blocker on a contract worth more than the engagement cost.

STATEMENT: "I genuinely believed 'the database is connected' meant 'the database is protected'. Nobody tells you those are two different jobs." - Joris Nieuwenhuis

How many of your tables have row level security switched on?

https://launchstudio.eu/en/blog/lovable-supabase-default-project-what-you-get

#Supabase #Lovable #RLS #DataSecurity #LaunchStudio #Manifera
