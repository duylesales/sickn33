🛍️ Bundelbaas, in numbers

10 merchants installed it first as a custom app. Lisa Brouwer, who ran a Shopify store for sustainable baby products in Haarlem, built it with Cursor to sell bundles with automatic stock deduction per component. She started from a tutorial, not the official template.

1st App Store submission: rejected. Charges ran through Stripe instead of the Billing API.

2nd submission: rejected. Compliance webhooks returned success without doing anything, and the install flow showed a blank page for several seconds.

9 access scopes requested. 4 actually used.

0 webhook verification. It had been removed after it kept failing.

2 stock updates for one change, whenever Shopify retried a webhook.

And merchants' access tokens stored unencrypted.

What LaunchStudio changed:
→ 1 move to Shopify's official template, bundle logic carried across, session token handling instead of custom OAuth
→ Webhook verification restored with the raw body, duplicates skipped by webhook ID, heavy work in a background queue
→ Compliance webhooks that really export and delete data
→ 4 scopes, tokens encrypted at rest
→ 3 plans on the Billing API, plus a usage charge for large catalogues
→ EU hosting, monitoring and a staging app

3rd submission: approved, 14 business days after the first call. €4,700.

4 months later: around 230 installs. Duplicate stock deductions: gone.

"Cursor helped me build the features merchants wanted. LaunchStudio made it the kind of app Shopify was willing to list." - Lisa Brouwer

Building a Shopify app with AI tools?

https://launchstudio.eu/en/blog/building-a-shopify-app-with-ai-tools-review-billing-and-launch

#Shopify #ShopifyApps #Cursor #Ecommerce #AIFounder #LaunchStudio #Manifera
