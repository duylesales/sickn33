CASE FILE: Marketplace payments are a triangle, not a line

SUBJECT: HulpMarkt, a platform connecting Dutch homeowners with local handymen for small repair jobs, built with Lovable by Joris Kuipers, a former property manager in Amersfoort. Homeowners post jobs, handymen bid, and the platform takes a 12% service fee from the handyman's payout.

THE ASSUMPTION: "Add Stripe" would take an afternoon. Buyer pays, platform keeps 12%, handyman gets 88%.

EVIDENCE:
- Stripe Connect has three integration models. Standard would force handymen to create full Stripe accounts (high friction). Express offers less payout customisation. Custom makes the platform responsible for identity verification, tax reporting and dispute management.
- Timing: the homeowner pays on accepting a bid, but the handyman should only be paid once the job is complete and confirmed. An escrow-like hold needing careful state management between the job and payment lifecycles.

REMEDY (LaunchStudio, Launch & Grow Package, live in 13 business days, €3,400):
- Express accounts, with Stripe's streamlined identity verification built into handyman registration.
- A Payment Intent with an application_fee_amount for the 12% and transfer_data pointing at the handyman's account. Captured immediately, with the transfer delayed until the job is complete.
- Refund logic for three scenarios: full refund, partial refund with platform mediation, and refund after payout, covered from the platform balance and debited from the handyman's next payout.

VERDICT: Handyman onboarding averaged 4 minutes with a 91% completion rate. In the first two months: €23,400 in job payments, €2,808 in platform fees, and three refunds (two full, one partial) handled without manual intervention.

STATEMENT: "I thought 'add Stripe' would take an afternoon. The marketplace payment flow - escrow, splits, refunds, identity verification - was the single most complex part of my entire product, and I had no idea until I started trying to build it." - Joris Kuipers

How does money move between the three corners of your marketplace?

https://launchstudio.eu/en/blog/marketplace-founder-payment-splitting-case-study

#LaunchStudio #Manifera #StripeConnect #MarketplacePayments #VibeCoding #SaaSFounders #FixedPrice
