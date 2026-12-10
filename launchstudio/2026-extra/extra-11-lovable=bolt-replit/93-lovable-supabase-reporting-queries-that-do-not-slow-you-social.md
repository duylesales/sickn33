CASE FILE: Forty minutes down, every first of the month

SUBJECT: Verbruik, energy consumption monitoring for housing portfolios, built with Lovable by Maartje Klaassen. Used by six housing associations and two property managers around Almelo and Hengelo, covering about 11,000 homes with daily meter readings.

SYMPTOM: Fine for eighteen months. Then, on the first working day of each month, unusable for roughly forty minutes. Inspection appointment bookings timed out entirely. Maartje assumed it was hosting.

EVIDENCE:
- The portfolio dashboard, opened by every association on the first, computed nine figures live, each scanning the full readings table: 7.4 million rows, no index on date or association.
- Row level security filtered by association on every row, on unindexed columns, so policy evaluation scanned too.
- A building list fetched a summary per building, one query each: 340 round trips for the largest association.
- The annual export loaded everything into memory and had quietly failed for months for the two largest customers, who were compiling reports by hand.

REMEDY (completed in 9 business days, €4,600):
- Query plans captured for every dashboard element.
- Indexes on association, date and meter identifier, including access policy columns: dashboard from 47 seconds to 4.
- A daily summary table per building and per association, rebuilt nightly and updated as readings arrive: under a second.
- Per-building queries collapsed into one.
- The export moved to a background job, delivered by signed link with an audit record, working for the two largest associations for the first time.
- A separate connection pool for reporting, plus slow-query logging with alerts.

VERDICT: No month-end incident in eleven months. Both associations stopped compiling reports by hand, and one mentioned the export in a contract extension.

STATEMENT: "Every first of the month my product stopped working for forty minutes, and I had assumed it was a hosting problem. It was nine numbers on a dashboard, each reading seven million rows." - Maartje Klaassen

Have you looked at what your busiest dashboard actually reads?

https://launchstudio.eu/en/blog/lovable-supabase-reporting-queries-that-do-not-slow-you

#Supabase #Lovable #Performance #PostgreSQL #LaunchStudio #Manifera
