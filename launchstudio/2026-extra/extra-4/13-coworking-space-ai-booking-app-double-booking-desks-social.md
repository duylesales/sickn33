CASE FILE: One desk, two members, one Tuesday morning

SUBJECT: DeskDeel, a coworking hot-desk booking app built with Bolt by Niels Verbeek, a founder in Nijmegen.

INCIDENT: Two paying members both booked desk 14 for the same Tuesday, one for the morning slot and one for a full day. Both bookings were confirmed with no conflict warning. They arrived within twenty minutes of each other and found the same desk assigned to both, in front of other members in the shared space.

EVIDENCE:
- Meeting room bookings were handled correctly, blocking any overlap on the same room.
- Hot-desk bookings used a similar-looking but functionally different check.
- That check compared only full booking dates, not the half-day time ranges the space actually sold.

REMEDY (LaunchStudio, the same week, 4 business days, €720):
- Desk availability rebuilt to treat every booking as a time range on a continuous per-desk timeline.
- Database-level locking so two near-simultaneous bookings can't both succeed.
- The fix extended to every booking type the space sells, not just full-day and meeting-room bookings.

VERDICT: Several thousand overlapping-schedule bookings since, with no repeat conflict. Niels now advertises real-time availability accuracy to prospective coworking clients.

STATEMENT: "I genuinely thought double-booking was double-booking - I didn't realize rooms and desks needed completely different logic underneath. That one gap could have cost us a coworking space's trust in the first month." - Niels Verbeek

Does every booking type you sell use the right overlap logic?

https://launchstudio.eu/en/blog/coworking-space-ai-booking-app-double-booking-desks

#AINativeFounder #LaunchStudio #Manifera #Coworking #PropTech
