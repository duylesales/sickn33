MakelaarSync: how a sync tool silently dropped most of a big agency's listings, step by step.

STEP 1: The build
Tim Bosscher, a former real estate assistant in Almelo, built MakelaarSync with Cursor. It synchronises property listings between a real estate agency's internal system and several public listing platforms. During development he tested the integration against a handful of sample properties, all fitting comfortably within a single API response.

STEP 2: The bigger customer
He onboarded a larger agency with several hundred active property listings.

STEP 3: The symptom
Some listings simply weren't appearing on the public platforms, despite existing correctly in the agency's internal system. MakelaarSync was only syncing the first fifty listings from each agency and silently ignoring the rest. No error. No warning.

STEP 4: The diagnosis
LaunchStudio identified it immediately: no pagination handling at all. Tim's testing had never produced a dataset large enough to span multiple response pages. The review also found no rate-limit handling, which would likely have caused similar silent failures as sync volume grew.

STEP 5: The fix
Proper pagination handling across all of MakelaarSync's API integrations, plus rate-limit backoff logic and response validation. 6 business days, €1,500. It closed a gap that had silently kept over 80% of the larger agency's listings off the public platforms they were paying to be synced with.

"Every test I ran during development had maybe ten properties in it, which always fit in one response perfectly. It never crossed my mind that a bigger agency's real listing count would actually span multiple pages of a response - and nothing in the app told me it was silently dropping most of them." - Tim Bosscher

Has your integration ever been tested with more data than fits on one page?

https://launchstudio.eu/en/blog/api-connections-what-breaks-prototype-meets-real-data

#IndieHacker #LaunchStudio #Manifera #VibeCoding #APIIntegration
