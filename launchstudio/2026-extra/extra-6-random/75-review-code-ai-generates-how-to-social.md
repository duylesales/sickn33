ReviewFlow, a cent at a time, in numbers.

0 diffs read
Nick Dekkers, a founder in Papendrecht, built ReviewFlow with Cursor: an internal QA checklist tool. His habit, formed early and never questioned, was to merge every AI-generated function the moment it compiled. If the app ran and the feature looked right, it shipped.

1 payment-calculation function
Where the habit caught up with him. The generated fee calculation used integer division at one step where decimal precision was needed.

1 cent
Silently rounded down on every transaction.

0 failed tests, 0 errors
The app behaved exactly as expected in every demo and click-through. A one-cent discrepancy per transaction is invisible to a human eyeballing a result.

Weeks later
Nick's accountant, reconciling the books, found the totals didn't balance and traced the gap back to the calculation function.

1 bug pattern, rarely just once
So LaunchStudio fixed the immediate rounding bug, then reviewed the rest of ReviewFlow's financial logic for the same class of silent truncation errors:
- integer division replaced with decimal-safe arithmetic across every money-handling function,
- targeted tests added for rounding direction and precision.

3 business days, €700
Rounding fix and financial logic audit. Transaction totals now reconcile exactly, verified against Nick's actual accounting records.

"A cent doesn't sound like a real bug until an accountant is on the phone asking where it went." - Nick Dekkers

Who reads the diff before AI-generated money logic ships?

https://launchstudio.eu/en/blog/review-code-ai-generates-how-to

#AINativeFounder #LaunchStudio #Manifera #CodeReview #AICodingTools
