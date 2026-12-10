Twelve places. Fourteen bookings. Two people arrived to a room with no seat.

Marloes Huisman built Ambachtsklas in Lovable, a platform selling places on craft workshops run by independent makers across Utrecht and Amersfoort. Workshops have a fixed capacity, and they sell out.

On a Saturday morning, a popular pottery course was released. Twelve places. Fourteen bookings. The maker refunded the two extra participants, and Marloes lost the relationship.

She read the booking function twenty times. Nothing was wrong with it. It counted existing bookings, compared with capacity, and inserted a row.

But under a burst of simultaneous requests, several counts ran before any insert. The bug wasn't in the code. It was in the timing.

Five business days of work followed. Capacity became an atomic conditional update, so a booking can only be created while remaining places are above zero. A uniqueness constraint stops the same person booking the same workshop twice. Idempotency keys on booking and payment mean a double-tap on a slow connection can't create two bookings. Optimistic versioning protects the workshop record, since makers often edit details while bookings arrive. Users see clear messages when a workshop is full or a record has changed. And a load test simulating fifty simultaneous bookings now runs on every deploy.

Two months later, the same maker ran a sold-out series of six workshops with no overbooking. The load test has failed once, catching a regression introduced while adding a waiting list. €2,500.

"I read that function twenty times looking for the bug. The bug was that two people clicked at the same moment, which is not something you can see in the code." - Marloes Huisman

What stops your app from selling the last place twice?

https://launchstudio.eu/en/blog/two-people-editing-the-same-record

#Concurrency #Database #PostgreSQL #Lovable #LaunchStudio #Manifera
