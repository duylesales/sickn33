---
Title: "Subresource Integrity for Third-Party Scripts: Protecting Login and Checkout Pages From Supply Chain Attacks"
Keywords: subresource integrity for third-party scripts, sri hash integrity attribute, polyfill.io supply chain attack, pci dss 6.4.3 payment page scripts, third-party javascript security, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Subresource Integrity for Third-Party Scripts: Protecting Login and Checkout Pages From Supply Chain Attacks

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Subresource Integrity for Third-Party Scripts: Protecting Login and Checkout Pages From Supply Chain Attacks",
  "description": "How subresource integrity (SRI) protects AI-built apps from compromised third-party scripts: lessons from the polyfill.io incident, how integrity hashes and the crossorigin attribute work, when SRI cannot be used, self-hosting and bundling alternatives, inventories for payment pages under PCI DSS and monitoring script changes.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-08",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/subresource-integrity-third-party-scripts" },
  "citation": [
    { "@type": "CreativeWork", "name": "MDN Web Docs: Subresource Integrity", "url": "https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Subresource_Integrity" },
    { "@type": "CreativeWork", "name": "Sansec: Polyfill Supply Chain Attack", "url": "https://sansec.io/research/polyfill-supply-chain-attack" },
    { "@type": "CreativeWork", "name": "PCI Security Standards Council", "url": "https://www.pcisecuritystandards.org/" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet: HTTP Security Response Headers", "url": "https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP Secure Headers Project", "url": "https://owasp.org/projects/secure-headers-project" }
  ]
}
</script>

Subresource integrity for third-party scripts sounds like a niche browser feature, but it answers a very practical question: what happens to your users if a website you do not control starts serving different JavaScript tomorrow? Most apps built with Lovable, Bolt, v0 or Cursor load code from elsewhere: a chart library from a public CDN, a chat widget, an analytics tag, a font loader, a polyfill script copied from an old tutorial. Each of those scripts runs with the same power as your own code. It can read what users type into your login form, change the bank account on your checkout page or send session tokens to another server.

In June 2024 that risk became very concrete. The domain behind the popular polyfill.io service changed hands and, according to the security firm Sansec, began injecting malware into websites that embedded it. Sansec reported that more than 100,000 sites used the script. Website owners had changed nothing. Their pages simply loaded a file from a domain they trusted, and the file changed.

This guide explains how subresource integrity works, where it helps, where it cannot help, and what founders should do about third-party scripts, especially on login and payment pages.

## Key Takeaways

- **Every third-party script runs with full access to your page.** If its source is compromised, so is your app.
- **Subresource integrity (SRI) pins a script to an exact hash.** If the file changes, the browser refuses to run it.
- **SRI only works for static files.** Scripts that change by design, such as many analytics and chat loaders, cannot use it, which is exactly why the polyfill.io attack worked.
- **Prefer bundling or self-hosting** library code so it is part of your own build.
- **Keep an inventory of scripts on sensitive pages.** PCI DSS v4 requires payment page script inventories and integrity controls for merchants in scope.
- **Remove what you do not need.** The safest third-party script is one you do not load.

## How Supply Chain Attacks on Scripts Work

A web page can load JavaScript from any domain with a simple script tag. The browser does not know or care whether the file is the one you tested last month. Attackers exploit that in several ways:

- **Domain takeover or sale.** The owner of a script domain changes, and the new owner serves malicious code, as in the polyfill.io case.
- **CDN or account compromise.** Attackers gain access to the account that publishes a library and replace files.
- **Malicious package versions.** A script built from a compromised npm package is published to a public CDN.
- **Tag manager abuse.** Someone with access to a tag manager account adds a script to every page.

MDN's documentation on subresource integrity describes the core problem: if an attacker gains control of a third-party host, they can inject arbitrary malicious content into files or replace them completely. Your users' browsers will run it as if it were yours.

## How Subresource Integrity Works

SRI lets you add an `integrity` attribute to a script or stylesheet tag containing a cryptographic hash, such as SHA-384, of the exact file you expect. When the browser downloads the file, it computes the hash and compares. If they differ, the file is blocked.

Two details matter in practice:

1. **The crossorigin attribute.** For files from another origin, add `crossorigin="anonymous"`. MDN explains that SRI checks on cross-origin resources require CORS, and the server must allow it. Without the attribute, the check fails and the script is blocked.
2. **Versioned URLs.** SRI only makes sense with a URL that points to a fixed version, such as a library at version 3.2.1. If the URL serves "latest", the hash breaks as soon as a new version is published.

When you upgrade the library, you change the URL and the hash together. Many CDNs show the SRI hash next to each file, and command-line tools can generate hashes during your build.

## Where SRI Cannot Help

SRI requires that the file is the same for everyone, every time. Many third-party services do not work that way:

- **Polyfill services** generated different code depending on the visitor's browser. Sansec's report notes that polyfill.io's code was dynamically generated based on request headers, so an SRI hash could not be used with it, which is part of why so many sites were exposed.
- **Analytics and marketing tags** usually load a small loader script that fetches more code, which changes as the vendor updates it.
- **Chat widgets and support tools** update frequently and load additional resources.
- **Payment provider scripts**, such as hosted payment fields, are often deliberately unversioned so the provider can ship security fixes immediately.

For these, SRI is not an option. The protection comes from choosing trustworthy vendors, limiting where their scripts run, monitoring changes and using Content-Security-Policy to restrict which domains can load scripts and where data can be sent.

## Step 1: Make an Inventory

Open your app and list every script that loads from a domain other than your own. Check the HTML, the browser's network tab and any tag manager. For each script, note:

| Question | Why it matters |
| --- | --- |
| What does it do, and who owns it? | Scripts nobody can explain should be removed |
| On which pages does it load? | Login and payment pages need the strictest rules |
| Is the URL versioned and the file static? | Determines whether SRI is possible |
| Could it be bundled or self-hosted? | Removes the third-party dependency entirely |
| Who has access to change it, for example in a tag manager? | Access is part of the risk |

AI-generated code often leaves behind scripts from experiments: a carousel library no longer used, two analytics tools, an old font loader. Removing them is the cheapest security improvement you will make.

## Step 2: Bundle Libraries Instead of Linking Them

For open-source libraries such as chart tools, date pickers or UI components, the best option is to install them through npm and include them in your own build. Your bundler packages them with your code and serves them from your domain. You then control updates through your dependency process, ideally with lockfiles and automated update pull requests, and there is no runtime dependency on a public CDN.

Lovable, Bolt and v0 projects usually already use a bundler such as Vite or Next.js. If the AI added a CDN script tag for a library, ask it to replace the tag with an npm dependency, then test.

## Step 3: Use SRI for Static Files You Still Load Externally

Where you keep loading static files from a CDN, for example a large library you do not want in your bundle, add `integrity` and `crossorigin` attributes with the correct hash for the pinned version. Test in the browser console: an SRI failure shows a clear error. Add a check to your build or tests that fails if a script tag from an external domain lacks an integrity attribute, so new tags cannot slip in unnoticed.

## Step 4: Isolate Scripts From Sensitive Pages

Not every page needs every script. A marketing chat widget does not belong on your login page. Analytics on the checkout page is useful, but it means another vendor's code runs where users enter payment or personal details.

- Load third-party scripts only on the routes where they are needed.
- Keep login, password reset, payment and account settings pages as script-free as possible.
- Use hosted payment fields or redirect-based checkout from your payment provider, so card details are entered in the provider's frame rather than your page.

## Step 5: Restrict With Content-Security-Policy

CSP complements SRI. A policy that lists allowed script sources prevents a compromised script from loading additional code from unexpected domains, and `connect-src` limits where scripts can send data. CSP can also require integrity metadata for scripts in some configurations. The OWASP headers guidance covers CSP as one of the core response headers. Start in report-only mode and tighten over time.

## Payment Pages and PCI DSS v4

If you accept card payments, the Payment Card Industry Data Security Standard applies to you through your payment provider agreements. PCI DSS version 4 introduced requirements aimed at exactly this risk, published by the PCI Security Standards Council. Requirement 6.4.3 asks merchants to manage scripts on payment pages: keep an inventory with a justification for each script, confirm each is authorised and ensure its integrity. Requirement 11.6.1 asks for a mechanism to detect unauthorised changes to payment pages. These became mandatory in 2025.

How much of this applies depends on how you integrate payments. Fully redirected checkouts and some embedded integrations reduce your scope considerably, which is one reason to prefer them. Check your payment provider's guidance for your integration type, and if your page hosts any part of the payment form, treat the script inventory as mandatory, not optional.

## Step 6: Monitor for Changes

Scripts that cannot use SRI should still be watched:

- Collect CSP violation reports, which reveal unexpected script sources.
- Periodically fetch third-party scripts and compare them, or use a monitoring service that alerts on changes to your pages' scripts.
- Subscribe to security notices from the vendors you rely on.
- Review tag manager access regularly and remove people who no longer need it.

## What to Tell Customers and Auditors

B2B customers increasingly ask about third-party code in security questionnaires: which external scripts run in your app, who processes data through them and how you would notice if one changed. A short, honest document answers these questions well. List each external script, its purpose, the pages where it runs, whether it is pinned with SRI or bundled, and which vendor processes data through it. Add how often you review the list and who approves new scripts.

That same document doubles as part of your privacy documentation, because many third-party scripts process personal data, and as your PCI script inventory if you have one. Keeping one list for all three purposes is far easier than maintaining three separate ones.

## Testing Before Launch

- Load your login and checkout pages and list every external script in the network tab.
- Change one character in an SRI hash on staging and confirm the browser blocks the script.
- Check that the app still works when a non-essential third-party script fails to load, for example by blocking its domain in the browser.
- Confirm your CSP reports arrive and are readable.

## Common Mistakes With Third-Party Scripts

- Script tags from public CDNs for libraries that could be bundled.
- Unversioned "latest" URLs, which make SRI impossible.
- SRI attributes without `crossorigin`, causing silent breakage.
- Marketing and chat scripts loaded on login and payment pages.
- Tag manager access shared widely and never reviewed.
- Forgotten scripts from earlier experiments.

## How LaunchStudio Helps

In a Launch Ready project, we inventory every third-party script, bundle libraries into your build, add SRI where possible, remove scripts from sensitive pages, introduce CSP and set up change monitoring for what remains. For payment flows, we align your integration with your provider's recommended approach to keep PCI scope small.

LaunchStudio is backed by Manifera, a software development company with more than 11 years of experience, trusted by organisations such as Vodafone, TNO and CFLW. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Seven Scripts on the Checkout Page

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Alkmaar sells handmade furniture through a webshop built with Bolt. A payment provider review asks for a list of scripts on the checkout page. The founder discovers seven, including a polyfill loader copied from an old tutorial, two analytics tools, a chat widget, a heatmap tool and a library loaded from a public CDN with an unversioned URL.

The review removes the polyfill loader and one analytics tool, bundles the CDN library into the build, moves the chat widget and heatmap tool off checkout and account pages, switches to the payment provider's hosted fields, adds a CSP in report-only mode and documents the remaining scripts with owners and justifications.

**Result:** the checkout page loads two third-party scripts, both documented and justified, and the founder can answer the provider's questions in a single page.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically less than a week.

## Frequently Asked Questions

### (Scenario: a library loaded from a CDN) What does subresource integrity do?

It lets you add a hash of the expected file to a script or stylesheet tag. The browser computes the hash of what it downloads and blocks the file if it differs, so a changed or compromised file does not run.

### (Scenario: analytics and chat widgets) Can I use SRI for every third-party script?

No. SRI only works for files that never change at a given URL. Many analytics, chat and payment scripts change by design. For those, limit where they load, use CSP and monitor for changes.

### (Scenario: a webshop accepting cards) Do PCI DSS rules apply to scripts on my checkout page?

PCI DSS v4 includes requirements to inventory, authorise and ensure the integrity of scripts on payment pages and to detect unauthorised changes. Your scope depends on how you integrate payments, so check with your provider.

### (Scenario: an enterprise customer reviewing security) How does Manifera manage third-party code for clients?

Manifera's engineers bundle dependencies, pin versions, use SRI and CSP where possible, keep script inventories for sensitive pages and monitor changes. LaunchStudio applies the same approach to AI-built apps.

### (Scenario: an old tutorial snippet) Why was the polyfill.io incident so widespread?

The domain changed owners and began serving malicious code to sites that embedded it. Sansec reported more than 100,000 affected sites, and because the code was generated dynamically, SRI could not have been used to pin it.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What does subresource integrity do?",
      "acceptedAnswer": { "@type": "Answer", "text": "It blocks scripts or stylesheets whose content no longer matches the expected hash." }
    },
    {
      "@type": "Question",
      "name": "Can I use SRI for every third-party script?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, only static versioned files; use CSP, isolation and monitoring for dynamic scripts." }
    },
    {
      "@type": "Question",
      "name": "Do PCI DSS rules apply to scripts on my checkout page?",
      "acceptedAnswer": { "@type": "Answer", "text": "PCI DSS v4 requires script inventories, authorisation, integrity and change detection on payment pages in scope." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera manage third-party code for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Bundling, pinned versions, SRI, CSP, inventories and monitoring." }
    },
    {
      "@type": "Question",
      "name": "Why was the polyfill.io incident so widespread?",
      "acceptedAnswer": { "@type": "Answer", "text": "A changed domain owner served malware to over 100,000 sites, and dynamic code prevented SRI." }
    }
  ]
}
</script>
