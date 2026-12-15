---
Title: "The EU Withdrawal Button: Adding the Mandatory Online Withdrawal Function to Your App"
Keywords: eu withdrawal button, withdrawal function directive 2023/2673, withdraw from contract here button, right of withdrawal online, consumer withdrawal webshop saas, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# The EU Withdrawal Button: Adding the Mandatory Online Withdrawal Function to Your App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "The EU Withdrawal Button: Adding the Mandatory Online Withdrawal Function to Your App",
  "description": "What the EU withdrawal button means for webshops and consumer SaaS built with Lovable, Bolt, v0 or Cursor: the withdrawal function added to the Consumer Rights Directive by Directive (EU) 2023/2673, applying from 19 June 2026, its labelling and confirmation steps, the acknowledgement on a durable medium and how to build it with refunds and subscriptions.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-21",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/eu-withdrawal-button" },
  "citation": [
    { "@type": "CreativeWork", "name": "Directive (EU) 2023/2673 amending Directive 2011/83/EU", "url": "https://eur-lex.europa.eu/eli/dir/2023/2673/oj" },
    { "@type": "CreativeWork", "name": "Directive 2011/83/EU on consumer rights", "url": "https://eur-lex.europa.eu/eli/dir/2011/83/oj" },
    { "@type": "CreativeWork", "name": "Autoriteit Consument & Markt (ACM)", "url": "https://www.acm.nl/nl" },
    { "@type": "CreativeWork", "name": "Stripe Docs: Cancel subscriptions", "url": "https://docs.stripe.com/billing/subscriptions/cancel" }
  ]
}
</script>

The EU withdrawal button is a new requirement that many webshop and consumer app founders have not yet built. Consumers in the EU have long had a right to withdraw from most online purchases within 14 days. What changed is how easy you must make it. Directive (EU) 2023/2673 added a new article to the Consumer Rights Directive requiring traders who conclude distance contracts through an online interface to offer a withdrawal function: a clearly labelled button that lets consumers withdraw online, followed by a confirmation step and an acknowledgement. Member States had to apply these rules from 19 June 2026.

If you sell to consumers through a webshop or app built with Lovable, Bolt, v0 or Cursor, the AI tool almost certainly did not add this function, because it did not exist when most templates were written. This guide explains what the rule requires in practical terms and how to build it. Always check your national implementation and get legal advice for your specific situation.

## Key Takeaways

- **The withdrawal function applies to distance contracts concluded through an online interface**, such as webshops, apps and consumer subscriptions, where a right of withdrawal exists.
- **The function must be clearly labelled**, with wording such as "withdraw from contract here" or an equally unambiguous phrase in the relevant language.
- **It must be available throughout the withdrawal period**, prominently displayed and easy to access.
- **Consumers provide or confirm basic details**: their name, details identifying the contract and how they want to receive confirmation.
- **A separate confirmation step**, labelled for example "confirm withdrawal", submits the withdrawal.
- **You must acknowledge receipt on a durable medium**, such as an email, stating the content and the date and time of the withdrawal, without undue delay.

## Background: The Right of Withdrawal

The Consumer Rights Directive, Directive 2011/83/EU, gives consumers buying at a distance, such as online, a right to withdraw from the contract within 14 days without giving a reason, with exceptions such as personalised goods, sealed hygiene products once unsealed and digital content where the consumer agreed to immediate performance and acknowledged losing the right. Traders must inform consumers about this right before the contract and provide a model withdrawal form.

In practice, withdrawing often meant finding an email address, writing a message or downloading a PDF form. Directive 2023/2673, adopted mainly to update rules on financial services contracts concluded at a distance, also inserted a new Article 11a into the Consumer Rights Directive that applies far more widely: it requires a withdrawal function for contracts concluded through an online interface.

## What the Withdrawal Function Must Do

Based on the new Article 11a, the function has a defined structure:

| Element | Requirement in practical terms |
| --- | --- |
| Label | "Withdraw from contract here" or a corresponding unambiguous formulation, in the language of the interface |
| Availability | Continuously available throughout the withdrawal period |
| Visibility | Prominently displayed and easily accessible on the online interface |
| Consumer details | Allows the consumer to provide or confirm their name, details identifying the contract and the electronic means for receiving confirmation |
| Confirmation step | A function labelled "confirm withdrawal" or similarly unambiguous wording, which submits the statement |
| Acknowledgement | The trader confirms receipt without undue delay on a durable medium, including the content of the withdrawal and the date and time of submission |

The aim is simple: withdrawing should be as easy as buying. A consumer who clicked "pay now" should not need to search for an email address to withdraw.

## Who Needs It

The function is relevant if:

- You sell goods or services to consumers in the EU.
- The contract is concluded through your website, app or another online interface.
- The consumer has a right of withdrawal for that contract.

That covers most webshops selling physical goods and many consumer subscriptions and services concluded online. Purely business-to-business sales are outside consumer law. Where an exception removes the right of withdrawal entirely, such as personalised products, there is nothing to withdraw from, but make sure you apply exceptions correctly and inform consumers about them before purchase.

## Where to Place the Button

The rule requires the function to be prominent and easily accessible throughout the withdrawal period. Common placements that meet this intent:

- **In the customer account**, on each order or subscription that is still within the withdrawal period.
- **In the footer of the website**, linking to a withdrawal page that works for guests too, because not every buyer has an account.
- **In the order confirmation email**, with a link to the withdrawal page.

Guest checkouts need special attention. A guest has no login, so the withdrawal page must let them identify the contract, for example with an order number and the email address used, without making the process harder than necessary.

## Building the Flow

A straightforward implementation in an AI-built app:

1. **Withdrawal page.** A page or modal reached via the "withdraw from contract here" button. For logged-in users, pre-fill their name and list eligible orders or subscriptions. For guests, ask for name, order number and email.
2. **Eligibility check on the server.** Confirm that the order belongs to this consumer and is within the withdrawal period. If it is not eligible, explain why clearly rather than hiding the button.
3. **Optional partial selection.** For orders with several items, let the consumer choose which items they withdraw from.
4. **Confirmation step.** A second button labelled "confirm withdrawal" submits the statement. Do not add extra steps, surveys or retention offers that make withdrawal harder.
5. **Record the withdrawal.** Store the content, timestamp, order reference and consumer details in your database.
6. **Send the acknowledgement.** Email the consumer immediately with the content of their withdrawal and the date and time it was submitted. An email counts as a durable medium.
7. **Trigger the follow-up.** Notify your team, create a return label or instructions for goods and start the refund process.

## Refunds and Returns After Withdrawal

The Consumer Rights Directive already sets the rules for what happens after withdrawal: the trader refunds payments received, including standard delivery costs, without undue delay and within 14 days of being informed of the withdrawal, using the same means of payment unless agreed otherwise. For goods, the trader may withhold the refund until the goods are received back or the consumer provides proof of sending them, whichever comes first.

Connect your withdrawal flow to your payment provider:

- Record the withdrawal immediately, so the 14-day refund deadline can be tracked.
- When the return is received or proven, issue the refund through Stripe, Mollie or your provider, ideally automatically.
- Send a refund confirmation email.

## Subscriptions and Digital Services

For consumer subscriptions concluded online, the withdrawal period usually starts when the contract is concluded. If the consumer expressly requests that the service starts during the withdrawal period, they may owe a proportionate amount for what was provided before withdrawing, provided you informed them correctly. In your app:

- Show the withdrawal button on new subscriptions during the withdrawal period.
- When a consumer withdraws, cancel the subscription in your billing system, for example by cancelling immediately in Stripe, and refund the appropriate amount.
- Keep withdrawal separate from normal cancellation. Cancelling a subscription for the future, after the withdrawal period, is a different action with different consequences, although both should be easy.

## Common Design Pitfalls

Regulators across the EU pay close attention to interfaces that make leaving harder than joining. Avoid:

- Hiding the button behind several menu levels or only in the footer of a single page.
- Requiring a login for guest purchases or forcing account creation to withdraw.
- Adding "Are you sure?" loops, mandatory surveys or discount offers before the confirmation.
- Using vague labels such as "manage order" instead of clear withdrawal wording.
- Not sending an acknowledgement, or sending one without the date and time.

In the Netherlands, the Autoriteit Consument & Markt (ACM) supervises consumer protection rules and publishes guidance for businesses on online sales and consumer rights.

## Language and Wording

The label must be unambiguous in the language of your interface. If your shop is in Dutch, the button should use clear Dutch wording with the same meaning as "withdraw from contract here", and the confirmation step should be equally clear. If you serve customers in several languages, translate both labels and the acknowledgement email properly, rather than relying on an automatic translation that may produce vague wording. Check your national implementation for any prescribed wording.

## Testing the Withdrawal Flow

Test the function from the consumer's perspective:

- As a guest, withdraw from an order using only the order number and email.
- As a logged-in customer, withdraw from one item in a multi-item order.
- Try to withdraw after the withdrawal period and confirm the message is clear.
- Confirm the acknowledgement email arrives with the correct content, date and time.
- Check that refunds are triggered and tracked against the 14-day deadline.
- Test on mobile, where buttons are most easily hidden.

## Data You Should Keep, and for How Long

Each withdrawal creates a record that may matter later, for example if a consumer disputes a refund or a regulator asks how you handle withdrawals. Store at least the order or contract reference, the consumer's name and contact details as submitted, the items withdrawn from, the date and time of submission, the date the acknowledgement was sent and the date and amount of the refund. Keep these records for as long as you need them for accounting and possible disputes, in line with your retention policy, and no longer.

Because withdrawal records contain personal data, protect them like other customer data: restrict admin access, avoid copying them into spreadsheets and include them in your records of processing.

## Measuring Withdrawals

Once the function is live, track how many orders are withdrawn and why, if customers choose to say. Do not make a reason mandatory, but an optional field after the confirmation can provide useful insight. A sudden rise in withdrawals for a specific product may indicate a quality issue, misleading photos or delivery problems, which is valuable information for a growing shop.

## Common Mistakes With the EU Withdrawal Button

- Assuming the old model withdrawal form is enough.
- Building the button only for logged-in users.
- Mixing withdrawal with cancellation flows full of retention offers.
- Forgetting to record the timestamp and send a durable acknowledgement.
- Failing to link withdrawal to refunds, so the 14-day deadline is missed.
- Using unclear labels in translated versions of the shop.

## How LaunchStudio Helps

LaunchStudio adds a compliant withdrawal function to your AI-built webshop or consumer app: a clearly labelled button for account holders and guests, server-side eligibility checks, a simple confirmation step, recorded withdrawals, automatic acknowledgement emails and integration with refunds and subscription cancellation in Stripe or Mollie. Your lawyer confirms the wording and national details; we make sure the flow works.

LaunchStudio is powered by Manifera, which has delivered more than 160 software projects for clients across Europe and Asia, including e-commerce platforms. Our engineers work from Manifera's development centre on Pho Quang Street in Ho Chi Minh City, with client contact through Herengracht 420 in Amsterdam. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Withdrawals by Email Only

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Groningen sells sustainable kitchenware through a Bolt-built webshop with guest checkout and Mollie payments. The terms say customers can withdraw by emailing support within 14 days. Withdrawal emails arrive in a shared inbox, refunds are processed manually and some are late. The founder learns about the withdrawal function requirement from a webshop association newsletter.

The team adds a clearly labelled withdrawal button in the footer, in order confirmation emails and in customer accounts. Guests identify their order with the order number and email address. A confirmation step submits the withdrawal, which is stored with a timestamp, and an acknowledgement email goes out immediately. Return instructions are generated automatically, and a refund is triggered through Mollie when the return is registered, with a dashboard showing the remaining days for each pending refund.

**Result:** withdrawals take a minute for customers, every request is acknowledged and recorded and refunds are tracked against the legal deadline.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: a webshop selling to consumers) What is the EU withdrawal button?

It is the withdrawal function required by a new Article 11a in the Consumer Rights Directive, added by Directive 2023/2673. It lets consumers withdraw from online contracts through a clearly labelled button and confirmation step, applying from 19 June 2026.

### (Scenario: designing the flow) What must the withdrawal function include?

A button labelled "withdraw from contract here" or equivalent, a way to provide or confirm name, contract details and contact details, a "confirm withdrawal" step and an acknowledgement on a durable medium with the date and time.

### (Scenario: guest checkout) Do guests need access to the withdrawal function?

Yes. The function must be easily accessible throughout the withdrawal period, so guests should be able to identify their order without creating an account.

### (Scenario: building consumer platforms) How does Manifera build consumer-facing e-commerce features?

Manifera's engineers build checkout, account, refund and notification flows integrated with payment providers. LaunchStudio applies this to AI-built webshops and apps.

### (Scenario: refunds after withdrawal) How quickly must I refund after a withdrawal?

Under the Consumer Rights Directive, without undue delay and within 14 days of being informed, although for goods you may wait until they are returned or proof of sending is provided.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the EU withdrawal button?",
      "acceptedAnswer": { "@type": "Answer", "text": "The online withdrawal function required by Article 11a of the Consumer Rights Directive from 19 June 2026." }
    },
    {
      "@type": "Question",
      "name": "What must the withdrawal function include?",
      "acceptedAnswer": { "@type": "Answer", "text": "A clear label, consumer and contract details, a confirm step and a durable acknowledgement." }
    },
    {
      "@type": "Question",
      "name": "Do guests need access to the withdrawal function?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, it must be easily accessible without forcing account creation." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build consumer-facing e-commerce features?",
      "acceptedAnswer": { "@type": "Answer", "text": "Checkout, account, refund and notification flows integrated with payment providers." }
    },
    {
      "@type": "Question",
      "name": "How quickly must I refund after a withdrawal?",
      "acceptedAnswer": { "@type": "Answer", "text": "Within 14 days of being informed, possibly after goods are returned." }
    }
  ]
}
</script>
