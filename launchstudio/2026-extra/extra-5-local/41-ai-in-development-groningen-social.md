StudyStack, Groningen: how one schema change during exam season changed the process.

STAGE ONE: Three weekends
Sander de Boer built StudyStack almost entirely in Lovable over three intense weekends: a platform where university and Hanze students share course notes and exam timetables and sign up for study groups. Polished, and great in demos.

STAGE TWO: Straight to live
Two days before exam period, while hundreds of students were registering for study groups, Sander pushed a database schema change directly to the live environment.

STAGE THREE: Silent corruption
The change silently dropped a foreign key constraint. Duplicate group entries started corrupting the sign-up lists in real time.

STAGE FOUR: A real process
LaunchStudio's engineers set up a staging environment separate from production, added automated checks that block risky schema changes before they go live, and cleaned up the underlying database structure. Sander's Lovable frontend wasn't touched. 4 business days, €650.

STAGE FIVE: The next exam period
Zero downtime, and over 600 concurrent student sign-ups handled without a single data conflict.

"I thought 'AI in development' meant I didn't need a real process. LaunchStudio showed me the process was the missing piece, not the code." - Sander de Boer

Where do your schema changes go first: staging, or straight to your users?

https://launchstudio.eu/en/blog/ai-in-development-groningen

#AINativeFounder #LaunchStudio #Manifera #AIinDevelopment #Groningen
