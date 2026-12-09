Selling tickets with a hard capacity limit? Tick what's true:

☐ Your app has handled smaller shows without a problem
☐ It counts tickets with a simple counter
☐ Nothing stops two simultaneous purchases from both seeing the last tickets as available
☐ There's no short reservation hold during checkout
☐ You've never load-tested the final minutes before a sell-out

How many did you tick? Guus Fransen ticked all five.

Guus built TicketZaal with Bolt: a ticketing app for small venues, launched with a gallery in his home city of Roermond. It handled several smaller shows cleanly. Then a popular touring exhibition opened, with far more simultaneous demand than ever before. In the final minutes, several buyers checked out within seconds of each other. The next morning, TicketZaal had sold six more tickets than the room's physical capacity allowed. All confirmed, all paid. The gallery had to offer later timeslots and refunds, putting the venue partnership at real risk.

What LaunchStudio rebuilt, in 6 business days for €1,200:
✔ Database-level locking: the ticket count is locked for the duration of each purchase, so a simultaneous purchase waits before it can even check availability
✔ A short reservation hold during checkout
✔ Load testing, so actual capacity can never be exceeded, however many people buy at once

TicketZaal has since handled two more high-demand openings, one selling out faster than the exhibition that triggered the bug, with zero overselling.

"I thought I'd built a simple counter. What I'd actually built was a race condition waiting for enough traffic to expose it. LaunchStudio fixed it in a way I never would have known to ask for." - Guus Fransen

What happens when your last tickets get bought at the same second?

https://launchstudio.eu/en/blog/museum-ticketing-ai-app-capacity-overselling

#AINativeFounder #LaunchStudio #Manifera #TicketingTech #AIApp
