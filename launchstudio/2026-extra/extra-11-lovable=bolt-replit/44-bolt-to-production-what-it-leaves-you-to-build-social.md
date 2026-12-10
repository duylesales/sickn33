CASE FILE: The Bolt prototype with the memory of a goldfish

SUBJECT: Tafelvrij, a reservation tool for a group of four restaurants in Maastricht, built in Bolt by Rens Kuiper. Clean, fast on a phone, instantly understood by the owners.

SYMPTOM: Every evening, when the host closed the front-desk laptop, the next morning's bookings were gone. Reservations were stored in the browser. Rens had tested within one session, never across two.

FURTHER EVIDENCE (found in an afternoon):
- No hosting beyond a development URL.
- No concept of accounts, so once a real database existed, all four restaurants would see every reservation.
- Deposit payment opened a checkout page and did nothing afterwards.
- No server-side validation: a booking for minus two people was accepted cheerfully.

REMEDY (completed in 9 business days, €3,900):
- A real data model, with reservations belonging to a restaurant and access rules enforcing it.
- Accounts and roles for staff per location.
- Deployment onto the group's own domain, with staging and rollback.
- Deposits completed through verified webhooks, with entitlement following payment state.
- Server-side validation.
- Backups with a tested restore, and error tracking.
- The Bolt frontend changed only where it needed to call the new backend.

VERDICT: All four restaurants ran a full weekend without a lost reservation. The deposit flow, which had never once completed correctly, settled 38 payments in its first fortnight.

STATEMENT: "The app was beautiful and it had the memory of a goldfish. I had spent six weeks polishing something that forgot every booking when I shut the lid." - Rens Kuiper

Have you tested your prototype across two sessions, on two devices?

https://launchstudio.eu/en/blog/bolt-to-production-what-it-leaves-you-to-build

#Bolt #VibeCoding #WebDevelopment #ProductionReady #LaunchStudio #Manifera
