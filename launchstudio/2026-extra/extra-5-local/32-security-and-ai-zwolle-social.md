Imagine placing an order on a marketplace and telling it you've paid, without paying.

On Handelspunt, that was possible.

Thijs Kooiman built Handelspunt with Bolt over three weeks: a B2B marketplace connecting Zwolle-region wholesalers with independent retailers. In testing, it worked beautifully. Sellers listed inventory, buyers placed orders, and payments flowed through a Stripe integration Bolt had scaffolded automatically.

Then LaunchStudio ran a pre-launch review. Checkout sessions were created server-side, correctly. But the webhook events confirming payment weren't verified against Stripe's signing secret. Anyone could forge a "payment succeeded" webhook and mark an order as paid without paying a cent. On top of that, the admin inventory routes had no proper role-based access control.

Nobody had tried it yet. Thijs hadn't known it was possible.

In 5 business days, for €950, LaunchStudio rebuilt the webhook verification layer, added idempotency handling so orders can't be processed twice, and locked the admin inventory routes behind role-based access control.

The marketplace then went live for real. Its first 200 real transactions went through without a single fraudulent order, and Thijs onboarded twelve wholesalers in Zwolle's business district within the first month.

"I had no idea anyone could fake a payment confirmation until LaunchStudio showed me. That single fix probably saved us from our first real fraud case." - Thijs Kooiman

Does your app verify that a payment confirmation really came from your payment provider?

https://launchstudio.eu/en/blog/security-and-ai-zwolle

#AINativeFounder #LaunchStudio #Manifera #Zwolle #PaymentSecurity
