An agency almost launched a health app under its own name. Before and after a pre-launch security pass.

Lukas Reindl runs a small digital agency in Vienna. A client brought PatientPing, a physiotherapy appointment tool built in Bolt, and asked his team to take it live and manage it on a retainer. Patients booked appointments, therapists managed calendars, confirmation emails went out automatically. The team's functional test found nothing wrong. Then Lukas sent it through his white-label partnership with LaunchStudio.

BEFORE ➜ AFTER

The scheduling API returned full patient records, with phone numbers, appointment history and internal therapist notes, to any authenticated user ➜ Role-based authorisation: therapists query only their own assigned patients
Internal notes in API responses ➜ Internal notes stripped from anything reaching the frontend
No rate limiting on the booking endpoint, open to fake-booking spam ➜ Rate limiting on the booking flow
A leftover debugging endpoint from Bolt's development process, still reachable, returning a raw dump of the appointments table ➜ Found by deliberately checking for endpoints that shouldn't exist in production
A click-through test as the only check ➜ A security review before every AI-built client project

Why did the functional test miss it? The debug endpoint wasn't linked anywhere in the interface. You only find it if you go looking.

10 business days. €3,900. Delivered white-label, under the agency's brand. The client never knew a specialist partner was involved.

"If I'd launched that as-is under my own name, and a patient's health data leaked, that's not a bug report - that's a legal problem with my agency's name on it. Now I run every AI-built client project through this review before I touch it." - Lukas Reindl

Agencies: what's reachable in your client's app that nobody clicks on?

https://launchstudio.eu/en/blog/where-security-in-ai-generated-code-usually-breaks-down-first

#AINativeFounder #LaunchStudio #Manifera #WhiteLabel #AppSecurity
