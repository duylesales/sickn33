Sentry says zero errors. The funnel says otherwise. (dramatized, real facts)

TOMASZ: Sentry's clean. Zero unresolved issues, three weeks straight.
TOMASZ: (opening PostHog) Then why do 34% of trial users stop at "connect your bank account"? It was 12% a month ago.
TOMASZ: I haven't changed any code there.

Tomasz Nowicki runs Ledgerly alone, a lightweight invoicing tool for freelance consultants, built mainly in Cursor.

(Two days of manual testing.)

TOMASZ: Chrome. Works. Again. Works. Every time, on my machine.

The review.

ENGINEER: Try iOS Safari.
TOMASZ: ...The bank-connection widget isn't loading.
ENGINEER: Safari rolled out a cookie-partitioning change. The third-party widget fails, and its own error handling swallows the failure silently.
TOMASZ: So nothing ever reaches Sentry.
ENGINEER: Sentry isn't blind. It was never told to look. We add explicit error capture around the widget's load and callback events, tagged by browser and the same user ID PostHog already uses.

The failure appeared in Sentry immediately and was fixed within a day of being visible. Bank-connection completion recovered from 66% to 91% the following week. Diagnosis and instrumentation fix: 2 days, as part of a small hardening engagement.

"I'd been treating Sentry as proof nothing was wrong. It took cross-referencing the funnel to realize Sentry wasn't blind to the bug - it had just never been told to look." - Tomasz Nowicki

Do you cross-check your error tracker against your funnel?

https://launchstudio.eu/en/blog/error-tracking-vs-product-analytics-you-need-both

#ErrorTracking #ProductAnalytics #IndieHacker #DebuggingTools #LaunchStudio #Manifera
