---
Title: "Apple Pay and Google Pay with Stripe: A Founder's Setup Guide for AI-Built Checkouts"
Keywords: apple pay and google pay with stripe, stripe express checkout element, stripe apple pay domain registration, wallet payments for webshops, one click checkout saas, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Apple Pay and Google Pay with Stripe: A Founder's Setup Guide for AI-Built Checkouts

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Apple Pay and Google Pay with Stripe: A Founder's Setup Guide for AI-Built Checkouts",
  "description": "How to add Apple Pay and Google Pay with Stripe to an app or webshop built with Lovable, Bolt, v0 or Cursor: hosted Checkout versus Elements, domain registration, the Express Checkout Element, iframe and preview-domain pitfalls, disputes and liability shift, branding rules and testing.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-16",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/apple-pay-google-pay-stripe" },
  "citation": [
    { "@type": "CreativeWork", "name": "Stripe Docs: Apple Pay", "url": "https://docs.stripe.com/apple-pay" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Google Pay", "url": "https://docs.stripe.com/google-pay" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Express Checkout Element", "url": "https://docs.stripe.com/elements/express-checkout-element" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Register domains for payment methods", "url": "https://docs.stripe.com/payments/payment-methods/pmd-registration" },
    { "@type": "CreativeWork", "name": "Apple Pay Marketing Guidelines", "url": "https://developer.apple.com/apple-pay/marketing/" }
  ]
}
</script>

Apple Pay and Google Pay with Stripe can make checkout dramatically shorter: instead of typing a card number, address and expiry date on a phone, customers confirm with Face ID, a fingerprint or a PIN. For webshops and SaaS products built with Lovable, Bolt, v0 or Cursor, adding wallet buttons is often the single change that most improves mobile checkout. It is also a change that regularly "works on my laptop" and then shows no button for real customers, because wallets come with rules about domains, browsers, iframes and branding that AI-generated code rarely handles.

This guide explains how wallet payments work through Stripe, which integration route to choose, the setup steps that are easy to miss and how to test properly.

## Key Takeaways

- **Stripe-hosted Checkout and Payment Links support Apple Pay without extra configuration.** Custom Elements and embedded Checkout require domain registration.
- **Register every domain and subdomain** that shows a wallet button, in both sandbox and live mode.
- **The Express Checkout Element** shows Apple Pay, Google Pay, Link and other one-click buttons with a single component.
- **Buttons only appear when the customer's device and browser support them** and the customer has a wallet set up.
- **Iframes and preview domains** are a frequent reason wallet buttons do not appear.
- **Disputes still happen** with wallets, and liability shift rules differ per wallet and network.

## How Wallet Payments Work

Apple Pay and Google Pay are digital wallets. Stripe describes Apple Pay as a wallet that lets customers pay with a card stored on their Apple device, on iPhone, iPad, Mac or Apple Watch. Google Pay lets customers pay with any credit or debit card saved to their Google Account, including cards added through Google Play, YouTube, Chrome or an Android device.

For you, a wallet payment is still a card payment. Stripe processes it, it appears in your Dashboard like other card payments and, per Stripe's Apple Pay documentation, you pay only the normal Stripe processing fees. What changes is the customer experience: fewer fields, faster authentication and, for many customers, more trust.

## Choosing an Integration Route

The integration route determines how much setup you need.

| Route | Wallet setup | Control over design | Best for |
| --- | --- | --- | --- |
| Payment Links | Works without extra configuration | Minimal | Simple products, early validation |
| Stripe-hosted Checkout | Works without extra configuration | Limited branding | Most webshops and SaaS subscriptions |
| Embedded Checkout | Requires domain registration | Moderate | Checkout inside your own page |
| Express Checkout Element | Requires domain registration | High, buttons only | Fast checkout on product or cart pages |
| Payment Element | Requires domain registration | High, full form | Custom checkout pages with all payment methods |

Stripe's Apple Pay documentation is explicit: for Payment Links or hosted Checkout, Apple Pay works with no additional configuration; for Elements or embedded Checkout, you need to register your domain. If your AI tool generated a custom checkout form with Elements, domain registration is the step most likely missing.

For most early-stage products, hosted Checkout is the fastest route to wallet payments. Custom Elements make sense when design or flow requirements genuinely need them.

## Step 1: Enable the Payment Methods

In your Stripe Dashboard, check the payment methods settings and make sure Apple Pay and Google Pay are enabled. With dynamic payment methods, Stripe decides which methods to show based on the customer's device, location and currency, so you do not hard-code a list in your frontend. AI-generated code sometimes passes a fixed `payment_method_types: ['card']`, which hides wallets and local methods such as iDEAL. Removing that restriction, or adding the methods explicitly, is often the first fix.

## Step 2: Register Your Domains

To show Apple Pay with Elements or embedded Checkout, Stripe requires you to register all web domains that show an Apple Pay button: top-level domains, such as `example.com`, and subdomains, such as `www.example.com` and `shop.example.com`, in production and testing. Registration happens on the payment method domains page in the Dashboard or through the API, and the Express Checkout Element documentation reminds you to register your domain in both your sandbox and live mode.

Practical points for AI-built apps:

- **Register both `www` and the bare domain** if customers can reach either.
- **Preview and staging URLs need registration too** if you want to test wallets there. Lovable, Vercel and Netlify preview URLs change frequently, so test wallets on a stable staging domain instead.
- **Do not register the same domain more than once per account**, as Stripe advises.
- **Connect platforms** have additional rules for registering domains on behalf of connected accounts.

## Step 3: Add the Buttons

The Express Checkout Element is Stripe's component for one-click payment buttons. Supported methods include Link, Apple Pay, Google Pay, PayPal, Amazon Pay and Klarna, and the element sorts them by relevance to the customer. It is well suited to product pages and carts, where you want a "buy now" path that skips the full form.

Important behaviour to understand:

- **Buttons depend on the customer.** As Stripe's documentation notes, a customer will not see a Google Pay button if they have not set up Google Pay. Apple Pay appears on supported Apple devices and browsers. Testing from one laptop tells you little.
- **Browser support varies.** Stripe lists which wallets work in which browsers; Apple Pay is centred on Safari and Apple devices, while Google Pay works in Chrome and other supported browsers.
- **Line items and shipping** can be passed so the wallet sheet shows totals and collects addresses, which saves customers typing.

## The Iframe Trap

Many AI-built apps run inside an iframe during development, and some production setups embed checkout inside another site. Stripe's documentation states that when using an iframe with Elements, the iframe's origin must match the top-level origin, except for Safari 17 and later when the iframe specifies the `allow="payment"` attribute. Two pages have the same origin only if the protocol, full domain name and port match.

In practice:

- Wallet buttons often do not appear in Lovable's or Bolt's in-editor preview. That is expected and not a reason to change code.
- If you embed your checkout in a customer's website or a no-code page builder, wallets may silently disappear. Open checkout on your own domain instead, or follow Stripe's iframe guidance.

## Step 4: Handle the Payment on the Server

Wallets change the frontend, not the rules of payment processing. The server must still:

- **Create the PaymentIntent or Checkout Session with the amount calculated server-side.** Stripe's Google Pay guide says to always decide how much to charge on the server, a trusted environment, rather than on the client.
- **Confirm fulfilment through webhooks**, not through the browser redirect, because customers close tabs and networks fail.
- **Use addresses from the wallet carefully.** Shipping details from the wallet sheet should be validated like any other input.

## Disputes, Fraud and Liability Shift

Wallets reduce fraud because customers authenticate on their own devices, but they do not end disputes. Stripe's Google Pay documentation notes that customers can still dispute transactions after paying, and that the dispute process is the same as for card payments.

Liability shift, meaning the card issuer rather than you bears certain fraud losses, depends on the wallet, the network and the integration. Stripe explains that Google Pay supports liability shift globally on Stripe-hosted products and Stripe.js, with an extra setting required for some Visa transactions outside Stripe-hosted products. Stripe also publishes a separate guide on Apple Pay liability shift, disputes and refunds. If your margins depend on fraud rates, read these guides for your setup rather than assuming wallets remove all risk.

## Branding and Marketing Rules

Apple's Apple Pay Marketing Guidelines set out how you may present Apple Pay: use only the artwork Apple provides, follow its rules on button and mark usage and keep messaging accurate. Google has similar brand guidelines for Google Pay. Stripe's buttons follow these rules automatically, which is another reason to use Stripe's components instead of custom-drawn buttons generated by an AI tool. If you mention wallets on your marketing site or in emails, use the approved marks and wording.

## Wallets in Native Mobile Apps

If you wrap your app for iOS or Android, wallet payments follow app store rules too. Stripe's Apple Pay documentation explains that iOS apps can accept Apple Pay directly for physical goods and services, while for digital products, content and subscriptions sold in the United States or the EEA, an iOS app can accept Apple Pay by redirecting to an external payment page. App store rules change and depend on your product, so check current guidance before relying on a particular flow.

## Testing Checklist

1. Test on a real iPhone with Safari and a card in Apple Wallet, on your registered production or staging domain.
2. Test in Chrome on Android with Google Pay set up.
3. Test in a desktop browser without wallets to confirm the regular card form still works.
4. Confirm webhooks fulfil the order and that refreshing or closing the tab does not create duplicate orders.
5. Check that amounts, currency and VAT in the wallet sheet match your order.
6. Test a refund to confirm it reaches the wallet card.

## Measuring the Effect on Conversion

Wallet buttons are usually added to improve conversion, so measure it. Before launch, note your current mobile checkout completion rate. After launch, compare:

- **Share of payments made with wallets**, visible in the Stripe Dashboard per payment method.
- **Mobile checkout completion rate**, from your analytics, comparing the weeks before and after.
- **Time from cart to payment**, if your analytics tool records it.
- **Support tickets about payment problems**, which should not increase.

If wallet usage stays near zero, check whether buttons actually render for real customers: domain registration, iframes and a restricted payment method list are the usual causes. If wallet usage is high but conversion did not improve, look elsewhere in the funnel, such as shipping costs revealed late or account creation required before payment.

## Wallets and Subscriptions

SaaS founders often ask whether wallets work for recurring payments. Stripe states that Google Pay is compatible with its products and features, including recurring payments, and documents Apple Pay recurring transactions and merchant tokens separately. In hosted Checkout with subscription mode, a customer can start a subscription with a wallet, and later invoices are charged to the underlying card. Make sure your customer portal lets people update their payment method, because cards inside wallets expire and get replaced like any other card.

## Common Mistakes With Apple Pay and Google Pay With Stripe

- Forgetting domain registration when using Elements or embedded Checkout.
- Registering only one of `www` and the bare domain.
- Hard-coding `payment_method_types: ['card']`, which hides wallets.
- Testing only in the AI tool's preview iframe and concluding wallets "do not work".
- Calculating the amount in the browser.
- Drawing custom wallet buttons instead of using official components.

## How LaunchStudio Helps

LaunchStudio adds Apple Pay and Google Pay to your existing checkout, chooses between hosted Checkout and Elements based on your needs, registers domains in sandbox and live mode, moves amount calculation and fulfilment to the server with webhooks and tests on real devices. Your Lovable, Bolt or v0 checkout becomes faster for customers without new payment risks.

LaunchStudio is powered by Manifera, whose 120+ engineers build and maintain production software including payment integrations. Development happens at Manifera's centre on Pho Quang Street in Ho Chi Minh City, with client meetings at Herengracht 420 in Amsterdam. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Wallet Buttons That Never Appeared

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Haarlem sells handmade ceramics through a webshop built with Lovable and Stripe Elements. Most visitors come from Instagram on iPhones, yet mobile conversion is low. The founder enabled Apple Pay in Stripe weeks ago, but no customer has ever used it.

The review finds three issues: the PaymentIntent is created with `payment_method_types: ['card']`, the domain was never registered for payment methods and the checkout is served from `www` while some links point to the bare domain. The order total is also calculated in the browser.

The fix removes the hard-coded payment method list, registers both domains in sandbox and live mode, adds the Express Checkout Element to the cart page, moves price calculation to the server, adds webhook-based order confirmation and tests on several iPhones and Android phones.

**Result:** Apple Pay and Google Pay appear for customers with wallets set up, and checkout on mobile takes a few taps instead of a long form.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: a webshop on Stripe Elements) Why does the Apple Pay button not appear on my site?

Common causes are a missing domain registration, a hard-coded card-only payment method list, testing inside an iframe or preview, or a device and browser without Apple Pay set up.

### (Scenario: choosing a checkout route) Do I need domain registration for Stripe Checkout?

Not for Payment Links or Stripe-hosted Checkout, where Apple Pay works without extra configuration. Elements and embedded Checkout need registered domains.

### (Scenario: worried about chargebacks) Do Apple Pay and Google Pay prevent disputes?

They reduce fraud through device authentication, but customers can still dispute payments. Liability shift rules depend on the wallet, network and integration.

### (Scenario: a growing webshop) How does Manifera build payment integrations for clients?

Manifera's engineers build server-side payment flows with webhooks, testing and monitoring across providers. LaunchStudio applies the same approach to AI-built checkouts.

### (Scenario: a SaaS with subscriptions) Can customers pay subscriptions with Apple Pay or Google Pay?

Yes. Stripe supports wallets for recurring payments. Make sure customers can update their payment method in your customer portal.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why does the Apple Pay button not appear on my site?",
      "acceptedAnswer": { "@type": "Answer", "text": "Missing domain registration, card-only method lists, iframes or unsupported devices are common causes." }
    },
    {
      "@type": "Question",
      "name": "Do I need domain registration for Stripe Checkout?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not for Payment Links or hosted Checkout; Elements and embedded Checkout need it." }
    },
    {
      "@type": "Question",
      "name": "Do Apple Pay and Google Pay prevent disputes?",
      "acceptedAnswer": { "@type": "Answer", "text": "They reduce fraud, but disputes remain possible." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build payment integrations for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Server-side flows with webhooks, testing and monitoring; LaunchStudio applies this to AI-built checkouts." }
    },
    {
      "@type": "Question",
      "name": "Can customers pay subscriptions with Apple Pay or Google Pay?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, Stripe supports wallets for recurring payments." }
    }
  ]
}
</script>
