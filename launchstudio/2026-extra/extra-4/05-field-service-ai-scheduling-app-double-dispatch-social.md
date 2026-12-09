Picture an HVAC technician arriving at a customer's door, only to see a second company van pull up twenty minutes later.

Neither technician knew the other was coming. That happened with MonteurPlanner, a scheduling tool for HVAC technicians built with Cursor by Jorrit Hagen, a founder in Enschede. The core booking flow worked well: customers requested service windows, the system assigned available technicians, and everyone got calendar confirmations automatically.

Here's what happened behind the scenes. An office admin had rescheduled a job by phone, moving it to a different slot for an urgent customer. The job record updated correctly. But the change never wrote back to the technician availability calendar the AI tool had generated. The old slot still showed as open, so the system automatically dispatched a second technician to the same address for what it thought was an unrelated job.

LaunchStudio restructured the scheduling logic:
- every path that touches a technician's calendar (automated booking, admin drag-and-drop, manual phone overrides) now writes through one availability function instead of three loosely connected ones,
- a locking check blocks any second assignment to an already-committed slot, whichever interface triggers it,
- an admin-facing conflict alert fires immediately instead of silently allowing a double-booking.

There hasn't been a single double-dispatch since, across a technician team that has grown from four to nine. Scheduling architecture rebuild, unified availability logic and conflict locking: 9 business days, €1,650.

"I assumed the calendar was the source of truth. It turned out to be more like three different opinions about the truth that happened to agree most of the time." - Jorrit Hagen

How many different paths in your app can change the same calendar?

https://launchstudio.eu/en/blog/field-service-ai-scheduling-app-double-dispatch

#AINativeFounder #LaunchStudio #Manifera #FieldService #AIScheduling
