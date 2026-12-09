CoachSlot and the phantom bookings (dramatized, real facts)

GIULIA: I read four separate "best AI coding tools" comparisons before choosing Cursor over Bolt. I have some coding background, I like working in the editor, and the prototype worked well in testing.
ENGINEER: So what made you call?
GIULIA: My calendar. Real customers couldn't book because slots were held. But nobody had paid for them.
ENGINEER: How many?
GIULIA: Eleven, over three weeks, before I noticed.
ENGINEER: Let's trace one. A client starts checkout, and their card is declined.
GIULIA: And then?
ENGINEER: Nothing. The slot stays marked as reserved. No payment collected, no notification to you.
GIULIA: None of the comparisons mentioned that.
ENGINEER: They compare tools. This is about what happens after you pick one. There's one more thing: the booking-cancellation endpoint has no authorisation check.

Giulia Moretti, based in Milan, built CoachSlot with Cursor: booking and payments for independent fitness coaches.

The fix, in 7 business days for €1,650:
- Payment webhook handling rebuilt to properly process declined and failed charges.
- The slot released automatically, with a notification to both coach and client.
- The missing authorisation check added to the booking-cancellation endpoint.

"I ran through every tool comparison I could find before choosing Cursor. Not one of them mentioned that a declined card could quietly break my calendar for weeks before I noticed." - Giulia Moretti

Have you tested what your app does with a declined card?

https://launchstudio.eu/en/blog/best-of-ai-prototyping-tools-and-what-happens

#AINativeFounder #LaunchStudio #Manifera #PaymentIntegration #SaaSFounder
