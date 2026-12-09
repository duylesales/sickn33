Groeiplan, in numbers.

One beautiful frontend
Jasper Wetering, an urban planning consultant in Almere, built Groeiplan with Bolt: an interactive dashboard where small urban farming initiatives plan crop rotations and track yield data. It impressed everyone who saw it.

Two municipal sustainability programmes
Interested in piloting it.

One Firebase collection
The entire backend: no schema validation, and no server-side logic beyond basic reads and writes.

Zero
Conflict resolution. When several users edited the same crop rotation plan at once, their updates silently overwrote each other, in a tool meant for collaborative planning teams.

9 business days, €1,750
LaunchStudio built a proper API layer with optimistic locking for concurrent edits, server-side validation to stop malformed data corrupting yield records, and real-time sync so collaborators see each other's changes instead of overwriting them.

Three planning teams
Working simultaneously in the municipal pilot.

Zero
Data-loss incidents.

One more conversation
A second pilot discussion, with a Flevoland regional sustainability office.

"My frontend looked ready. What I didn't realize was that 'looks ready' and 'survives two people editing the same plan at once' are completely different problems. LaunchStudio solved the second one without changing a pixel of the first." - Jasper Wetering

What happens when two of your users edit the same thing?

https://launchstudio.eu/en/blog/ai-frontend-almere

#AINativeFounder #LaunchStudio #Manifera #Almere #AIFrontend
