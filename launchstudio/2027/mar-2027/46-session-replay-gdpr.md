---
Title: "Session Replay and GDPR: Recording User Sessions Without Recording Too Much"
Keywords: session replay and gdpr, session recording privacy, posthog session replay masking, sentry replay privacy, hotjar clarity gdpr consent, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Session Replay and GDPR: Recording User Sessions Without Recording Too Much

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Session Replay and GDPR: Recording User Sessions Without Recording Too Much",
  "description": "How to use session replay under GDPR in apps built with Lovable, Bolt, v0 or Cursor: what replay tools capture, consent under ePrivacy rules, legal basis and transparency, masking inputs and text in PostHog and Sentry, network data, sampling, retention, sub-processors and a safe configuration checklist.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-24",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/session-replay-gdpr" },
  "citation": [
    { "@type": "CreativeWork", "name": "PostHog Docs: Session replay privacy controls", "url": "https://posthog.com/docs/session-replay/privacy" },
    { "@type": "CreativeWork", "name": "Sentry Docs: Session Replay privacy", "url": "https://docs.sentry.io/platforms/javascript/session-replay/privacy/" },
    { "@type": "CreativeWork", "name": "Microsoft Clarity documentation", "url": "https://learn.microsoft.com/en-us/clarity/" },
    { "@type": "CreativeWork", "name": "Directive 2002/58/EC on privacy and electronic communications", "url": "https://eur-lex.europa.eu/eli/dir/2002/58/oj" },
    { "@type": "CreativeWork", "name": "EDPB Guidelines 05/2020 on consent", "url": "https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en" },
    { "@type": "CreativeWork", "name": "GDPR Article 6: Lawfulness of processing", "url": "https://gdpr-info.eu/art-6-gdpr/" }
  ]
}
</script>

Session replay and GDPR is a combination many founders only think about after they have already switched replay on. Tools such as PostHog, Sentry Session Replay, Hotjar and Microsoft Clarity let you watch how real users move through your app: where they click, where they hesitate, where they rage-click on a broken button. For a founder trying to understand why users drop out of an onboarding flow built with Lovable or Bolt, that insight is extremely valuable. It is also one of the most privacy-sensitive things you can add to a website, because a replay can capture names, email addresses, messages, health information, payment details and anything else a user types or sees.

This guide explains how session replay works, which European rules apply and how to configure replay so you learn what you need without recording more than you should. It is general guidance; your privacy adviser should confirm the approach for your product.

## Key Takeaways

- **Session replay can capture everything on screen and every input**, unless masking prevents it.
- **Replay scripts usually store or access information on the user's device**, which under ePrivacy rules generally requires consent unless strictly necessary.
- **You also need a GDPR legal basis**, transparency and a clear purpose.
- **Mask by default**: inputs, text and media where they may contain personal data, applied in the browser before data is sent.
- **Limit scope**: sample sessions, exclude sensitive pages and keep retention short.
- **Treat the replay provider as a sub-processor**, with a DPA and a known processing location.

## What Session Replay Actually Records

Despite the name, most tools do not record video. They capture changes to the page structure, the DOM, plus mouse movements, clicks, scrolls and inputs, then rebuild the session in a player. Depending on configuration, they can also capture console logs and network requests, including request and response bodies.

That means a replay can contain:

- Text displayed on screen, such as names, addresses, messages and account details.
- Text typed into forms, including search queries, support messages and free-text answers.
- Images and documents displayed in the app.
- Data in network requests, such as API responses containing customer records.

In an AI-built SaaS for HR, healthcare, finance or education, these may include special category data or data about children.

## The Two Legal Layers

### ePrivacy: access to the user's device

The ePrivacy Directive, Directive 2002/58/EC, requires consent for storing information on, or accessing information from, a user's device, unless it is strictly necessary for a service the user explicitly requested. Session replay tools typically use cookies, local storage or similar techniques to identify sessions. Replay is rarely strictly necessary for the service itself, so in most cases consent is needed before the script runs. National implementations, such as the Dutch Telecommunications Act, apply this rule locally.

### GDPR: processing personal data

Separately, recordings contain personal data, so you need a GDPR legal basis under Article 6, a clear purpose, transparency in your privacy notice and appropriate safeguards. Where consent is required for the device access anyway, many businesses use consent as the basis for replay too. The EDPB's consent guidelines describe what valid consent requires: freely given, specific, informed, unambiguous and as easy to withdraw as to give.

## Mask by Default, in the Browser

The most important technical safeguard is masking that happens in the user's browser, so sensitive data never reaches the replay provider.

| Tool | Default behaviour described in documentation | What you should still do |
| --- | --- | --- |
| PostHog | Masks input elements by default, because inputs are highly likely to contain sensitive text; privacy controls run in the browser so masked data is never sent | Keep input masking on; add text masking for sensitive areas; block sensitive pages |
| Sentry Session Replay | Masks all text content and blocks media elements by default on the client before sending; offers mask, block and ignore classes | Keep defaults unless the site has no personal data; test masking after UI changes |
| Microsoft Clarity | Provides masking modes and documentation for privacy settings | Choose the strictest practical masking mode and configure consent |

Sentry's documentation adds an important warning: before enabling replay in production, verify the masking configuration, because changes to settings or UI frameworks can affect what is captured. PostHog notes that if you turn off default input masking, you should at minimum keep password masking on.

AI-generated setups often copy a quick-start snippet that disables masking "so the replays are useful". That trades a small convenience for a large privacy risk.

## Configure Network and Console Capture Carefully

Network capture is the hidden risk. A replay tool that records API responses can capture full customer records even when the screen is masked. Unless you need network details for debugging:

- Keep network body capture off.
- If you need it, capture only headers or specific endpoints, and scrub personal data with the tool's filtering hooks before data leaves the browser. Sentry, for example, provides hooks to modify or drop recording events, including network requests, before they are sent.
- Never capture authentication headers or tokens.

## Limit Scope: Pages, Users and Sampling

You rarely need every session from every page:

- **Exclude sensitive pages** such as account settings, payment pages, messaging, health or HR data entry and admin areas.
- **Sample sessions**, for example a small percentage, or only sessions with errors, which also reduces cost.
- **Record only after consent** and stop recording when consent is withdrawn.
- **Avoid recording logged-in areas with sensitive content** unless there is a strong reason and strong masking.
- **Exclude internal and test users**, or mark them, so you do not mix test data with real behaviour.

## Retention, Access and Sub-Processors

- **Retention**: keep recordings only as long as needed for analysis, often weeks rather than months. Configure automatic deletion in the tool.
- **Access**: restrict who in your team can view replays. Support staff may need some access; contractors and interns rarely do.
- **Sub-processors**: list the replay provider in your sub-processor list, sign its DPA and check where recordings are stored. Many providers offer EU data hosting.
- **Requests**: be ready to find and delete a user's recordings when they exercise their rights, which is easier if recordings are linked to an internal user ID rather than an email address.

## Transparency

Your privacy notice should explain that you use session replay, for what purpose, which provider, what is masked, how long recordings are kept and how users can opt out. Your consent banner should describe replay in plain words, not hidden inside a vague "analytics" category. Users who understand that you record anonymised interactions to fix usability problems are far more likely to accept than users who later discover they were recorded.

## A Safe Configuration Checklist

1. Load the replay script only after consent for that purpose.
2. Keep default masking for inputs and text; never disable password masking.
3. Block media and sensitive components, such as message threads and documents.
4. Exclude sensitive pages entirely.
5. Disable network body capture, or scrub it in the browser.
6. Sample sessions or record only errors.
7. Set short retention and restricted access.
8. Use EU hosting where available and sign the DPA.
9. Update the privacy notice and sub-processor list.
10. Test by recording your own session with realistic data and reviewing what was captured.

## Handling Data Subject Requests for Recordings

Users have the right to access and delete their personal data, and recordings are no exception. Prepare for these requests before they arrive:

- **Link recordings to an internal user ID** rather than an email address, so you can find a user's sessions without exposing more identifiers to the replay provider.
- **Know how to search and delete** sessions per user in your tool's interface or API, and test it once.
- **Decide what you provide on an access request.** Usually a description of the recordings and the data involved is more useful and safer than sending raw replays, but follow your adviser's guidance.
- **Delete recordings when an account is deleted**, either through an automated hook or a documented manual step.
- **Respect withdrawal of consent**: stop recording immediately and, where appropriate, delete existing sessions.

Recording anonymous visitors before login makes requests harder, because you cannot always link sessions to a person. Another reason to keep scope narrow.

## Children, Employees and Other Sensitive Groups

Some groups deserve extra care. If your app is used by children, recording their sessions is difficult to justify. If your B2B customers' employees use your app, their employer may have its own policies about monitoring, and employees may not feel free to refuse consent. In both cases, consider disabling replay for these users entirely, or limiting it to aggregated heatmaps and event analytics. When you sell to businesses, mention in your documentation whether and how replay is used, so customers can include it in their own privacy information to staff.

## Testing What Your Tool Really Captures

Configuration screens can be misleading, and AI-generated code may initialise the replay script in more than one place. After every change, create a test account, fill in forms with realistic fake data, visit sensitive pages and then review the recording as your team would see it. Check that inputs are masked, excluded pages do not appear and network data is absent or scrubbed. Repeat this after major interface changes, because new components may not inherit masking rules.

## When Not to Use Session Replay

For some products, the safest answer is not to record sessions at all: apps dealing with health, children, legal matters or confidential business data, where even masked recordings may reveal sensitive context. Alternatives include event-based product analytics, short user interviews, moderated usability tests and error monitoring without replay.

## Getting Real Value From Fewer Recordings

Founders often record everything because they are not sure what they are looking for. A more focused approach gives better insight with less data:

- **Start with a question**, such as "why do users abandon step three of onboarding?", and record only sessions that reach that step.
- **Combine replay with product analytics.** Use funnels to find where users drop out, then watch a small number of relevant sessions.
- **Record errors and rage clicks**, which point directly to broken or confusing parts of the interface.
- **Review recordings in short sessions** with the person who will fix the problem, then delete or let them expire.
- **Stop recording a flow** once you have answered the question.

Ten well-chosen recordings usually teach more than a thousand random ones, and they carry far less privacy risk.

## Common Mistakes With Session Replay and GDPR

- Loading replay before consent.
- Disabling default masking to make replays "more useful".
- Capturing network responses with customer data.
- Recording admin, payment or messaging pages.
- Keeping recordings indefinitely.
- Omitting the replay provider from the privacy notice and sub-processor list.

## How LaunchStudio Helps

LaunchStudio configures session replay in your AI-built app so it answers your product questions without capturing sensitive data: consent-gated loading, strict masking, excluded pages, scrubbed or disabled network capture, sampling, retention and access controls and updated privacy documentation. We test the setup with realistic data and show you exactly what is recorded.

LaunchStudio is powered by Manifera, whose 120+ engineers build applications that process personal data for European clients. Manifera's regional office on Tras Street in Singapore and its development centre in Ho Chi Minh City work with its Amsterdam base at Herengracht 420. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Replays Full of Patient Notes

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in The Hague runs a scheduling and notes tool for independent dieticians, built with Lovable and Supabase. To understand onboarding problems, the founder added session replay with masking disabled, following a quick-start guide, and enabled network capture to debug API errors. While reviewing a replay, the founder realises it shows a client's dietary notes and medical conditions in full.

The fix removes replay from all logged-in pages that show client information, re-enables default masking, disables network body capture, loads the script only after consent, records onboarding pages for new accounts only with sampling, sets 30-day retention, deletes existing recordings, switches to the provider's EU hosting and updates the privacy notice and sub-processor list.

**Result:** the founder still sees where new users get stuck during onboarding, while client health information is no longer recorded.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: adding replay to a SaaS) Do I need consent for session replay?

Usually yes. Replay scripts typically store or access information on the user's device, which under ePrivacy rules requires consent unless strictly necessary, and replay rarely is.

### (Scenario: configuring PostHog or Sentry) What should be masked in session recordings?

At least all inputs, and text or media that may contain personal data. Masking should happen in the browser before data is sent, which PostHog and Sentry support by default.

### (Scenario: debugging API errors) Is it safe to capture network requests in replays?

Only with care. Network responses often contain customer data. Disable body capture or scrub data in the browser, and never capture authentication tokens.

### (Scenario: needing privacy-aware analytics) How does Manifera approach analytics in client projects?

Manifera's engineers implement analytics with consent, masking, data minimisation and short retention. LaunchStudio applies this to AI-built apps.

### (Scenario: a health-related app) Should I use session replay in apps with sensitive data?

Often not on pages showing sensitive data. Consider excluding those pages, or using event analytics and usability testing instead.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do I need consent for session replay?",
      "acceptedAnswer": { "@type": "Answer", "text": "Usually yes, because replay accesses the device and is rarely strictly necessary." }
    },
    {
      "@type": "Question",
      "name": "What should be masked in session recordings?",
      "acceptedAnswer": { "@type": "Answer", "text": "All inputs and any text or media with personal data, masked in the browser." }
    },
    {
      "@type": "Question",
      "name": "Is it safe to capture network requests in replays?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only with scrubbing; disable body capture where possible." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach analytics in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "With consent, masking, minimisation and short retention." }
    },
    {
      "@type": "Question",
      "name": "Should I use session replay in apps with sensitive data?",
      "acceptedAnswer": { "@type": "Answer", "text": "Often not on sensitive pages; use alternatives." }
    }
  ]
}
</script>
