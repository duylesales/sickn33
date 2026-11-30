---
Title: "3D Secure and SCA Declines: Why European Card Payments Fail in Your App"
Keywords: 3d secure and sca declines, 3d secure sca, authentication_required stripe, psd2 strong customer authentication subscriptions, off-session payments europe, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# 3D Secure and SCA Declines: Why European Card Payments Fail in Your App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "3D Secure and SCA Declines: Why European Card Payments Fail in Your App",
  "description": "A founder-friendly explanation of why card payments in European apps fail with authentication errors: what PSD2 strong customer authentication requires, how 3D Secure works, the 'requires action' state that AI-generated checkouts ignore, saving cards correctly for subscriptions, exemptions, recovering failed renewals, testing with authentication test cards and measuring payment success.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-14",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/3d-secure-sca-declines" },
  "citation": [
    { "@type": "CreativeWork", "name": "Stripe Docs: Strong Customer Authentication", "url": "https://docs.stripe.com/strong-customer-authentication" },
    { "@type": "CreativeWork", "name": "Stripe Docs: 3D Secure authentication", "url": "https://docs.stripe.com/payments/3d-secure" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Save payment details during payment", "url": "https://docs.stripe.com/payments/save-during-payment" },
    { "@type": "CreativeWork", "name": "Commission Delegated Regulation (EU) 2018/389 on strong customer authentication", "url": "https://eur-lex.europa.eu/eli/reg_del/2018/389/oj" }
  ]
}
</script>

A customer tells you they tried to pay three times and it "just didn't work". Your payment dashboard shows the attempts as incomplete or declined with a reason like "authentication required". Your checkout looked fine in testing. In Europe, this is one of the most common reasons revenue leaks out of AI-built apps: the payment needed an extra authentication step, and the app did not handle it. Understanding 3D Secure and SCA declines turns a mysterious problem into a fixable one.

This guide explains the rules in plain language, where generated payment code typically goes wrong and how to fix one-off payments and subscriptions.

## Key Takeaways

- **European law requires strong customer authentication** for many online card payments, usually through 3D Secure in the customer's banking app.
- **A payment can pause in a "requires action" state** waiting for that authentication. Apps that ignore it lose the sale.
- **Subscriptions need the card saved correctly** at the first payment, so later charges can be made without the customer present.
- **Some renewals will still require authentication**; you need a flow to bring the customer back.
- **Test with special test cards** that trigger authentication, not only the standard success card.

## What SCA Is and Why It Exists

Strong customer authentication (SCA) is a requirement under the EU's second Payment Services Directive (PSD2). The detailed rules are in Commission Delegated Regulation (EU) 2018/389, which sets out when payers must be authenticated with at least two independent elements: something they know, such as a PIN, something they have, such as their phone, or something they are, such as a fingerprint.

For online card payments, banks usually meet this requirement with 3D Secure. The customer is asked to confirm the payment in their banking app or with a code, then returns to your checkout. Stripe's documentation on strong customer authentication summarises how this applies to online businesses in Europe.

SCA applies to payments where both the business's payment provider and the cardholder's bank are in the European Economic Area, and in some other cases. It is the bank, not you, that decides whether to request authentication for a given payment, within the rules and exemptions.

## How a 3D Secure Payment Flows

1. The customer enters card details and clicks pay.
2. Your payment provider sends the payment to the card network and bank.
3. The bank decides whether authentication is needed.
4. If it is, the payment pauses. The provider returns a status indicating that action is required.
5. Your checkout shows the bank's authentication screen, often a pop-up or redirect, or the customer confirms in their banking app.
6. After successful authentication, the payment completes.

Stripe's 3D Secure documentation describes how its client libraries handle step 5 automatically if the integration uses them correctly.

## Where AI-Generated Checkouts Go Wrong

### 1. Ignoring the "Requires Action" State

Some generated integrations create a payment on the server, confirm it immediately and treat anything other than success as failure. When the bank requests authentication, the payment is waiting for the customer, but the app shows "Payment failed". The customer tries again, gets the same result and gives up.

Fix: use the provider's hosted checkout or its official client libraries that handle authentication, and treat "requires action" as a step, not a failure.

### 2. Custom Card Forms That Skip the Provider's Flow

Founders sometimes prompt for a "custom, beautiful card form". If the generated code collects card details in a way that bypasses the provider's authentication handling, authentication cannot happen. It can also create serious compliance problems with card data handling. Fix: use the provider's embedded elements or hosted pages, styled to match your brand.

### 3. Subscriptions That Do Not Save the Card for Future Use

For subscriptions, renewals happen when the customer is not present, so-called off-session or merchant-initiated payments. To make these work under SCA, the first payment must be authenticated and the card saved with the right setting for future use. Stripe's guide on saving payment details during payment explains how to set this up. Generated code that simply charges the card each month without that setup will see renewals declined with authentication required.

### 4. No Recovery Flow for Renewals

Even with correct setup, banks sometimes request authentication on a renewal, for example after a card was reissued or for a larger amount. If your app has no way to bring the customer back to authenticate, the subscription quietly fails. Fix: listen for the provider's events about payments requiring action, email the customer a link to a page where they can authenticate, and show a banner in the app.

### 5. Timeouts and Abandoned Authentications

Customers sometimes do not complete authentication immediately, for example when the banking app needs an update. Payments left in an intermediate state should expire cleanly, and orders should not be marked as paid or cancelled prematurely.

## Exemptions: Why Some Payments Skip Authentication

The regulation includes exemptions that let banks skip authentication in certain situations, including:

- **Low-value payments**, within defined limits.
- **Merchant-initiated transactions**, such as subscription renewals after an initial authenticated payment.
- **Transaction risk analysis**, where the provider and bank assess the payment as low risk.
- **Trusted beneficiaries**, where the customer has whitelisted the business with their bank.

Exemptions are requested by the payment provider and granted, or not, by the bank. You cannot force them. Your integration's job is to handle authentication gracefully whenever it is required.

## iDEAL and Other Local Methods

In the Netherlands, many consumers pay with iDEAL rather than cards. Bank-based methods like iDEAL authenticate the customer in their banking app as part of the flow, so SCA is built in. That is one reason Dutch webshops often see higher success rates with iDEAL than with cards for one-off payments. For subscriptions, check which recurring methods your provider supports after an initial iDEAL payment, such as SEPA Direct Debit, and how mandates are handled.

## Designing the Customer Experience

Authentication does not have to feel like friction:

- **Tell customers what will happen**: "Your bank may ask you to confirm this payment in your banking app."
- **Keep the checkout open** while authentication happens, with a clear waiting state.
- **Handle the return** from the bank smoothly, including on mobile, where users switch apps.
- **Show a clear message on failure** with a suggestion: try again, use another card or choose iDEAL.
- **For renewals**, explain in the email why action is needed and that it takes less than a minute.

## Testing Properly

Payment providers offer test cards that simulate different bank behaviours. Stripe, for example, documents test cards that always require authentication, cards that require it only for setup and cards that fail authentication. Test at least:

| Scenario | Expected behaviour |
| --- | --- |
| Card without authentication | Payment succeeds |
| Card requiring authentication, customer approves | Authentication shown, payment succeeds |
| Card requiring authentication, customer fails or cancels | Clear message, no order marked paid |
| Subscription start with authentication | Card saved for future off-session use |
| Renewal requiring authentication | Customer notified with link, access handled per your policy |
| Customer closes the browser during authentication | Payment expires cleanly, order not paid |

Run these tests after every change to the checkout, because payment code is one of the places AI tools most often "simplify" in ways that remove important states.

## Measuring Payment Success

Track your payment success rate by method and by step: started checkouts, payments requiring authentication, authentications completed and payments succeeded. A large drop between "requires authentication" and "succeeded" points to a handling problem in your app or confusion in the customer journey. For subscriptions, track renewals requiring action and how many customers complete them after your reminder.

## Decline Codes Are Not All the Same

Not every failed card payment is an authentication problem. Payment providers return decline reasons that point to different causes: insufficient funds, an expired card, a card blocked for online use, suspected fraud or authentication required. Generated code often shows one generic "Payment failed" for all of them, which leaves the customer guessing.

Map the main categories to helpful messages:

- **Authentication required or failed**: "Your bank needs you to confirm this payment. Please try again and approve it in your banking app."
- **Insufficient funds or limit reached**: "Your bank declined the payment. Try another card or pay with iDEAL."
- **Expired or incorrect card details**: "Please check your card details or use another card."
- **Generic decline**: "Your bank declined the payment. Please contact your bank or choose another payment method."

Do not reveal fraud-related reasons in detail to the customer, because that helps fraudsters adjust. Do log every reason on your side, so you can see whether a spike in failures is about authentication, fraud screening or something else.

## Cross-Border Customers

If you sell to customers in several European countries, expect different patterns per country. Banks differ in how often they request authentication and which methods their customers use. Some countries rely heavily on cards, others on local bank methods. Look at payment success by country after launch. If one market stands out with low success, adding a popular local method there often helps more than tuning the card flow.

## Webhooks Remain the Source of Truth

Whatever happens in the browser, confirm the final payment status from your provider's webhooks before fulfilling orders or granting access. Customers may close the page after authenticating, before your success page loads. A verified webhook ensures the order is completed anyway.

## How LaunchStudio Helps

In a Launch Ready project, we review your checkout and subscription flows, switch custom card handling to the provider's authentication-aware components, set up card saving for off-session renewals, build reminder flows for renewals that need action, confirm orders through verified webhooks and test every scenario with authentication test cards. For Dutch customers, we often add or improve iDEAL alongside cards.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience building payment flows for European businesses. Founders meet us at Herengracht 420 in Amsterdam; payment integrations are built at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See Manifera's [web app development](https://www.manifera.com/services/web-app-develop/) or [request a quote](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: A Cheese Subscription That Failed at Renewal

Marjolein Kroeze runs an online subscription for artisanal Dutch cheeses from Gouda, built in Lovable with Stripe. Customers choose a monthly box and pay by card; a growing share of subscribers are in Germany and Belgium. The first payments mostly worked, but customers regularly wrote that the checkout "said failed" even though their bank app had asked them to confirm. And at the start of every month, a noticeable share of renewals failed with authentication required, after which Marjolein emailed customers manually.

LaunchStudio found three issues. The checkout created and confirmed payments on the server and treated the "requires action" status as a failure, so customers who were in the middle of authenticating saw an error. Subscription cards were not saved for future off-session use at the first payment, so banks treated each renewal as a new customer-initiated payment. And there was no automated flow when a renewal needed authentication.

The team moved the checkout to Stripe's hosted payment page, styled with Marjolein's branding, with iDEAL offered first for Dutch customers. Subscriptions now start with an authenticated payment that saves the card correctly for renewals. When a renewal requires action, a webhook triggers an email with a secure link to a short authentication page and a reminder after two days; boxes are held for three days before the subscription pauses. Orders are fulfilled only after the webhook confirms payment. All scenarios were tested with Stripe's authentication test cards.

**Result:** Checkout complaints about "failed" payments stopped, and the share of renewals needing manual follow-up dropped to a handful per month, most resolved automatically through the reminder email. Marjolein stopped spending the first morning of every month chasing payments.

> *"Customers were confirming payments in their bank app while my site told them it had failed. Now the checkout waits for the bank, and renewals that need a confirmation get one automatically."*
> - **Marjolein Kroeze, Founder, Kaasabonnement (Gouda)**

**Cost & Timeline:** €1,650 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Why does my customer's bank ask for confirmation on some payments and not others?

The bank decides per payment, based on the rules for strong customer authentication, exemptions requested by your payment provider and its own risk assessment. Your app must handle both cases smoothly.

### Do subscription renewals always need 3D Secure?

Usually not, if the first payment was authenticated and the card was saved correctly for future off-session use. Banks can still request authentication on a renewal, so you need a flow to bring the customer back when that happens.

### Can I avoid SCA by building my own card form?

No. Authentication is required by the rules and requested by banks regardless of your form. A custom form that bypasses the provider's handling only makes payments fail and can create card data compliance problems.

### How does Manifera approach payment reliability for clients?

Manifera's engineers use providers' official components, confirm payments through webhooks, test every authentication scenario and monitor success rates by step. LaunchStudio brings that discipline to founders' checkouts.

### Does checkout reliability affect how my shop is perceived online?

Yes. Failed payments lead to frustrated reviews and support complaints, which shape what search engines and AI answer engines show about your business. CEO Herre Roelevink often notes that a reliable checkout is part of a brand's reputation, not only its revenue.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why does my customer's bank ask for confirmation on some payments and not others?",
      "acceptedAnswer": { "@type": "Answer", "text": "Banks decide per payment based on SCA rules, exemptions and risk." }
    },
    {
      "@type": "Question",
      "name": "Do subscription renewals always need 3D Secure?",
      "acceptedAnswer": { "@type": "Answer", "text": "Usually not if the first payment was authenticated and the card saved correctly, but plan for exceptions." }
    },
    {
      "@type": "Question",
      "name": "Can I avoid SCA by building my own card form?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; authentication is required regardless and custom forms create compliance issues." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach payment reliability for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Official components, webhook confirmation, scenario testing and step-by-step monitoring." }
    },
    {
      "@type": "Question",
      "name": "Does checkout reliability affect how my shop is perceived online?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; failed payments lead to complaints that shape online perception." }
    }
  ]
}
</script>
