Testing AI like normal code didn't work. VastgoedTekst in numbers.

1 founder with a CS background
Sven Bakker, a real estate photographer in Naarden, who built VastgoedTekst with Cursor: AI-generated property-listing descriptions from uploaded photos and basic property details, for small real estate agencies.

Every run
Produced slightly different phrasing, so his traditional unit tests failed unpredictably even when the feature worked correctly.

0 automated tests
On the AI feature, once he gave up. Only manual spot-checks before each deployment.

1 bug in production
A specific combination of property type and photo count made the AI occasionally omit the square footage, a critical field for Dutch property listings. Sven found out when an agency complained.

1 request
To LaunchStudio: a testing approach that actually works for AI's non-deterministic nature.

The new suite
- Reference-based tests checking structural requirements: square footage present, required fields populated, output length within listing-platform limits.
- A curated set of property type and photo combinations.
- Edge cases for unusual inputs, like very few photos or missing property details.

€1,850 and 8 business days
For the AI feature testing framework.

2 real bugs
Caught in the following two months before they reached any agency, including a variant of the original square-footage bug that resurfaced after an unrelated prompt tweak.

"I tried to test it like normal code and it just didn't work - the tests failed even when everything was fine. LaunchStudio showed me you test AI features completely differently, and now I actually catch real bugs instead of chasing false alarms." - Sven Bakker, VastgoedTekst

Do your AI tests check structure, or exact wording?

https://launchstudio.eu/en/blog/testing-ai-features-unit-tests-not-enough

#AITesting #LaunchStudio #Manifera #AINativeFounder #SaaS #QA
