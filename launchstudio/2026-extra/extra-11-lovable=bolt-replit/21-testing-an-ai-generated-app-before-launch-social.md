Two payment outages, zero tests. Sportlokaal, step by step.

STEP 1: The platform
Jelle Vroomen built Sportlokaal in Lovable: bookings for community sports halls across Zaanstad and Purmerend, with forty-eight venue partners.

STEP 2: The outages
Twice, a release broke the payment flow. Once for six hours, once for a whole weekend. Both times, venue managers found out before Jelle did.

STEP 3: The cause
No tests. Every release was checked by clicking through the app by hand, and both failures happened on evenings when that check had been cut short.

STEP 4: The deliberately small fix
- A seed script: two venues, four users across three roles, a set of awkward records.
- Five integration tests: signup, booking creation, payment through to entitlement, cross-venue data isolation, and a permission refusal.
- Two browser tests: signup and checkout.
- A staging environment mirroring production, with test-mode payments.
- The suite running on every push, with a notification on failure.

STEP 5: Day one
The isolation test failed on its first run. A venue manager could read bookings from a venue they didn't manage, a flaw live since launch that nobody had found by clicking.

STEP 6: Eleven months later
Roughly ninety releases. No payment outage. The suite has failed four times, each time catching a regression before it reached a venue. Seed data, tests, staging and pipeline: €2,450, completed in 4 business days.

"Two outages cost me more goodwill than the tests cost money. The one that actually scared me was the bug the tests found on day one, which had been live for eight months." - Jelle Vroomen

Which five flows in your app would you test first?

https://launchstudio.eu/en/blog/testing-an-ai-generated-app-before-launch

#Testing #QA #Lovable #DevOps #LaunchStudio #Manifera
