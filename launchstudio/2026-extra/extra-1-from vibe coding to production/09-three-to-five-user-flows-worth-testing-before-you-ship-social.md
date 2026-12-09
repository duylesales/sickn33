ReserveerVlot, in numbers.

Two weeks
Of manual testing by Sem Kramer, a former hospitality manager in Emmen, on ReserveerVlot: an AI tool built with Bolt that manages table reservations and automated waitlist messages for small independent restaurants. He tried to test every feature equally. The list of things to check never shrank, and he never felt confident.

Three flows
That LaunchStudio identified as the ones that genuinely mattered for launch risk:
- Reservation booking: a double booking upsets a restaurant's real customers, in person, in front of other diners.
- Waitlist notifications: a failure means a missed table turn and lost revenue for that service.
- The restaurant owner's subscription payment.

Zero
Times Sem's manual testing had tried two customers booking the same table at the same moment. Testing alone, one step at a time, can't reproduce that timing.

One real bug
Found immediately by the concurrent-booking test. Both simultaneous bookings succeeded, because checking availability and writing the booking were two separate, unsynchronised steps.

6 business days, €1,600
Thorough, adversarial automated test coverage for the three critical flows, with the bug fixed before ReserveerVlot's first restaurant client ever saw a real double booking.

"I was trying to test everything and felt like I was getting nowhere. Focusing on three specific things instead of all of them is what actually found the bug that would have embarrassed me in front of a real restaurant." - Sem Kramer

Which three flows would hurt your customers most if they broke?

https://launchstudio.eu/en/blog/three-to-five-user-flows-worth-testing-before-you-ship

#TestingMatters #IndieHacker #LaunchStudio #Manifera #QA #VibeCoding
