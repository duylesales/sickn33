🚨 POST-MORTEM: creator balances wrong after a busy weekend (hypothetical, and very common)

**What happened**
A payment provider sent the same webhook twice. The platform credited the creator twice. A fan then refunded, after the payout had gone out. Support could not explain the resulting negative balance.

**Root causes**
1. Balances stored as an editable number instead of ledger entries.
2. Event processing without idempotency.
3. Earnings paid out immediately, with no holding period for refunds and chargebacks.
4. Revenue share rules hidden in code, so nobody could say which rule produced which amount.

**Fixes**
✅ A double-entry ledger: every movement recorded as balanced, immutable entries. Corrections are new entries.
✅ Idempotent processing and daily reconciliation against the provider and bank.
✅ Pending and available balances, with holding periods and reserves for higher-risk accounts.
✅ Revenue share plans and splits stored as versioned data.
✅ Holds linked to moderation decisions, with a statement of reasons as the Digital Services Act expects when monetary payments are restricted.

**Bigger questions to settle before code**
Who holds the funds? Holding money for others can be a regulated payment service, which is why most platforms use a licensed marketplace provider such as Stripe Connect. And check DAC7 reporting and VAT on digital services with a tax adviser.

Creators forgive a lot. They do not forgive numbers they cannot explain.

👉 Read the guide: https://www.manifera.com/blog/creator-payout-app-founder-guide

#CreatorEconomy #Payments #Fintech #MarketplacePayments #Manifera
