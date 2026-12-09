KoppelPunt and the API call nobody chose, in numbers.

1 address-handling feature
Job Berkhout, a founder in Duiven, built KoppelPunt with Cursor: a supplier ordering tool. Early in development, Cursor's default template for address handling bundled in a third-party geocoding API.

0 times
Job chose that provider, saw documentation mentioning it, or knew the call existed.

Every single order
Placed through the system silently triggered a billable call to a service he'd never evaluated or approved. The feature worked correctly and gave no visible sign of the dependency underneath, a pattern common enough in AI-generated code that it rarely gets flagged.

Months
Of steady order volume before he found it.

1 invoice
Arriving at a volume large enough to notice, the first concrete signal something was off. A routine review, prompted by curiosity about how the app was structured, confirmed it.

3 fixes from LaunchStudio
1. Identified the geocoding dependency.
2. Replaced it with a provider Job actually chose and reviewed.
3. Searched the rest of the app for comparable default integrations that had shipped without his knowledge.

5 business days, €1,050
Outbound call audit and provider replacement. KoppelPunt now has documented outbound calls across the application and no remaining unreviewed third-party dependencies.

"I built the ordering feature. I never built - or approved - the part that was calling out to a geocoding service every single time." - Job Berkhout

Do you know every third-party service your app calls on each request?

https://launchstudio.eu/en/blog/ai-and-api-quiet-calls

#AINativeFounder #LaunchStudio #Manifera #AIandAPI #HiddenCosts
