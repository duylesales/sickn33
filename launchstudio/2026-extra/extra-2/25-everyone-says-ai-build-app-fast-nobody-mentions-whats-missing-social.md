Two members, one meeting room, two confirmations. WerkPlek, before and after.

Mees Vandenberghe, a former facilities manager in Bruges, built WerkPlek with Cursor: an AI-assisted coworking booking tool where members reserve specific desks and meeting rooms for specific time slots. In a busy week, with popular rooms fully booked most days, two members separately booked the same room for the same slot. Both got a valid confirmation email. Both showed up. Very awkward.

BEFORE ➜ AFTER

Availability check and booking confirmation as two separate, non-atomic steps ➜ Atomic, database-level locking around the booking sequence
A race condition waiting for concurrent demand ➜ A room or desk can never be confirmed to two overlapping requests, however close together they arrive
Risk that grew with success ➜ Booking that holds up in the busiest weeks
The same booking interface ➜ Still the same booking interface

Concurrency-safe booking logic implementation: 7 business days, €2,000.

"It happened during our busiest week, which in hindsight makes complete sense - that's exactly when two people are most likely to want the same room at the same time. I just never would have guessed the risk scaled with our own success." - Mees Vandenberghe

What happens in your app when two people book the last slot at the same moment?

https://launchstudio.eu/en/blog/everyone-says-ai-build-app-fast-nobody-mentions-whats-missing

#IndieHacker #LaunchStudio #Manifera #AISecure #SoftwareEngineering
