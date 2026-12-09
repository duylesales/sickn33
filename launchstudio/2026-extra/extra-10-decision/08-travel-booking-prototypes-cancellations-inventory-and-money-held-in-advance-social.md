Running a booking marketplace? Tick what's true:

☐ Availability check and reservation are two separate database operations
☐ You've only ever tested bookings one user at a time
☐ Nothing stops two people booking the last spot seconds apart
☐ Hosts get paid out immediately on booking
☐ You can't claw back a payout if a customer cancels for free

How many did you tick? Lotte Verhagen's marketplace, Weekendje, ticked all five.

Weekendje sells small-group day experiences around the Netherlands (cooking classes, guided walks, kayak tours) from around forty independent hosts, built initially in Bolt. On a bank-holiday weekend with unusually high traffic, two customers booked the last spot on the same kayak tour within four seconds of each other. Both got confirmations. Both showed up. The host had one spare kayak.

The review fixed it:
✔ A database-level unique constraint on slot-and-timeslot combinations, so a conflicting booking fails immediately and cleanly instead of silently succeeding
✔ A clear "just booked by someone else" message
✔ An instant refund path for the customer who lost the race
✔ Host payouts moved to follow the experience date, not the booking date

Over 900 bookings since, with zero double-bookings, and the payout change ended a recurring clawback dispute with hosts. Launch & Grow Package: live in 16 business days, €5,800 plus €49/month managed monitoring.

"We got lucky that it was a kayak and not a hotel room fully paid six weeks in advance. The fix was two days of database work. Finding out about it from an angry customer was the expensive part." - Lotte Verhagen

What would happen if two people booked your last slot four seconds apart?

https://launchstudio.eu/en/blog/travel-booking-prototypes-cancellations-inventory-and-money-held-in-advance

#TravelTech #Marketplace #StartupFounders #ProductionReady #LaunchStudio #Manifera
