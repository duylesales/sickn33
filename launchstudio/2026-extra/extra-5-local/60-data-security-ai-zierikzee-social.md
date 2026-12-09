Security myths, from a holiday rental platform on the Zeeland coast.

Sophie Lammers built TideStay with Bolt over several weeks ahead of the summer season: a booking platform for holiday rentals and B&Bs across Zierikzee and the wider Schouwen-Duiveland coastline.

MYTH: If your platform is secure, your app is secure.
FACT: Sophie assumed, reasonably, that her app inherited Bolt's security by default. A pre-launch review found otherwise.

MYTH: Hosts only see their own guests.
FACT: Guest booking records had no row-level security. Any logged-in host account could query every guest record in the system, with names, arrival dates and partial payment information.

MYTH: Payments are done once checkout works.
FACT: Stripe needed a fully tested live configuration with proper webhook verification.

MYTH: You can keep guest data indefinitely.
FACT: GDPR calls for a retention policy.

The fix, in 6 business days for €1,500: row-level security scoped to each host's own properties, Stripe migrated to a tested live configuration with webhook verification, and a GDPR-compliant retention policy that automatically archives guest data after the legally appropriate period. It was in place three weeks before the island's peak booking season.

The result: TideStay ran its full summer season with guest data isolated across more than a dozen host properties, and zero reported data incidents.

"I genuinely thought 'Bolt is secure' meant 'my app is secure.' Those turned out to be two completely different sentences, and I'm relieved I found that out before the season started instead of during it." - Sophie Lammers

Is your app secure, or just built on something that is?

https://launchstudio.eu/en/blog/data-security-ai-zierikzee

#AINativeFounder #LaunchStudio #Manifera #DataSecurityAI #Zierikzee
