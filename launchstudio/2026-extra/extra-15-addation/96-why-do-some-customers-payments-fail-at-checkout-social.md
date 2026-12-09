How a workshop platform lost one booking in five, and won them back, step by step.

THE SETUP
Bram de Vries built Ambachtsavond with Bolt and Supabase: craftspeople like ceramicists, woodworkers and bakers sell places in evening workshops, paid upfront with iDEAL or card through Mollie. About 45 hosts, most bookings from mobile visitors via social media.

THE SYMPTOM
Hosts said customers claimed to have paid but weren't on the attendee list. Bram's figures showed roughly 20% of started checkouts never completing.

THE DIAGNOSIS
The Mollie dashboard made it clear:
- Many iDEAL payments were "paid" while the booking stayed "pending": the app only confirmed on the return page, and many customers never switched back from their banking app.
- Card payments from some banks got stuck because the custom card form generated in Bolt didn't handle the 3D Secure step.
- Anyone reaching the success URL got a confirmed booking, so some bookings were marked paid with no payment at all.
- Discount codes sometimes produced amounts like €42.499, which Mollie rejected.

THE FIX
In 6 business days, for €2,400, LaunchStudio switched to Mollie's hosted checkout, handling 3D Secure and every payment method. Bookings now change status only after a verified Mollie webhook. The return page polls the server and shows "Payment received" or "We're confirming your payment", and the success URL changes nothing. Amounts are calculated in cents on the server with consistent discount rounding, idempotency prevents duplicate payments, and alerts fire when webhooks fail or the paid-to-started ratio drops.

THE CLEANUP
Historical bookings were reconciled against Mollie, and 37 customers who had paid but were missing were added to their workshops.

THE OUTCOME
Checkout completion rose from about 80% to 94% of started payments. Complaints about missing bookings stopped. Monthly booking revenue grew by around 17% in the following two months, with no increase in traffic.

"I thought some customers just changed their minds. Most of them had paid; my app simply didn't believe them." - Bram de Vries

Does your app trust the return page, or the webhook?

https://launchstudio.eu/en/blog/why-do-some-customers-payments-fail-at-checkout

#Payments #Mollie #iDEAL #3DSecure #AIFounder #LaunchStudio #Manifera
