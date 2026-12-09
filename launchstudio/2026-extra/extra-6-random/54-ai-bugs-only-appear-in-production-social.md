CASE FILE: The bug that only existed with two crews working at once

SUBJECT: BouwKoppel, a construction project synchronisation tool built with v0 by Bart Hoekstra, a founder in Wormerveer.

BACKGROUND: Every bug Bart found and fixed during his own testing was a single-user issue: a display glitch, an incorrect calculation, a form that didn't validate properly. He tested carefully and repeatedly. Working alone, by every measure available to him, the app was solid.

EVIDENCE:
- Once real crews used BouwKoppel simultaneously, race conditions appeared in shared project updates.
- Two crew members updating the same project status or task list at nearly the same moment could make one update silently overwrite the other.
- Or leave the record in an inconsistent state neither user intended.
- No amount of solo testing could produce this. It required two real, independent actors acting on the same data in the same narrow window.

REMEDY (LaunchStudio, concurrency audit, transaction locking and simulated multi-user test suite, 6 business days, €1,400):
- Shared-update logic rebuilt with database-level transaction locks, so simultaneous edits resolve safely and predictably.
- Automated concurrency tests that deliberately simulate multiple crews updating the same record at once.

VERDICT: BouwKoppel now handles simultaneous updates from multiple crews without data loss or inconsistent state, verified under conditions that intentionally recreate the original race condition.

STATEMENT: "I'd tested this app more than any single piece of software I've ever built. It never occurred to me that the bugs I couldn't find weren't about how hard I looked - they just didn't exist yet with only one of me using it." - Bart Hoekstra

Has your app ever been tested with two people editing the same record at once?

https://launchstudio.eu/en/blog/ai-bugs-only-appear-in-production

#AINativeFounder #LaunchStudio #Manifera #RaceConditions #ConcurrencyTesting
