Marnix Wolters added some logging to fix one bug. Then he forgot about it.

Marnix, a former hotel operations manager in Bergen, built HotelBeheer with Cursor: an AI tool helping small independent hotels manage room availability and staff scheduling. Early on, an authentication bug showed up, so he added debug logging around the login flow that captured full request details. The bug got fixed. The logging stayed. Maybe it would be useful again someday.

Several months later, LaunchStudio ran a general production-readiness review, including a logging audit.

Every failed login attempt in that whole period had been logged in plain text. Including the attempted password itself. Including every case where a user had simply mistyped their password. All of it accumulated in a log file that anyone with basic access to Marnix's hosting dashboard could open.

Nothing about how HotelBeheer worked ever revealed it. The app behaved normally the entire time.

LaunchStudio:
- removed the sensitive-data logging pattern,
- implemented proper redaction for authentication-related debug logs going forward,
- and helped Marnix purge the several months of historical plain-text password attempts.

Logging audit and remediation: 2 business days, €700.

"I added that logging to fix one specific bug months earlier and just... never removed it once the bug was fixed. It never occurred to me that leaving it running meant every failed login attempt was quietly writing someone's attempted password into a log file I basically forgot existed." - Marnix Wolters

What is your debug logging writing down right now?

https://launchstudio.eu/en/blog/logging-without-leaking-what-belongs-in-your-logs

#IndieHacker #LaunchStudio #Manifera #VibeCoding #AISecure
