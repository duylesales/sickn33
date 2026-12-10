Three quotes, one question: will my UI survive? Amara's path, step by step.

STEP 1: The MVP
Amara built a freight-tracking app for independent truckers in Bolt over three weeks.

STEP 2: The quotes
Before taking paying customers, she collected three quotes to make it production-ready:
- an offshore team in Lahore: €7,500, asking for her Figma files to "rebuild the dashboard cleanly",
- a nearshore agency in Bucharest: €24,000, wanting a full requirements document first,
- LaunchStudio: asking for read access to her Bolt-exported GitHub repository.

STEP 3: The question
She asked all three whether her existing UI would survive. Offshore and nearshore both said they'd rebuild the frontend from scratch as part of "doing it properly".

STEP 4: The audit
LaunchStudio's engineers audited her existing Supabase schema instead, and found:
- RLS disabled on the shipments table, so any authenticated driver could query any other carrier's load data,
- no webhook listener on the Stripe integration,
- the Mapbox API key exposed in client-side JavaScript.

STEP 5: The fix
- RLS now scopes every shipment query to the authenticated carrier's own fleet.
- A signed webhook confirms every payment server-side.
- The Mapbox key moved into a server-side Edge Function.
€3,200 with the Launch & Grow Package.

STEP 6: Shipped
Production-ready and deployed in 11 business days. Amara's exact dashboard, map view and driver onboarding flow shipped unchanged.

Before you accept a quote, have you asked whether your UI will survive it?

https://launchstudio.eu/en/blog/offshore-vs-nearshore-vs-launchstudio

#LaunchStudio #Manifera #AISaaS #OffshoreVsNearshore #CustomSoftwareDevelopment
