Notarize's logging leak, in numbers.

1 debug line
console.log('Login attempt:', req.body), added by Jakub Wróbel early in building Notarize, a small e-signature tool for freelance contractors made with Cursor, to troubleshoot an auth bug.

0 times removed
It stayed after the bug was fixed.

1 curious search
Preparing for a security review ahead of an enterprise pilot, Jakub searched his production logs for his own test account's email.

1 plaintext password
His own, from a login attempt weeks earlier.

Every user, every login attempt
Successful or not, their password had been written to a log file forwarded to a third-party logging service, for as long as the product had been live.

3 fields
What the structured log entry now records instead: user ID, timestamp, and success or failure.

1 lint rule
Flagging any future console.log applied directly to a request body.

100% of accounts
Given a forced password reset as a precaution, communicated plainly as a proactive security measure.

1 questionnaire
The enterprise pilot asked specifically about logging practices. It could be answered accurately and favourably, not in a scramble under a prospect's deadline.

3 business days
Launch Ready engagement, logging audit and remediation.

"I found my own password in a log file I'd forgotten existed. That's the moment 'I'll clean up the debug logs eventually' stopped being a someday task." - Jakub Wróbel

Have you searched your production logs for your own password?

https://launchstudio.eu/en/blog/logging-what-to-record-and-what-you-must-never-write-down

#IndieHacker #AppSec #ProductionReady #SaaS #LaunchStudio #Manifera
