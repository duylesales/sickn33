The payment migration that didn't happen, and why that was the right call.

Bram Hoekstra built Zaalkassa with Bolt and Supabase: ticketing and memberships for theatres and concert venues in the Netherlands, with payments through Mollie. After a strong season, an adviser suggested moving to Adyen "because serious companies use it". Bram started planning.

Then LaunchStudio analysed a year of payment data.

BEFORE ➜ AFTER

"Serious companies use Adyen" ➜ Data showed most revenue came through iDEAL and SEPA direct debit, where provider cost differences were small
Webhooks not processed idempotently, causing occasional duplicate tickets ➜ Idempotent webhook processing keyed on payment IDs
Refunds for cancelled shows handled manually ➜ Automated refund flows for cancelled performances
Payouts not reconciling with accounting ➜ Daily reconciliation between Mollie settlements and Zaalkassa's records
Venues asking for a combined view ➜ Exports for venues' accounting
Payment code tied to one provider ➜ A provider abstraction around payment creation, refunds and webhooks
A migration plan based on a feeling ➜ Concrete thresholds, based on card volume and international sales, for when an Adyen evaluation makes financial sense

The verdict: stay with Mollie for now.

The result: duplicate tickets and manual refund work disappeared, and venues received reconciled reports. Bram avoided re-collecting around 2,600 membership mandates. When international touring productions later pushed card volumes up, he had the data and the abstraction ready to evaluate Adyen properly.

11 business days. €4,400 (Launch & Grow package).

"Switching providers felt like growing up. Fixing how we used the provider we had turned out to be the grown-up decision." - Bram Hoekstra

Is your next migration driven by data, or by what "serious companies" do?

https://launchstudio.eu/en/blog/mollie-vs-adyen-for-a-growing-dutch-saas

#Mollie #Adyen #Payments #EventTech #AIFounder #LaunchStudio #Manifera
