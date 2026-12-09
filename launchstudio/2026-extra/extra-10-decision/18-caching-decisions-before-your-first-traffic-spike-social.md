Just added a cache to speed up your dashboard? Tick what's true:

☐ You tested the speed-up only with your own account
☐ Your cache key is built from the route path alone
☐ It doesn't include an account or user identifier
☐ Nobody tested the cached endpoint as two different customers back to back
☐ It shipped the same week it was written

How many did you tick? Radek Świerczyński ticked all five.

Radek runs Metrivue, a small analytics SaaS for e-commerce sellers, originally built in Lovable. Past forty accounts, dashboard load times crept up under heavy aggregation queries, so he put a Redis cache in front of the main dashboard endpoint. It tested well against his own account.

Three days later:
✔ A customer saw another store's revenue numbers on their own dashboard for a few seconds, until a refresh corrected it
✔ The cache key was dashboard:summary, with no account ID
✔ Whoever requested the dashboard first in a cache window populated the entry every other customer briefly saw
✔ It stayed until the 60-second TTL expired and someone else's request repopulated it

The fix rebuilt every cache key in the dashboard caching layer to include the account ID, audited the rest of that change for the same pattern, and added a standing test that hits the same cached endpoint with two different test accounts back to back before any caching deploy ships. The leak was closed within hours of the report, with no evidence of financial or competitive harm. Launch Ready engagement, cache key audit and remediation: delivered in 3 business days.

"I tested the speed improvement. I never thought to test it as two different customers, back to back, because in my own head there was only ever one account logged in." - Radek Świerczyński

Does every cache key in your app include who it belongs to?

https://launchstudio.eu/en/blog/caching-decisions-before-your-first-traffic-spike

#IndieHacker #Redis #ProductionReady #SaaS #LaunchStudio #Manifera
