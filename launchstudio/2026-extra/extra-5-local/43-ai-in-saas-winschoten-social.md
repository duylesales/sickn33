GrensFlow and the support ticket (dramatized, real facts)

CUSTOMER: Ruben, I changed a number in the browser's URL and now I'm looking at another company's shipment records.
RUBEN: That shouldn't be possible. You have to be logged in.
CUSTOMER: I am logged in. That's the point.

Ruben Alting built GrensFlow with Cursor: a SaaS tool helping small businesses in Winschoten and the border region manage customs paperwork and shipment tracking for trade with Germany. He iterated fast, adding every feature his first customers asked for. This ticket arrived around his fourth signed customer.

RUBEN: The API checks whether the user is logged in.
ENGINEER: It does. It never checks whether the shipment belongs to that user.
RUBEN: I was adding features every week. I never thought to check that.
ENGINEER: That's why we won't fix just this one route. We'll rebuild the authorisation layer across every API endpoint, scope every database query to the tenant, and add automated tests that catch this class of bug on every future deployment.
RUBEN: How long?
ENGINEER: 7 business days. €1,450.

Epilogue: all customer data is now strictly isolated per account, verified by automated tests that run on every deployment.

"I was adding features every week and never once thought to check if customers could see each other's data. LaunchStudio found it before it became a real problem." - Ruben Alting

Does your API check "logged in", or "logged in and allowed"?

https://launchstudio.eu/en/blog/ai-in-saas-winschoten

#AINativeFounder #LaunchStudio #Manifera #SaaSFoundation #Winschoten
