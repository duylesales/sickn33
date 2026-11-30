---
Title: "SMS Pumping Fraud: Protecting Phone Verification From a Costly Attack"
Keywords: sms pumping fraud, sms toll fraud otp, artificially inflated traffic sms, supabase phone auth abuse, twilio verify fraud guard, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: SaaS Founder Scale-Up
---

# SMS Pumping Fraud: Protecting Phone Verification From a Costly Attack

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SMS Pumping Fraud: Protecting Phone Verification From a Costly Attack",
  "description": "How SMS pumping fraud, also called artificially inflated traffic, turns phone verification and one-time codes into a billing attack on growing apps: how the scheme works, early warning signs, country permissions, rate limits by number, prefix and IP, CAPTCHA before sending, provider fraud controls, spend caps, conversion monitoring, alternatives to SMS and what to do when an attack is in progress.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-11",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/sms-pumping-fraud" },
  "citation": [
    { "@type": "CreativeWork", "name": "Twilio: What is SMS pumping fraud?", "url": "https://www.twilio.com/docs/glossary/what-is-sms-pumping-fraud" },
    { "@type": "CreativeWork", "name": "Twilio Docs: Verify Fraud Guard", "url": "https://www.twilio.com/docs/verify/preventing-toll-fraud/sms-fraud-guard" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Phone Login", "url": "https://supabase.com/docs/guides/auth/phone-login" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Multifactor Authentication", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html" }
  ]
}
</script>

Your SMS bill for the month is usually around €40. One Thursday morning you get an alert from your provider: €1,900 spent overnight. Your sign-up numbers look normal. Your phone verification page has been sending thousands of one-time codes to numbers in countries where you have no customers, and none of those codes were ever entered. You have just been hit by SMS pumping fraud, and you will probably pay the bill.

Phone verification feels like a security feature. Without the right controls, it is also an open tap connected to your credit card. This guide explains how the scheme works and how to close the tap without making sign-up painful for real users.

## How SMS Pumping Works

SMS pumping, also called artificially inflated traffic or SMS toll fraud, exploits how text messages are paid for. When your app sends an SMS, you pay your provider, who pays carriers along the route to the destination. In some routes, parties along the chain receive a share of that termination fee. Twilio's explanation of SMS pumping fraud describes how fraudsters collude with or operate such parties, then use bots to trigger large volumes of messages to number ranges they benefit from.

Your app is not hacked in the traditional sense. It does exactly what it was designed to do: send a code when someone enters a phone number. The attacker simply enters thousands of phone numbers.

Targets are any feature that sends SMS on demand:

- Sign-up phone verification.
- Login with one-time SMS codes.
- "Send me the app link" forms.
- Two-factor authentication setup.
- Appointment reminders that can be triggered from a public form.

## Why AI-Built Apps Are Exposed

Lovable, Bolt and similar tools make phone authentication easy. Supabase, for example, supports phone login with SMS providers, as its documentation explains. A few prompts and you have a working flow. What generated code rarely adds:

- Restrictions on which countries can receive messages.
- Rate limits per phone number, number prefix or IP address.
- A bot challenge before a message is sent.
- Monitoring of how many codes are actually used.
- A spending cap.

The result is a public endpoint that sends paid messages to any number on the planet, as fast as a script can call it.

## Early Warning Signs

Attacks usually leave clear patterns, if you look:

- **Sudden spikes** in verification requests, often at night in your time zone.
- **Destinations in countries** where you have no customers.
- **Sequential or similar numbers**, such as many numbers sharing a prefix and differing only in the last digits.
- **Very low conversion**: codes sent but almost never entered.
- **Repeated resend requests** for the same number.
- **New accounts that never complete onboarding.**

The single most useful metric is the verification conversion rate: the share of sent codes that are successfully verified. For real users it is typically high. During an attack it collapses.

## Layer 1: Allow Only the Countries You Serve

The most effective control is geographic. If your product serves the Netherlands, Belgium and Germany, there is no reason to send verification SMS to dozens of other countries. Most SMS providers let you enable messaging only for specific countries in their console. Configure that first.

If you have international users, allow countries gradually based on real demand, and apply stricter limits to destinations with higher fraud rates or costs. Review the list every quarter.

## Layer 2: Rate Limits on Several Dimensions

Limit requests in your own backend, before calling the SMS provider:

| Dimension | Example rule |
| --- | --- |
| Per phone number | A few codes per hour, with increasing delays for resends |
| Per number prefix | Alert or block when many numbers in one range are requested |
| Per IP address | A small number of verification requests per hour |
| Per device or session | One active verification at a time |
| Global | Alert when total requests exceed your normal peak |

Supabase Auth has its own rate limits for SMS; review and tighten them for your expected volume. If you send SMS from your own functions, implement limits there with a simple counter table or a rate-limiting service.

## Layer 3: Challenge Before You Send

Put a bot challenge in front of the "send code" button. Invisible or low-friction CAPTCHA services make automated requests far more expensive for attackers while staying almost invisible for real users. Show the challenge always for SMS sends, or at least when risk signals rise, for example a new IP, an unusual country or high global volume.

## Layer 4: Use Your Provider's Fraud Controls

Providers have seen these attacks at scale and offer specific defences. Twilio, for example, documents Fraud Guard for its Verify product, which aims to block suspected SMS pumping automatically. Other providers offer similar features under different names. Enable them, understand what they block and monitor their reports. They are a strong layer, not a replacement for your own limits.

## Layer 5: Cap the Spend

Set billing alerts and, where the provider supports it, spending limits or automatic recharge caps. An attack that stops at €100 because your account ran out of prepaid balance is an annoyance; one that runs on automatic top-ups all night is a financial hit. Configure alerts at levels well below what would hurt, and send them to a phone, not just an inbox nobody reads at night.

## Layer 6: Question Whether You Need SMS at All

SMS is expensive, can be intercepted through SIM swapping and is a common fraud target. The OWASP Multifactor Authentication Cheat Sheet discusses the weaknesses of SMS as a second factor compared to authenticator apps and hardware-backed methods.

Alternatives for common use cases:

- **Sign-up verification**: verify email first; ask for a phone number later only if needed, for example for delivery.
- **Login**: passwords with breached-password checks, magic links or passkeys.
- **Two-factor authentication**: authenticator apps or passkeys as the default, SMS only as a fallback.
- **Account recovery**: recovery codes or verified email, with SMS only for users without alternatives.

Every SMS you do not need to send is one that cannot be pumped.

## Layer 7: Make Verification Steps Expensive for Bots

Small design choices raise the cost of automation:

- Require an account or a verified email before allowing a phone verification.
- Delay resends with increasing waiting times.
- Expire codes quickly and limit the number of attempts per code.
- Validate phone numbers properly, rejecting impossible formats and number types such as premium ranges.

## Monitoring That Catches It in Minutes

Build a small dashboard or alert set:

1. SMS sent per hour, with an alert at a multiple of your normal peak.
2. Verification conversion rate per hour, with an alert when it drops sharply.
3. SMS by destination country, with an alert for new countries.
4. Spend per day, with an alert at a fixed threshold.

These alerts take an afternoon to set up and are the difference between losing tens of euros and losing thousands.

## When an Attack Is Happening

1. **Stop the bleeding**: temporarily disable SMS for affected countries, or disable phone verification entirely and fall back to email.
2. **Tighten limits and challenges** before re-enabling.
3. **Contact your SMS provider** quickly. Some providers review fraudulent traffic and may offer credits or adjustments, though nothing is guaranteed.
4. **Review accounts created during the attack** and remove fake ones.
5. **Record what happened**, the cost and the changes made, for your own learning and for any discussion with the provider.

## Common Mistakes in Generated Phone Flows

Reviewing phone verification code produced by AI tools, we see the same mistakes again and again:

- **The send endpoint is callable without any session**, so a script can hit it directly without loading your page.
- **The rate limit lives only in the frontend**, for example a disabled button for 30 seconds, which a script ignores entirely.
- **Resend is unlimited**, so one number can receive dozens of codes.
- **Phone numbers are not normalised**, so `+31 6 12345678` and `0612345678` count as different numbers for rate limiting.
- **Codes never expire** or allow unlimited guesses, turning a cost problem into a security problem as well.
- **Errors from the SMS provider are ignored**, so a provider blocking suspicious traffic shows up as a confusing failure for real users instead of an alert for you.

Each of these is a small fix on its own. Together they decide whether an attack costs you twenty euros or two thousand.

## Explaining It to Your Team and Investors

If you have co-founders or investors, explain the risk in business terms: phone verification is a feature with a variable cost that outsiders can trigger. Put a monthly budget on it, show the controls that keep it within budget and report the conversion metric alongside other product metrics. Treating it as a cost line rather than a technical detail makes it far more likely that the controls stay in place as the product grows.

## A Note on Costs and Pricing Models

SMS prices vary widely by destination country, and some providers charge per verification attempt rather than per message. Check the pricing model for your provider and destinations, and include SMS costs in your unit economics. If verification costs are significant per new user, that is another reason to make SMS optional or a later step.

## A Minimum Setup for Launch Week

If you are launching soon and cannot do everything, do these five things before go-live: restrict SMS to the countries you serve, put a server-side limit on codes per number and per IP, add a bot challenge before sending, replace automatic top-ups with a capped balance and set a spend alert to your phone. That covers most of the risk in an afternoon, and the rest can follow in the first weeks after launch.

## How LaunchStudio Helps

In a Launch & Grow project we review every place your app sends SMS, configure country permissions and provider fraud controls, add multi-dimensional rate limits and bot challenges, introduce spending alerts and a conversion dashboard, and redesign flows so SMS is used only where it adds real value. With the €49 monthly care plan, alerts reach us as well as you.

Behind LaunchStudio is Manifera's team of 120+ seasoned engineers, who have built authentication and messaging for clients with millions of users, including telecom-scale work in Manifera's portfolio for clients such as Vodafone. Meet the team at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's portfolio](https://www.manifera.com/portfolio/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Carpool App That Texted Half the World

Okan Yilmaz built a carpooling app for commuters travelling between Arnhem, Nijmegen and business parks along the A12, using Bolt with Supabase Auth phone login and an SMS provider. Riders and drivers verify their phone number at sign-up so they can contact each other on the day. Normal volume was around 25 verification messages a day.

Over one weekend, the app sent more than 11,000 SMS messages to numbers in several countries outside Europe. Fewer than 0.5% of the codes were entered. The SMS provider's balance was set to top up automatically, and the weekend cost more than the app's entire monthly hosting and tooling budget.

LaunchStudio first disabled SMS outside the Netherlands, Belgium and Germany in the provider console and switched off automatic top-ups in favour of a capped prepaid balance with alerts. The team then moved sign-up to email verification first, with phone verification requested only before a rider's first trip. Phone verification now sits behind an invisible bot challenge and per-number, per-prefix and per-IP limits enforced in an Edge Function, with increasing resend delays and code expiry after five minutes. The provider's fraud protection feature was enabled, and a dashboard shows SMS volume, destination countries and verification conversion with alerts to Okan's phone.

**Result:** A second attempt two weeks later sent fewer than 30 messages before being blocked, and the conversion alert fired within twenty minutes. Monthly SMS costs dropped below their original level because fewer users needed phone verification at sign-up.

> *"I added phone verification to make the app safer. I didn't realise I'd built a machine that sends paid messages to anyone who asks. Now it only sends them where my riders actually live."*
> - **Okan Yilmaz, Founder, Spitsmaatje (Arnhem)**

**Cost & Timeline:** €3,100 Launch & Grow project, delivered in 9 working days with country restrictions applied on day one, plus €49 per month for monitoring.

## Frequently Asked Questions

### Can I get my money back after an SMS pumping attack?

Sometimes. Contact your provider immediately and document the attack. Some providers review fraudulent traffic and may offer partial credits, but there is no guarantee. Prevention through country restrictions, limits and spending caps is far more reliable.

### Is SMS verification still a good idea?

It has legitimate uses, such as confirming a contact number for deliveries or meetings. For login and two-factor authentication, authenticator apps, passkeys and email-based methods are usually safer and cheaper. Use SMS where it is genuinely needed, with controls.

### Do CAPTCHAs annoy real users?

Modern challenges are often invisible for normal users and only interrupt suspicious traffic. Placing one in front of the "send code" button costs real users a second at most and makes automated attacks much more expensive.

### How does Manifera approach messaging costs in larger systems?

Manifera's engineers treat outbound messages as a cost and an attack surface: they restrict destinations, rate-limit every trigger and monitor conversion and spend. LaunchStudio applies the same approach to founder apps.

### Can an SMS pumping attack affect my product's reputation?

It can if your sending number or brand is associated with spam, or if fake accounts flood your platform. CEO Herre Roelevink advises founders to treat any public action that costs money as something attackers will automate, which protects both the budget and the brand that search engines and AI answer engines associate with you.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can I get my money back after an SMS pumping attack?",
      "acceptedAnswer": { "@type": "Answer", "text": "Sometimes, by contacting the provider quickly, but prevention is far more reliable." }
    },
    {
      "@type": "Question",
      "name": "Is SMS verification still a good idea?",
      "acceptedAnswer": { "@type": "Answer", "text": "For specific needs yes; authenticator apps, passkeys and email are usually better for login." }
    },
    {
      "@type": "Question",
      "name": "Do CAPTCHAs annoy real users?",
      "acceptedAnswer": { "@type": "Answer", "text": "Modern challenges are mostly invisible and cost real users a second at most." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach messaging costs in larger systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "By restricting destinations, rate-limiting triggers and monitoring conversion and spend." }
    },
    {
      "@type": "Question",
      "name": "Can an SMS pumping attack affect my product's reputation?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; treat any public action that costs money as something attackers will automate." }
    }
  ]
}
</script>
