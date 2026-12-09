⚽ Quiz for platform founders: whose money is in your Mollie account?

Answer honestly:

1. Do payments for your customers land in your own account first?
2. Do you transfer their money by hand each month?
3. Has a transfer ever gone to the wrong customer?
4. Do you treat the redirect after iDEAL as proof of payment?
5. Is your Mollie API key in a frontend environment file?

Kees Verbruggen said yes to all five.

He built Clubkas with Bolt and Supabase so amateur sports clubs in Noord-Brabant could manage memberships, collect contributions and sell event tickets. Every club's payments went into his Mollie account, and he transferred the money monthly, minus a small fee. With 34 clubs, treasurers wanted payments in their own accounts, his accountant was concerned about holding funds for others, transfers took a full day and refunds for cancelled events were done by hand. Some failed payments were recorded as paid.

The rebuild on Mollie Connect (LaunchStudio, 15 business days, €6,200):
✅ Each club connects its own Mollie account through OAuth, tokens encrypted server-side, onboarding status visible to club admins
✅ Payments created on the club's account, with an application fee for Clubkas
✅ Contributions on SEPA direct debit, mandates from a first iDEAL payment
✅ Webhooks fetching status with the right club's credentials, processed idempotently
✅ Platform refunds for cancelled events, with clear fee rules
✅ The exposed key rotated, and daily reconciliation against Mollie

Clubs get their money directly. Kees got his day back each month. Payment status errors stopped completely, and in the first season clubs collected around 4,200 contributions via SEPA direct debit, failures handled automatically.

"My clubs trusted me with their money, which was exactly the problem. Now Mollie holds it and I just make the platform work." - Kees Verbruggen

How many yes answers did you give?

https://launchstudio.eu/en/blog/mollie-connect-for-dutch-marketplaces

#Mollie #MollieConnect #SEPA #SportsTech #AIFounder #LaunchStudio #Manifera
