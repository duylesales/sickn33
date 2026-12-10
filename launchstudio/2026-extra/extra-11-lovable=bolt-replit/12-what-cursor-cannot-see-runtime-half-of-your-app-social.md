Myths about code your AI editor has reviewed.

Wouter Bleeker built Podiumkaart in Cursor: a ticketing tool for small theatre venues in Haarlem and Leiden. Clean code, reviewed repeatedly with AI assistance, covered by a reasonable set of unit tests.

MYTH: If the code is correct and the tests pass, it works.
FACT: On the first genuinely popular show, the venue sold 214 tickets for 210 seats. The availability check and the write were two separate operations, and under a burst of simultaneous requests, several pairs interleaved. Every test passed, because tests run sequentially.

MYTH: You'd find out right away.
FACT: Nobody noticed for two days. With no error tracking, the duplicates surfaced when a customer arrived to find someone in her seat. With no structured logs, reconstructing events meant reading raw database rows by hand.

MYTH: The fix is better code review.
FACT: The fix was runtime work. The booking became a single atomic transaction with a database-level constraint, so a seat can't be sold twice whatever the timing. Error tracking, structured logging and uptime monitoring wired to Wouter's phone were added, plus a load test simulating fifty simultaneous purchases in the deploy pipeline. €2,800, completed in 6 business days.

MYTH: Once fixed, incidents still reach you through customers.
FACT: Two months later, the same venue ran a sold-out run of eleven performances without a single duplicate. The one incident, a payment provider timeout, appeared in Wouter's error tracker eleven minutes before the venue called.

"My editor had read that function dozens of times. It was correct. It just wasn't correct when two people clicked at once, and there was no way for it to know that." - Wouter Bleeker

What happens in your app when two people click "buy" at the same moment?

https://launchstudio.eu/en/blog/what-cursor-cannot-see-runtime-half-of-your-app

#Cursor #VibeCoding #Observability #Concurrency #LaunchStudio #Manifera
