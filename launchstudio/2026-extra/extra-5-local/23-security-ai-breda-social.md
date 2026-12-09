CASE FILE: The guest list behind a reservation ID

SUBJECT: TableTuned, built by Elise van Dongen with Cursor in about ten days of focused building. Reservations and staff scheduling for independent restaurants around Breda's Ginnekenmarkt district. Within a month, six restaurants were using it.

INCIDENT: A seventh restaurant's manager, evaluating the tool, changed a reservation ID in the URL out of curiosity. He saw another restaurant's full guest list, phone numbers included. He reported it instead of exploiting it.

EVIDENCE:
- The exposure had been live the entire month.
- Cause: a missing row-level security policy on the reservations table, a default Supabase setup never locked down to restaurant-specific access.
- No rate limiting on the public booking endpoint.
- Stripe keys in client-side code.

REMEDY (LaunchStudio, 5 business days, €1,300):
- Proper tenant isolation.
- Rate limiting on the public booking endpoint.
- Stripe keys moved into a secured backend function.

VERDICT: TableTuned relaunched with verified tenant isolation. Elise now leads with her security audit in sales conversations with new restaurants, instead of hoping the topic doesn't come up.

STATEMENT: "The scariest part wasn't the bug. It was realizing I had no way of finding it myself. Now I know exactly what was fixed and why." - Elise van Dongen

Who would find the gap in your app first: you, or a curious user?

https://launchstudio.eu/en/blog/23-security-ai-breda

#AINativeFounder #LaunchStudio #Manifera #SecurityAudit #Breda
