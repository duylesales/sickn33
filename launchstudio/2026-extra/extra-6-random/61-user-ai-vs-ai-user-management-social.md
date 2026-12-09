Different dashboards, same permissions. GebruikersGrip, step by step.

STEP 1: What looked right
Mees Kolen, a founder in Culemborg, built GebruikersGrip with Cursor: a member portal for local sports clubs. Its "user AI" personalisation worked exactly as advertised. Club admins saw an admin dashboard, members saw a simplified member view, and everything looked correctly role-separated on screen.

STEP 2: The assumption
Mees reasonably assumed that distinction meant the underlying permissions were enforced the same way.

STEP 3: What was actually there
The roles deciding what each account saw lived entirely in the frontend. On the server, any authenticated member could send a request to edit any other member's profile, including payment and billing details. Nothing on the backend checked whether the requesting account owned the record. Inspecting a network request, or editing a form field that wasn't supposed to be editable, was enough.

STEP 4: The flag
A club administrator noticed a member's payment details had changed without that member touching anything.

STEP 5: The rebuild
LaunchStudio engineers rebuilt the authorisation layer to check ownership on the server for every profile and payment update, independent of what the interface displayed, and audited the rest of the portal for the same UI-only pattern. Authorisation audit and server-side permission rebuild: 4 business days, €950.

STEP 6: The result
Server-side ownership checks on every member and payment record, tested specifically against the direct-request bypass that had been open since launch.

"I thought the different dashboards meant the different permissions were real. They were just different screens." - Mees Kolen

Are your user roles enforced on the server, or only on the screen?

https://launchstudio.eu/en/blog/user-ai-vs-ai-user-management

#AINativeFounder #LaunchStudio #Manifera #UserManagement #AccessControl
