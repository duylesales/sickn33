"Fix the crash." (dramatized, real facts)

BRAM: Here's the stack trace. A null-reference error crashes the app on one request type. Fix it.
CURSOR: Done. I've wrapped the failing function in a try/catch block.
BRAM: (tests) No error. Shipping it.

Weeks later.

PROPERTY MANAGER: Requests in one category just aren't going through. No error. Nothing.
BRAM: But the crash is fixed...

(Bram brings HerstelBot to LaunchStudio.)

ENGINEER: The crash is hidden, not fixed. The underlying value is still null. The try/catch means the function now fails quietly instead of loudly. For a subset of maintenance requests, it silently does nothing and returns what looks like a normal empty state.
BRAM: No crash, no log, no signal.
ENGINEER: Exactly. So we remove the broad exception handler and follow the null back to where it starts. Here: a missing field in an upstream data transformation. We fix that source, not its effect.
BRAM: And next time?
ENGINEER: Structured logging around that data path, so any future null value surfaces immediately instead of vanishing.

Bram Groenewold, a founder in Woerden, built HerstelBot with Cursor: a small maintenance-request app for property managers. Root-cause trace and logging fix: 3 business days, €650. HerstelBot now processes every request category correctly, with logging that would have caught the original bug within minutes instead of weeks.

"The scariest bugs aren't the ones that crash loudly. They're the ones the AI quietly taught to stop crashing." - Bram Groenewold

When your AI tool "fixes" a crash, do you check whether it fixed the cause?

https://launchstudio.eu/en/blog/ai-that-fixes-code-hide-not-fix

#AINativeFounder #LaunchStudio #Manifera #AICodeReview #BugFixing
