Boekingsbuddy: "the price is just a suggestion" (dramatized, real facts)

ESMÉE: My booking tool for small hair salons works every time. Clients pick a stylist, a service and a time slot, the app calculates the price, and they go to payment.
ENGINEER: Every time you try it from the front end. Let's look at the request the browser sends to the server.
ESMÉE: Okay.
ENGINEER: The price is calculated in the browser and sent as a plain field. The server accepts whatever number arrives. It never recalculates from the service.
ESMÉE: So someone could send any price?
ENGINEER: Yes. And the booking date: the server accepts any date, including outside the salon's opening hours. Availability is only checked visually on the calendar.
ESMÉE: Anything else?
ENGINEER: Add-on services. The frontend limits them to five. Sent directly, the request has no upper bound, so someone could book an absurd number of add-ons at the base calculated rate.
ESMÉE: Nothing about it looks unfinished. The calendar is polished, the emails are on brand.
ENGINEER: That's why it's easy to miss. The gap lives underneath the surface, where a founder testing from the front end never naturally looks.

Esmée Kuiper, a founder in Haarlem, built Boekingsbuddy with Lovable and found LaunchStudio through a comparison thread about launching Lovable apps safely.

The fix, in 5 business days for €1,250:
- The booking endpoint recalculates the price server-side from the salon's actual rate table.
- Server-side availability checks against real operating hours and existing bookings.
- A server-side limit on add-ons per booking.
- Logging that flags any mismatch between a submitted price and the recalculated one.

"I had no idea the price customers saw was basically just a suggestion the server was trusting blindly. Once it was explained to me, it seemed obvious. Before that, I would never have known to ask." - Esmée Kuiper

Does your server recalculate the price, or trust the browser?

https://launchstudio.eu/en/blog/ai-and-security-the-gap-every-founder-discovers-too-late

#AINativeFounder #LaunchStudio #Manifera #InputValidation #AISecurity
