Four seconds to run, eleven hours to undo (dramatized, real facts)

CUSTOMER: My upgrade didn't apply. Can you fix my plan?
JOOST: Sure. I'll do it in the database console.
(He writes an update. Runs it. It completes.)
JOOST: ...Where's the condition limiting it to one account?
JOOST: (quietly) Every account in the system now has the same plan.

Joost Nieuwenhuis runs Wachtlijst, a waiting-list tool for veterinary practices, built in Cursor and launched without internal tooling. Eight weeks in, support was still done straight in the database.

JOOST: There's a backup from six hours ago.
JOOST: Restoring it wipes a morning of customer work. No.

(Eleven hours later: each account's correct plan rebuilt from payment provider records, checked against invoices, corrected one at a time. Two customers billed wrongly in the meantime, refunded, apologised to.)

The fix afterwards:
- a minimal admin panel for the six standard operations, every action routed through the product's own logic,
- full audit logging,
- a support role limited to read access plus password resets,
- direct database access only for genuine emergencies, under a written procedure that requires a fresh backup first.

Admin panel and access controls: 4 business days.

"It took four seconds to run and eleven hours to undo. I had been telling myself for two months that building the admin panel could wait." - Joost Nieuwenhuis

Are you still doing customer support straight in the database console?

https://launchstudio.eu/en/blog/the-admin-panel-you-need-and-the-one-you-dont

#SaaS #AdminTools #IndieHacker #FounderLife #LaunchStudio #Manifera
