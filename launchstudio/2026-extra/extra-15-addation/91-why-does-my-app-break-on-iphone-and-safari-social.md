Knipklok: "It works on my phone" (dramatized, real facts)

SALON OWNER: Sanne, bookings have dropped. Customers say your app doesn't work.
SANNE: I tested it on my Android phone and my laptop. Everything works.
ENGINEER: Most of your bookings come from a link in each salon's Instagram profile. Have you tried it on an iPhone?
SANNE: No.
ENGINEER: Let's try. Time slots: empty.
SANNE: Why?
ENGINEER: The backend sends times like 2028-03-12 14:30:00, and Safari can't parse that. Now type a phone number.
SANNE: The "Confirm booking" button just disappeared.
ENGINEER: It's in a fixed footer, behind the keyboard. Now open the link from Instagram and sign in with Google.
SANNE: It failed.
ENGINEER: Instagram's in-app browser. And after paying the deposit, the receipt opens in a new tab after the payment call returns, so it's blocked as a pop-up.
SANNE: So every iPhone customer from Instagram hit all of that.

Sanne Bakker built Knipklok with Bolt and Supabase: customers pick a stylist and time slot at a hair salon and pay a deposit. Twelve salons signed up after a pilot.

The fix, from LaunchStudio, in 6 business days for €2,100:
- ISO timestamps with timezones from the API, and a date library instead of manual parsing.
- A booking form with the confirm button in the flow above the keyboard, dynamic viewport units and 16px inputs to prevent zoom.
- Guest booking with email and a one-time code, and "Open in Safari" offered for Google sign-in inside in-app browsers.
- Server-generated download links for receipts.
- Error monitoring, and a short real-device test checklist for every release.

Epilogue: completed bookings from iPhone users rose from about 40% of attempts to above 90%, matching Android. Within six weeks, bookings across the twelve salons were up by roughly a third compared with the month before.

"Half my customers' customers use iPhones and come from Instagram. I had tested on neither." - Sanne Bakker

Which phone and browser do your users actually use?

https://launchstudio.eu/en/blog/why-does-my-app-break-on-iphone-and-safari

#Safari #iPhone #MobileUX #Bolt #AIFounder #LaunchStudio #Manifera
