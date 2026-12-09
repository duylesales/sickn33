CivicDesk and the lost status update (dramatized, real facts)

MUNICIPAL STAFF MEMBER: I updated this citizen request this morning. My change is gone.
COLLEAGUE: I updated it too. Around the same time.
MUNICIPAL STAFF MEMBER: Then which one counts? And where's the record of mine?
COLLEAGUE: There isn't one.

That happened during a pilot with a small Noord-Brabant gemeente. Thijs Verhoeven, a solo technical founder in Den Bosch, had built CivicDesk with v0 over roughly three weeks: citizen-request tracking for small municipalities.

THIJS: I'm a developer. I read the backend v0 generated. It looked fine.
ENGINEER: It is fine, for one user at a time. When two staff members write to the same request at once, one update silently overwrites the other. No conflict warning, no audit trail.
THIJS: For government-adjacent software, that's disqualifying.
ENGINEER: Agreed. We'll add optimistic locking on request records, an audit log tracking every field change with a timestamp and user ID, and the database-level constraints v0's schema left out.
THIJS: How long?
ENGINEER: 7 business days. €1,600.

Epilogue: CivicDesk passed its next municipal procurement review, and the audit trail was specifically cited as meeting their record-keeping requirement.

"I could read the code v0 gave me. What I couldn't see was what it hadn't accounted for. That's a different skill, and LaunchStudio had it." - Thijs Verhoeven

What happens in your app when two people save the same record at once?

https://launchstudio.eu/en/blog/24-software-ai-den-bosch

#AINativeFounder #LaunchStudio #Manifera #SoftwareArchitecture #DenBosch
