A streak reset to zero on a new device (dramatized, real facts)

SUBSCRIBER: Fien, I switched from my phone to my tablet last night. TaalStap says I'm brand new. My streak is zero. Weeks of vocabulary, gone.
FIEN: I tested that app constantly.
ENGINEER: On how many devices at once?
FIEN: ...One.
ENGINEER: That's why you never saw it. Cursor generated a local-first progress tracker. On login, the app creates a fresh local progress object before checking whether a server record exists.
FIEN: And then?
ENGINEER: The fresh, empty object is what gets written back.
FIEN: Three more subscribers cancelled recently without saying why.
ENGINEER: Likely the same bug. We restructure login: fetch server state first, merge any unsynced local activity into it, then initialise the UI. Plus a background sync job to keep both in step.
FIEN: I didn't know sync and save were different problems.

Fien Willems built TaalStap, a Dutch-to-English language learning app, with Cursor in a few intense weeks, and early users in her home city of Venlo loved it. LaunchStudio's progress-sync audit, server-authoritative rewrite and multi-device regression testing took 6 business days and cost €1,150. Progress now survives device switches, logouts and reinstalls, and Fien has re-onboarded two of the three subscribers who'd churned.

"I didn't even know 'sync' and 'save' were different problems until my own users started disappearing. LaunchStudio didn't just patch it - they explained exactly why Cursor had built it that way, so I actually understood my own app's architecture for the first time." - Fien Willems

Have you tested your app on two devices with the same account?

https://launchstudio.eu/en/blog/language-learning-ai-app-progress-data-loss

#AINativeFounder #LaunchStudio #Manifera #EdTech #AIApp
