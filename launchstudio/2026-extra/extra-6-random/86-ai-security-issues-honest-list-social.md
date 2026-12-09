Three invisible gaps in one review. MeldGrip, step by step.

STEP 1: The app
Iris Voorschoten, a founder in Voorschoten, built MeldGrip with Lovable: a facilities-issue reporting tool for property managers. Staff report a broken light or a leaking pipe, managers track resolution. Pilot users were happy. Nothing about day-to-day use suggested a problem, so there had been no security review.

STEP 2: The review
Ahead of a larger rollout, Iris had LaunchStudio review MeldGrip. Three recurring issues turned up at once.

STEP 3: The findings
- The admin route showing all reported issues across buildings was reachable without any check that the visitor was actually a manager.
- The storage bucket holding photos of reported issues, some showing building interiors and unit numbers, was publicly readable.
- The webhook receiving notifications from Iris's SMS provider had no signature verification, so anyone who found its URL could send fake "issue reported" events.

STEP 4: Why nobody saw them
None had caused a visible problem yet. All three stay invisible until someone actively looks for them, or actively exploits them.

STEP 5: The fixes
LaunchStudio engineers:
- locked down the admin route with a proper role check,
- switched the bucket to private, with signed, time-limited access links,
- added signature verification to the SMS webhook handler.
Three-issue remediation: 3 business days, €900.

STEP 6: The rollout
MeldGrip passed its pre-rollout review with all three closed before the wider release.

"None of these would have shown up in normal use. That's exactly what scared me once I understood it." - Iris Voorschoten

Which of these three would normal use never show you?

https://launchstudio.eu/en/blog/ai-security-issues-honest-list

#AINativeFounder #LaunchStudio #Manifera #AppSecurity #SecurityReview
