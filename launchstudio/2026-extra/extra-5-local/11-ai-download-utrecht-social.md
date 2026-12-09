StudyLoop: from "it loads" to "it's safe", step by step.

STEP ONE: Build and download
Merel Kramer, a Utrecht University graduate, built StudyLoop with Lovable: a note-sharing platform for study groups. She downloaded the code and deployed it to a free hosting tier.

STEP TWO: Share
She shared it with three study groups.

STEP THREE: The accidental discovery
Within a week, a student noticed she could see another user's private notes just by changing a number in the URL. With no row-level security on the database, every note was public to anyone who knew where to look.

STEP FOUR: The diagnosis
Merel sent LaunchStudio the exported Lovable codebase and a description of the issue. Engineers traced it to a missing authorisation check at the database layer. The AI tool had built the queries to fetch notes by ID without verifying the requester owned them, a common gap in AI-generated backends.

STEP FIVE: The fix
In 5 business days, for €900: proper row-level security policies, session-based authorisation checks, and a staging environment so future changes are tested before going live.

STEP SIX: Today
StudyLoop runs securely for over 200 active student users across three Utrecht study programmes, with no unauthorised data access since the fix.

"I thought downloading the code meant I was done. I didn't know 'it works' and 'it's safe' were two completely different questions until a classmate found the hole by accident." - Merel Kramer

Is your app safe, or does it just load?

https://launchstudio.eu/en/blog/ai-download-utrecht

#AINativeFounder #LaunchStudio #Manifera #AIDownload #Utrecht
