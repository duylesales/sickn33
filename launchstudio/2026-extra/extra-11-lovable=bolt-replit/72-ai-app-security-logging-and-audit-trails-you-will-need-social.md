A letter to the founder whose app stores only the current state

Dear founder,

One day someone will ask who changed something. Make sure your app can answer.

Lotte Wijnands built Dienstrooster with Lovable, shift scheduling for three residential care organisations around Assen: about 280 care workers across eleven locations.

A team leader complained:
- shifts changed without notice,
- staff arriving for shifts that no longer existed,
- one weekend, a location left with one qualified person instead of three,
- at least nine weeks of it.

The organisation wanted to know who had made the changes. The app stored the roster's current state and nothing else. No history, no change log, no login log. The only evidence was in people's memories and a WhatsApp group.

Seven business days of work:
- an append-only audit table recording actor, timestamp, origin and before-and-after values for every roster change, written in the same transaction and not writable by the app's ordinary account,
- security events logged: logins, failed logins, role changes, bulk operations,
- an error tracker, which immediately revealed a shift-notification job failing for six weeks, explaining much of the "no notice" complaint,
- alerts on error spikes and on the notification job not running,
- retention per category, with audit access limited to organisation administrators,
- a change history in the interface, so team leaders can see who altered a shift.

The original nine weeks couldn't be reconstructed, and the organisations were told so plainly. Two later disputes were settled in minutes from the history, which became the feature team leaders mention most. €3,600.

"They asked who changed the roster and the honest answer was that my application had no idea. Not that it was hard to find out - it had never recorded it." - Lotte Wijnands

Record it from the start,
The LaunchStudio team

P.S. If a customer asked who changed a record last Tuesday, could you tell them?

https://launchstudio.eu/en/blog/ai-app-security-logging-and-audit-trails-you-will-need

#AppSecurity #AuditTrail #Lovable #CareTech #LaunchStudio #Manifera
