For fourteen months, every invoice for one customer was wrong by a few hours. The product never showed an error.

Fatima Zahra runs Uurtje, a time-tracking and invoicing tool for consultancies, built in Bolt. Her customers are across the Netherlands, Spain, and one in Dubai.

The complaint came from Dubai. Monthly invoices didn't match the customer's own records, consistently, by a few hours' work. Entries logged late on the last day of a month were showing up in the next month's invoice.

The cause sat in two places. Time entries were stored as timestamps generated in the browser and inserted without conversion, so their meaning depended on where the person was sitting. Monthly totals were then computed against UTC month boundaries.

For a consultant in Dubai, four hours ahead, anything logged after 20:00 on the 31st fell into the next month.

For the Spanish customers, the same defect existed, one hour wide. They'd dismissed it as rounding.

The review found one more. Recurring weekly reminders stored as fixed UTC times had shifted by an hour at the last clock change. Several customers had adjusted their calendars by hand instead of reporting it.

All timestamps are now stored in UTC with the originating timezone kept. Reporting boundaries use each account's configured timezone. Calendar dates use a date type. Recurring schedules carry their timezone and are recomputed per occurrence. And the existing 14 months of entries were corrected through a verified backfill. Date and timezone audit, correction and historical backfill: 4 business days.

"Every invoice we had produced for one customer was wrong by a few hours, for fourteen months, and the product never once showed an error." - Fatima Zahra

Whose time zone decides where your month ends?

https://launchstudio.eu/en/blog/time-zones-and-dates-the-quiet-source-of-wrong-answers

#SaaS #Engineering #IndieHacker #FounderLife #LaunchStudio #Manifera
