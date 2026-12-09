📈 How a survey tool got its free plan back under control: the timeline

THE SETUP
Arjen Dijkstra built Enquetewerk with Lovable, Supabase and Stripe for schools and associations. Free plan: up to three surveys and 100 responses. Paid plans: unlimited surveys, branding, exports and AI summaries of open answers.

THE SIGNAL
Revenue grew slower than usage. Some free accounts had dozens of surveys.

THE DIAGNOSIS
• The "New survey" button disappeared after three surveys, but the database accepted unlimited inserts
• Duplicating a survey bypassed the check entirely
• Export and AI summary buttons were hidden for free users, but the edge functions didn't check plans, so AI summaries ran for anyone who called them
• The plan was a text field set by the checkout success page. Customers who closed the browser after paying stayed free, and some who cancelled kept Pro forever

THE BUILD (LaunchStudio, 11 business days, €4,300)
First: plans, entitlements, subscriptions and usage counters in Supabase, synced by verified, idempotent Stripe webhooks
Then: survey creation and duplication in a database function that enforces limits atomically, response limits via an insert check
Next: entitlement checks in every edge function for exports, branding and AI summaries
Finally: a seven-day grace period for past-due subscriptions, downgrades that keep surveys readable but block new ones above the limit, and upgrade prompts at the moment a user tries a paid feature

TWO MONTHS LATER
Free-to-paid conversions roughly doubled. AI costs from free accounts fell to almost zero. No paying customer lost access because of a closed browser. Entitlement tests run on every deployment.

"My pricing page said one thing and my database did another. Making the product keep the pricing page's promises was the best growth project I did that year." - Arjen Dijkstra

Does your database enforce your pricing page?

https://launchstudio.eu/en/blog/plan-limits-and-entitlements-in-saas

#SaaSPricing #Stripe #Entitlements #EdTech #AIFounder #LaunchStudio #Manifera
