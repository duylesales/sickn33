💆 BEFORE ➜ AFTER: Saturday at a massage studio

Eva Hendriks built Behandelagenda with Lovable and Supabase: online booking for wellness studios and massage practices, with treatments of different lengths, therapists with their own schedules and iDEAL payment at booking. Studios liked it, until Saturdays brought two clients booked with the same therapist at overlapping times, sometimes three or four times a weekend.

BEFORE: availability checked in the browser, then a booking inserted directly
AFTER: a database function creates bookings, and Row Level Security blocks direct inserts

BEFORE: only start times compared, so a 60-minute booking at 10:00 and a 90-minute one at 10:30 both went through
AFTER: an exclusion constraint on therapist and time range, with a configurable buffer. Overlaps are impossible at database level

BEFORE: during the one to two minutes of iDEAL payment, the slot looked free to others
AFTER: a "held" state for ten minutes, confirmed by the Mollie webhook, released by a scheduled job, with automatic refunds for rare late payments

BEFORE: a double click on pay could create two bookings and two payments
AFTER: client-generated IDs on every booking request

BEFORE: slots around the end of October appeared twice because of daylight saving
AFTER: slots generated in each studio's time zone, with daylight saving tests

BEFORE: a failed booking was a dead end
AFTER: it shows the next available times

LaunchStudio, 10 business days, €3,600.

Three months later: around 7,800 bookings, zero double bookings. Fifty simultaneous requests for one slot consistently produce exactly one booking.

"My studios were apologising to clients every Saturday. Now the database simply refuses the second booking, and nobody has to apologise." - Eva Hendriks

Can your booking app survive a busy Saturday?

https://launchstudio.eu/en/blog/preventing-double-bookings-in-a-booking-app

#BookingApp #Supabase #Postgres #Wellness #AIFounder #LaunchStudio #Manifera
