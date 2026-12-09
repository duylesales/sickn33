CASE FILE: Two confirmations, one chair

SUBJECT: BookaBarber, built by Hannelore De Smet, a founder in Hasselt, with Bolt. A booking platform where independent barbers manage their own appointment calendars. Flawless through weeks of solo testing and a soft launch with a handful of friendly barbers, trying it one at a time.

INCIDENT: Hannelore sent a launch email to her waitlist and traffic arrived all at once. Two customers booked the same 10 AM Saturday slot with the same barber, seconds apart. Both received confirmation emails.

EVIDENCE:
- No logic anywhere in the app to lock a time slot while a booking was being processed.
- Not a rare fluke: a structural gap that any burst of simultaneous traffic would trigger again.
- Never visible in testing, because one person testing alone never clicks at the same second as someone else.

ACTION: Hannelore brought BookaBarber to LaunchStudio before her next promotional push.

REMEDY (6 business days, €1,600):
- Slot-locking at the database level: a slot is reserved the instant a booking begins, and released only if the booking isn't completed.
- A waitlist fallback for slots that fill during the brief locking window.
- The booking calendar's interface left exactly as it was.

STATEMENT: "It worked every single time I tested it myself. I never once thought to test what happens when two people click at the same second, because why would I, testing alone?" - Hannelore De Smet

What happens in your app when two people click at the same second?

https://launchstudio.eu/en/blog/what-a-no-code-ai-tool-cant-do

#AINativeFounder #LaunchStudio #Manifera #NoCodeAI #ConcurrencyBugs
