The order looked normal. A bakery, a KVK number, a delivery address, a large order of flour and packaging on 30-day invoice terms.

There was no bakery.

Bakkersgroothandel Online is Yusuf Demir's B2B ordering platform, built with Bolt and Supabase, where bakeries and cafés order from a regional wholesaler in Tilburg. Verified business customers pay by invoice after 30 days. The sign-up form asked for a company name, address and KVK number, all as free text.

Within six months, around 400 accounts had been created by people who weren't businesses at all, drawn by trade prices. Several ordered on invoice and never paid.

Real customers had problems too. Misspelled names and wrong addresses meant bounced invoices. About a fifth of the KVK numbers were really VAT numbers or had typos. A Belgian café chain was invoiced with Dutch VAT, because nobody had checked its VAT number.

LaunchStudio changed what happens at sign-up (8 business days, €2,700):
🔎 A company search backed by a Supabase edge function calling the KVK Search and Basic Profile APIs, key in secret storage, with debounced queries and per-user rate limits
✅ Accounts checked against active registrations and SBI codes for food and hospitality, with a manual review queue for foreign businesses and edge cases
🇪🇺 VAT numbers validated through VIES, result and date stored
💳 Invoice payment only for verified accounts, and existing customers asked to confirm their company on next login

Within a month, fake trade accounts dropped almost to zero and unpaid invoices from unverified accounts stopped. Addresses now come from the register, and Belgian customers get correct reverse-charge invoices. KVK costs: under €30 a month.

"We were trusting whatever people typed in a form. Now the register does the first check, and our team only reviews the cases that actually need a human." - Yusuf Demir

Selling B2B? Verify before you extend credit:

https://launchstudio.eu/en/blog/kvk-api-integration-verify-business-customers-in-your-saas

#KVK #B2B #Wholesale #FraudPrevention #AIFounder #LaunchStudio #Manifera
