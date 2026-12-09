How to tell which developer actually read your code, step by step.

STEP 1: The app
Sanne Bakkers, a former physiotherapy clinic manager in Utrecht, built RehabTrack with Bolt: an app where clinics assign home exercise programmes to patients.

STEP 2: The interviews
She spoke to three developers over two weeks, having sent each the repository four days in advance.

STEP 3: Two rebuild pitches
Two opened the call by recommending a full rebuild. Neither had opened the repository.

STEP 4: The one who named the file
The third traced her patient-invite flow out loud, named the route file it lived in, and pointed out that the invite link contained the patient's internal ID in plain text. Change one digit in the URL and a different patient's exercise plan loaded. Sanne hadn't known. It was exactly the kind of thing she had feared and couldn't check.

STEP 5: The benchmark question
She used that finding with every developer she spoke to afterwards, including the team she eventually hired: "There's a broken access check on the invite route - what would you do about it?" The difference between answers was immediately obvious.

STEP 6: The fix
Invite links moved to signed, expiring tokens, and clinic-level data separation rebuilt server-side, with the original Bolt frontend untouched. Nine working days, €2,400 fixed.

"I stopped trying to work out who was the better developer. I just started asking all of them the same question about my own broken link, and the difference between the answers was immediately obvious." - Sanne Bakkers

What specific question about your own app could you ask every candidate?

https://launchstudio.eu/en/blog/how-to-tell-if-a-developer-understands-ai-generated-code

#AIFounder #NoCode #LaunchStudio #Manifera #HiringADeveloper #AICoding
