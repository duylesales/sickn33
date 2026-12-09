RouteDroom: the trip that priced itself, step by step.

STEP 1: The build
Jelle Roos, a former travel agency employee in Emmen, built RouteDroom with v0: an AI-assisted travel itinerary planner. Users customise a base trip with optional excursions and upgrades, and a running total updates live in the interface.

STEP 2: The curious user
An early user, mostly out of technical curiosity, modified a request in the browser's developer tools. They submitted a checkout request with a manually altered total, far below what their selections should have cost.

STEP 3: The charge
The booking was accepted, and charged at the lower, altered amount.

STEP 4: The review
LaunchStudio confirmed the backend trusted whatever final total the frontend request included. No independent recalculation at all.

STEP 5: The fix
Price calculation authority moved entirely to the server. Every checkout is now recalculated independently from the underlying selections, instead of trusting the frontend's total. The pricing display still feels smooth and instant. Server-side pricing verification implementation: 6 business days, €1,900.

"He told me exactly what he'd done and how, almost like he was doing me a favor, which honestly he was. It never occurred to me that the number showing on screen and the number actually being trusted at checkout could be two different things." - Jelle Roos

At checkout, does your server calculate the price or trust the browser's number?

https://launchstudio.eu/en/blog/your-ai-frontend-is-great-nobody-built-the-backend-behind-it

#AINativeFounder #LaunchStudio #Manifera #AISecure #Payments
