CASE FILE: The two-tab test that changed everything

SUBJECT: ClaimClear, a tool that helps small insurance brokers triage incoming claims by urgency and completeness, built with Lovable by Bas Terhorst, a former insurance claims adjuster in Hilversum.

CONTEXT: Bas had personally tested ClaimClear across dozens of sample claims and was confident it was ready for his first paying broker. A friend suggested one more test before signing anyone: open the app in two browser tabs, as two different broker accounts.

EVIDENCE:
- Within minutes, one broker account could view claims submitted under another broker's account, simply by changing a number in the address bar.
- The gap was invisible in single-account testing, because he'd never had a reason to test as two brokers at once.

FINDINGS (LaunchStudio audit, before any paying broker was onboarded):
- The pattern went further than the one gap Bas found.
- Authorisation checks existed inconsistently across ClaimClear's claim-viewing and claim-editing endpoints.
- The exposure wasn't limited to the one screen his field test happened to catch.

REMEDY (Launch Ready Package, authorisation and access control, live in 9 business days, €2,400):
- Consistent server-side authorisation across every claim-related endpoint.
- Both the gap Bas found and the ones his manual test never reached, closed.

VERDICT: Fixed before his first broker ever logged in.

STATEMENT: "One test I almost didn't bother running showed me my 'finished' product wasn't finished at all. I don't know what I would have found if a real broker had tried it instead of me." - Bas Terhorst

Have you tested your app as two different users at once?

https://launchstudio.eu/en/blog/real-difference-demo-vs-product-field-test

#ProductionReady #VibeCoding #LaunchStudio #Manifera #AINativeFounder #SaaS
