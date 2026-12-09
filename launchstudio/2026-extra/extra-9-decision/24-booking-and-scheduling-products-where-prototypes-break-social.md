The newsletter that broke three Tuesdays (dramatized, real facts)

PRACTICE OWNER, MONDAY EVENING: Sending our "book your autumn appointments" newsletter to 2,400 patients.

TUESDAY MORNING.

PRACTICE OWNER: Nienke, four slots are booked twice. Two patients turned up at 10:00 for a 09:00 appointment they booked from Spain. And one practitioner's Google Calendar stopped syncing three weeks ago. Nobody told us.

(Nienke brings PlanFysio to LaunchStudio.)

ENGINEER: Three causes, found in an afternoon. Availability is checked in application code and then written with no database constraint, so two simultaneous requests both succeed.
NIENKE: The Spain bookings?
ENGINEER: Times stored as plain text without a zone. Anything booked outside the Netherlands displays in the browser's local time.
NIENKE: And the calendar?
ENGINEER: Only the initial access token is stored. Every practitioner's sync expires about a month after they connect.
NIENKE: What changes?
ENGINEER: A unique constraint on practitioner and slot, with a graceful "just taken" message. Timestamps in UTC with an explicit zone, recurrence stored as rules. Refresh tokens with automatic subscription renewal. And a nightly job reconciling each practitioner's calendar against PlanFysio.

Nienke Bosman, a founder in Nijmegen, built PlanFysio with Lovable: a booking product for independent physiotherapists, working beautifully for six pilot practices. Fixed price €2,700, live in 8 business days. Zero double bookings in the following four months, including two newsletter sends larger than the one that caused the incident.

"I genuinely thought I'd built the hard part. What I'd built was a very convincing picture of a booking system. The difference showed up the first time 200 people used it in the same ten minutes." - Nienke Bosman

What happens when two people book the same slot in the same second?

https://launchstudio.eu/en/blog/booking-and-scheduling-products-where-prototypes-break

#BookingApp #AIFounder #LaunchStudio #Manifera #ProductionReady #NoCode
