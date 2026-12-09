💬 BEFORE ➜ AFTER: a homework chat for teenagers

Marloes Visser built Huiswerkhulp with Lovable and Supabase. Secondary school students chat with volunteer tutors about homework, and a live indicator shows which tutors are online. Two schools in Overijssel piloted it. Then a parent with a technical background took a closer look.

BEFORE: Broadcast on public channels named "chat-" plus the student's first name and a number. Anyone with the app's public key could join.
AFTER: messages stored in a table with Row Level Security for the student, the assigned tutor and school coordinators, then broadcast from the database to private channels named by conversation ID, with participation required.

BEFORE: one public "tutors" presence channel, exposing tutor names and which student each was helping.
AFTER: private presence per school, showing tutors as available without revealing who they help.

BEFORE: a message policy letting any logged-in user read every message, so Postgres Changes delivered all of them to everyone.
AFTER: access limited by RLS.

BEFORE: the chat subscribed on every render without cleanup.
AFTER: proper cleanup, and throttled Broadcast for typing indicators.

BEFORE: messages sent while briefly offline vanished.
AFTER: clients refetch recent messages after reconnecting.

NEW: automated tests confirming students from one school can't join another school's channels.

LaunchStudio, 9 business days, €3,200.

The chat relaunched before the second school term. It now serves six schools and around 900 students. The parent who reported the issue reviewed the fix and joined the volunteer team.

"The chat felt magical in the demo. I hadn't realised that the magic worked just as well for people who were never supposed to see the messages." - Marloes Visser

Using Supabase Realtime?

https://launchstudio.eu/en/blog/realtime-features-in-supabase-chat-presence-and-live-updates

#Supabase #Realtime #EdTech #AppSecurity #AIFounder #LaunchStudio #Manifera
