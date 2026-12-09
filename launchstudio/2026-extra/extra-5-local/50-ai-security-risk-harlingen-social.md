Ticketing myths, from a ferry booking platform in Harlingen.

Wouter Zijlstra built EilandGo with Bolt, launching ahead of the summer tourist season: ferry ticket booking and island travel planning for tourists heading from Harlingen to the Wadden Islands. Every confirmation included a QR code tied to a ticket number.

MYTH: A ticket number is just a label.
FACT: EilandGo's ticket numbers were generated sequentially. During a pre-launch risk assessment, LaunchStudio found that anyone could predict a valid, unused ticket number by counting up from a real one.

MYTH: A QR code makes a ticket hard to fake.
FACT: The QR code was tied to that predictable number. A fraudulent boarding pass could plausibly be generated without ever paying.

MYTH: It's only a risk to your own revenue.
FACT: It also undermined the ferry operator's boarding controls.

MYTH: Fixing it means rebuilding ticketing.
FACT: In 4 business days, for €830, LaunchStudio replaced the sequential system with cryptographically random, unpredictable identifiers, and added server-side verification against the actual payment record at boarding. The gap was closed before EilandGo's first full season of ferry traffic.

The result: tickets that can't be predicted or forged, checked against real payment records at the point of boarding.

"I never thought about ticket numbers as a security risk. LaunchStudio explained exactly how someone could have exploited it, and fixed it before our busiest season started." - Wouter Zijlstra

Could someone guess the next valid ID in your app?

https://launchstudio.eu/en/blog/ai-security-risk-harlingen

#AINativeFounder #LaunchStudio #Manifera #AISecurityRisk #Harlingen
