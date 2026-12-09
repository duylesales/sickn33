The volunteer directory someone quietly copied (dramatized, real facts)

COORDINATOR: Duco, I saw something strange in another online tool. A huge, complete export of volunteer contact information. It looks a lot like BrandweerRoster's data structure.
DUCO: That's our directory. Coordinators use it to search volunteers' contact details and availability.
ENGINEER: We looked at the directory search. It has no rate limiting at all.
DUCO: Meaning?
ENGINEER: A systematic, automated series of requests could have collected the whole directory's contents without ever breaching any authentication.
DUCO: Is that definitely how the export happened?
ENGINEER: Not with total certainty. But it absolutely could have happened this way.
DUCO: Then it's urgent. Can coordinators keep using it normally?
ENGINEER: Yes. A calibrated rate limit: normal use stays exactly as it is, while the rapid, repeated requests behind bulk collection are meaningfully restricted.

Duco Hendriks, a volunteer firefighter in Alphen aan den Rijn, built BrandweerRoster with Bolt: an AI-assisted scheduling tool for volunteer fire brigades. Directory search rate limiting implementation by LaunchStudio: 6 business days, €1,900.

"We never figured out with total certainty exactly how that export happened, but the review made clear it absolutely could have happened this way, and that alone was enough to make fixing it urgent." - Duco Hendriks

Could someone copy your whole directory just by searching it fast enough?

https://launchstudio.eu/en/blog/you-built-an-app-with-ai-heres-what-launching-it-actually-takes

#IndieHacker #LaunchStudio #Manifera #AISecure #AIPrivacy
