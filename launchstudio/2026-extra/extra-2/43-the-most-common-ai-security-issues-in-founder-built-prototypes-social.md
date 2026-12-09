The check-in code someone guessed (dramatized, real facts)

VENUE STAFF: Esmee, odd thing. This attendee checked in twice within a few minutes. Two different codes. It should be one ticket.
ESMEE: That shouldn't be possible.
ENGINEER: Let's look at the check-in endpoint. How many attempts does it allow?
ESMEE: I've never limited them.
ENGINEER: And how long is a code valid?
ESMEE: There's no expiration window.
ENGINEER: Then a determined, patient guesser could eventually find a valid code purely by trying, given enough time.
ESMEE: We treated check-in codes as a low-stakes convenience feature. Not like a password.
ENGINEER: The underlying risk is closer than it looks. We'll add attempt limiting, a reasonable expiration window, and consistent failure responses that don't reveal anything.
ESMEE: Without slowing down normal check-in?
ENGINEER: Legitimate attendees won't notice a thing.

Esmee Kramers, a former conference coordinator in Capelle aan den IJssel, built EventGrip with Lovable: an AI-assisted conference and event management tool that sends attendees a short numeric code for streamlined day-of check-in. Verification code rate limiting and expiration implementation by LaunchStudio: 6 business days, €1,700.

"We genuinely thought of check-in codes as a low-stakes convenience feature, not something that needed the same scrutiny as a login password. It turned out the underlying risk was more similar than I expected." - Esmee Kramers

How many guesses does your app allow on a short code?

https://launchstudio.eu/en/blog/the-most-common-ai-security-issues-in-founder-built-prototypes

#AINativeFounder #LaunchStudio #Manifera #AISecure #VibeCoding
