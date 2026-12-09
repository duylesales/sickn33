An appointment for January 1, 1970 (dramatized, real facts)

WOUTER: (after a local press mention brings a spike of visitors) Why is there a booking for "SQL Injection Test"? And an appointment on January 1, 1970? And a treatment called "free_session_unlimited"? That's not in my dropdown.

(He brings BeweegBoek to LaunchStudio.)

ENGINEER: None of these came through your form. They were sent straight to the Supabase API, using the public endpoint URL and the anon key visible in the browser's source code.
WOUTER: But my form only shows available times. Treatment is a dropdown. Notes are capped at 500 characters. Everything looked locked down.
ENGINEER: In the browser. The server enforces none of it.
WOUTER: So what changes?
ENGINEER: Server-side validation on every endpoint. Patient names sanitised to strip HTML and script content. Appointment dates within the next 90 days, and only valid available slots. Treatment types checked server-side against your actual service list. Notes sanitised with enforced length.
WOUTER: And other patients' data?
ENGINEER: RLS policies so unauthenticated users can only create bookings for themselves, never view or modify other patients' appointments.

Wouter Prins, a physiotherapy practice owner in Delft, built BeweegBoek with Lovable: a booking app where patients schedule appointments, choose treatments and leave intake notes. Launch Ready Package, server-side validation and RLS policies: live in 4 business days, €1,100. The invalid entries were cleaned out, every request is now validated on the server, and the form looks exactly the same to legitimate users.

"Someone booked an appointment for 1970. That's when I learned that the form saying 'please select a future date' doesn't mean the server enforces it." - Wouter Prins

Which of your form's rules does your server actually enforce?

https://launchstudio.eu/en/blog/lovable-app-needs-server-side-validation

#LaunchStudio #Manifera #ServerSideValidation #VibeCoding #SupabaseSecurity #MVPSecurity #LovableApp
