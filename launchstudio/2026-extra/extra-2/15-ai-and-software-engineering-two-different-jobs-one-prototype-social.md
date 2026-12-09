Change one digit in the URL, see another client's invoice. BouwBoard, before and after.

Milan de Wit, a former construction site manager in Leeuwarden, built BouwBoard with Cursor: an AI-assisted construction project management tool with a client-facing invoice history page, identified by a simple sequential invoice number in the URL. A subcontractor viewing his own invoice changed that number by one digit, out of idle curiosity, and saw a completely different client's invoice, billing rate and project details included.

BEFORE ➜ AFTER

The invoice endpoint fetched by ID alone ➜ Explicit ownership verification on the invoice endpoint
No check that the requester owned the invoice ➜ Requests for someone else's invoice rejected
One reported endpoint ➜ Every similar per-user resource in BouwBoard audited for the same pattern
A gap found by luck ➜ Closed across the entire application

IDOR audit and ownership verification across resource endpoints: 7 business days, €2,000.

"He told me about it almost apologetically, like he felt bad for stumbling onto it. I was just relieved it was someone honest who mentioned it instead of staying quiet." - Milan de Wit

If a user changed one digit in your URLs, what would they see?

https://launchstudio.eu/en/blog/ai-and-software-engineering-two-different-jobs-one-prototype

#IndieHacker #LaunchStudio #Manifera #AISecure #SoftwareEngineering
