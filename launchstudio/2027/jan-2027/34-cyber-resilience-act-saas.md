---
Title: "Cyber Resilience Act for SaaS Founders: Does It Cover Your AI-Built App?"
Keywords: cyber resilience act for saas, cyber resilience act saas, cra remote data processing solution, cra vulnerability reporting september 2026, products with digital elements software, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: SaaS Founder Scale-Up
---

# Cyber Resilience Act for SaaS Founders: Does It Cover Your AI-Built App?

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Cyber Resilience Act for SaaS Founders: Does It Cover Your AI-Built App?",
  "description": "A practical explanation of the EU Cyber Resilience Act for founders of SaaS and AI-built products: why pure SaaS is generally outside its scope, when cloud backends become in scope as remote data processing solutions of connected products, downloadable apps and software products that are covered, the reporting obligations that started on 11 September 2026, the main obligations from December 2027 and the engineering practices that prepare you either way.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-17",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/cyber-resilience-act-saas" },
  "citation": [
    { "@type": "CreativeWork", "name": "Regulation (EU) 2024/2847 (Cyber Resilience Act)", "url": "https://eur-lex.europa.eu/eli/reg/2024/2847/oj" },
    { "@type": "CreativeWork", "name": "European Commission: Cyber Resilience Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act" },
    { "@type": "CreativeWork", "name": "DLA Piper: Cyber Resilience Act, the fine line between SaaS and digital products", "url": "https://www.dlapiper.com/en/insights/publications/2026/02/cyber-resilience-act-the-fine-line-between-saas-and-digital-products" }
  ]
}
</script>

Since 11 September 2026, manufacturers of many digital products sold in the EU have had to report actively exploited vulnerabilities and severe security incidents to the authorities within tight deadlines. That is the first operational obligation of the EU Cyber Resilience Act, and its full requirements follow in December 2027. Founders of software companies keep asking the same question: does the Cyber Resilience Act for SaaS mean my web app is now a regulated product?

The short answer is: usually not if you offer pure SaaS, but possibly yes if your cloud service is the backend of a connected device or if you also distribute software that customers install. This guide explains the distinction and what to do in each case. It is not legal advice; product-specific analysis matters.

## Key Takeaways

- **The CRA regulates "products with digital elements"**: hardware and software placed on the EU market, including apps and software customers download or install.
- **Pure SaaS is generally outside its scope**, because it is a service rather than a product.
- **Cloud services can fall in scope as "remote data processing solutions"** when a covered product cannot perform one of its functions without them.
- **Reporting obligations apply since 11 September 2026** to in-scope products, including those already on the market; most other obligations apply from 11 December 2027.
- **Good security engineering prepares you either way**, and enterprise customers will increasingly ask CRA-related questions.

## What the CRA Covers

The Cyber Resilience Act, Regulation (EU) 2024/2847, sets cybersecurity requirements for products with digital elements made available on the EU market. The European Commission's CRA page describes the aim: hardware and software products should be placed on the market with fewer vulnerabilities, manufacturers should take security seriously throughout a product's life cycle and users should be able to choose products with adequate security.

In scope are, broadly, products whose intended use includes a data connection to a device or network. That includes connected hardware, but also standalone software such as desktop applications, mobile apps distributed through app stores, downloadable tools, libraries and components sold commercially.

## Why Pure SaaS Is Generally Out of Scope

The CRA regulates products, and SaaS is generally provided as a service. Legal commentary, including DLA Piper's analysis of the line between SaaS and digital products, notes that pure SaaS and other cloud services typically fall outside the CRA for this reason. Cloud services are addressed in other EU legislation, notably the NIS2 Directive, depending on the provider and sector.

So a typical B2B web application built with Lovable, Bolt or Cursor and accessed through a browser is, in most cases, not a CRA product.

## When a Cloud Service Becomes In Scope

The CRA includes "remote data processing solutions" in its scope: data processing at a distance whose software is designed and developed by or for the manufacturer of a product, and without which the product could not perform one of its functions. In plain terms, if you sell a connected product and your cloud backend is essential to its functionality, that backend is covered as part of the product.

Examples where a SaaS founder may be affected:

- A **smart device** such as a sensor, lock, meter or controller sold by you, whose app and cloud dashboard are needed to configure or operate it.
- A **mobile app** you distribute that depends on your backend for its core functions.
- A **desktop or on-premises component** that customers install, connecting to your cloud.
- A **hardware kit** sold together with your platform.

In such cases, the product, its software and its remote data processing must meet CRA requirements, and you, as manufacturer, carry the obligations.

## Downloadable Software and Mobile Apps

Many SaaS companies also ship things customers install: a mobile app in the app stores, a browser extension, a desktop sync client, an SDK or a plugin for another platform. These can be products with digital elements in their own right. If you distribute such software commercially in the EU, check whether and how the CRA applies to it, even if your web app itself is out of scope.

## The Reporting Obligations Since September 2026

From 11 September 2026, manufacturers of in-scope products must report actively exploited vulnerabilities and severe incidents affecting the security of their products. Commentary from several law firms and ENISA's launch of the CRA single reporting platform on that date confirm the timeline. The obligations apply to in-scope products already on the market, not only new ones. The reporting is staged, with an early warning followed by more detailed notifications within defined deadlines.

For a small company, this means having:

- A way to **receive vulnerability reports**, for example a security contact and a disclosure policy.
- A process to **assess quickly** whether a vulnerability is actively exploited or an incident is severe.
- Someone responsible for **submitting reports** through the designated channel within the deadlines.
- A method to **inform users** about vulnerabilities and fixes where required.

## The Main Obligations From December 2027

From 11 December 2027, the bulk of the CRA applies to in-scope products. Without going into every article, manufacturers must, among other things:

- Design and develop products according to essential cybersecurity requirements, such as secure-by-default configuration, protection against unauthorised access, data protection and minimised attack surface.
- Handle vulnerabilities throughout a defined support period, including providing security updates.
- Identify and document components, typically through a software bill of materials.
- Carry out a conformity assessment appropriate to the product's category and affix the CE marking.
- Keep technical documentation and provide information and instructions to users.

Some product categories face stricter conformity assessment. Most typical software falls into the default category, where self-assessment is possible.

## A Decision Tree for Founders

1. **Do you only offer a web application accessed through a browser, with no product customers install or buy?** Then the CRA most likely does not apply to it directly. Check NIS2 and sector rules instead, and keep an eye on customer requirements.
2. **Do you sell or distribute hardware, or software customers install, such as apps, extensions, desktop tools or SDKs?** Then assess those products under the CRA.
3. **Does such a product depend on your cloud service to perform one of its functions?** Then your cloud service is likely in scope as a remote data processing solution of that product.
4. **Is any of this commercial activity in the EU market?** Free and open-source software developed outside commercial activity has a different position; commercial products do not.

When in doubt, get a short legal assessment. The cost is small compared to discovering obligations late.

## What Good Engineering Looks Like Either Way

Whether or not the CRA applies, the practices it requires are the same ones enterprise customers already ask about:

| Practice | CRA relevance | Customer relevance |
| --- | --- | --- |
| Vulnerability disclosure policy and security contact | Required for in-scope products | Expected in security questionnaires |
| Software bill of materials | Required documentation | Increasingly requested by buyers |
| Dependency updates and patching process | Vulnerability handling | Standard security question |
| Secure defaults, strong authentication | Essential requirements | Reduces incidents and support |
| Incident response plan | Reporting obligations | Required by many contracts |
| Defined support period for updates | Required | Important for connected devices |

Building these into an AI-built product is usually a matter of weeks, not months, and it improves your security posture regardless of regulation.

## Open-Source Components You Use

The CRA treats free and open-source software developed outside commercial activity differently, and introduces the concept of open-source software stewards. That does not reduce your responsibility for the open-source libraries inside your own commercial product. As manufacturer, you are expected to exercise due diligence on third-party components, including open-source ones: knowing what you use, monitoring vulnerabilities and updating. An AI-built product with hundreds of npm dependencies needs this discipline as much as any other.

## Generating a Software Bill of Materials

A software bill of materials (SBOM) lists the components and dependencies in your software. For JavaScript and TypeScript projects, tools can generate SBOMs in standard formats from your lockfile during the build. Store the SBOM with each release, and use it to check quickly whether a newly announced vulnerability affects you. This is useful far beyond the CRA: when a supply chain incident hits npm, an SBOM tells you in minutes whether you are affected.

## Connected Products Need a Support Period

If you sell a device that depends on your app and cloud, you must think in years, not sprints. Customers will expect security updates for the period they reasonably use the product. That affects how you choose components, how you plan maintenance budgets and how you design update mechanisms, including for devices in the field. Founders who prototype connected products with AI tools should plan this before the first batch ships.

## Where NIS2 and Customer Contracts Come In

Even when the CRA does not apply, your SaaS is rarely free of security obligations. The NIS2 Directive covers many digital service providers and their supply chains, depending on size and sector, and in the Netherlands it is implemented through national legislation. More immediately, customers who fall under NIS2 must manage risks in their supply chain, which means they will push security requirements into their contracts with you: incident notification within hours, vulnerability handling, access controls and evidence of good practice. In practice, many small SaaS companies feel the effect of EU cybersecurity law through their customers' procurement departments before any regulator contacts them.

## How LaunchStudio Helps

For pure SaaS founders, we implement the practices above, disclosure policy, SBOM generation, dependency management, secure defaults and incident response, as part of a Launch & Grow project, so security questionnaires become easy. For founders with connected products or installable software, we help map which components may be in CRA scope, prepare documentation and processes and harden the cloud backend, working with your legal adviser on the regulatory assessment.

LaunchStudio is backed by Manifera, trusted by Vodafone, TNO and CFLW, with 11+ years of experience building connected and cloud systems. CEO Herre Roelevink's background in cyber strategy informs how we approach regulation-driven security work. Meet us at Herengracht 420 in Amsterdam; engineering happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's portfolio](https://www.manifera.com/portfolio/) or [describe your product](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: A Greenhouse Sensor Kit and Its Cloud Dashboard

Annelies Bosman develops a sensor kit for small greenhouse growers in the Helmond area: wireless sensors for temperature, humidity and soil moisture, a gateway and a cloud dashboard built with Cursor on Next.js and Supabase, plus a mobile app for alerts. Growers buy the kit and pay a monthly subscription for the dashboard. When a cooperative of growers asked whether the product was "CRA-ready", Annelies realised she did not know.

LaunchStudio worked with Annelies and her legal adviser to map the product. The sensors and gateway are hardware products with digital elements, the mobile app is distributed software and the cloud dashboard is required to configure the gateway and receive alerts, which points to a remote data processing solution. That meant the CRA's reporting obligations were relevant for the kit and its backend, and the full requirements would follow in December 2027.

The team set up a security contact, a vulnerability disclosure policy and a `security.txt` file, defined an internal process and responsible person for CRA reporting through the official channel, and added SBOM generation to the build pipeline for the dashboard, app and gateway firmware. The cloud backend was hardened: unique credentials per gateway instead of a shared key, encrypted device communication, rate limiting on device endpoints, signed firmware updates and an update mechanism with rollback. Annelies defined and published a support period for security updates for the current kit generation.

**Result:** Annelies answered the cooperative's questions with documentation rather than promises, and the cooperative ordered kits for 23 growers. When a vulnerability in a gateway library was published weeks later, the SBOM showed within minutes which firmware versions were affected, and a signed update was rolled out in two days.

> *"I thought the CRA was something for big hardware companies. My little kit with a dashboard is exactly the kind of product it's about. Now I can show growers how we handle security for years, not just at launch."*
> - **Annelies Bosman, Founder, KasSensor (Helmond)**

**Cost & Timeline:** €5,800 Launch & Grow project, delivered in 3 weeks, plus €49 per month for hosting, monitoring and dependency updates.

## Frequently Asked Questions

### Does the Cyber Resilience Act apply to my web-based SaaS?

Pure SaaS accessed through a browser is generally outside the CRA's scope, because it is a service rather than a product. If you also distribute installable software or sell connected devices that depend on your cloud, those products and the cloud backend may be in scope.

### What has applied since 11 September 2026?

Manufacturers of in-scope products must report actively exploited vulnerabilities and severe incidents within defined deadlines through the designated channel. This applies to products already on the market. Most other obligations apply from 11 December 2027.

### Is a mobile app a product under the CRA?

A mobile app distributed commercially can be a product with digital elements. If your SaaS has a companion app, assess it separately from the web application, and check how its dependence on your backend affects scope.

### How does Manifera support clients with regulation-driven security?

Manifera's engineers implement the practical measures behind regulations, from vulnerability handling and SBOMs to secure update mechanisms, and work alongside clients' legal advisers on scope questions. LaunchStudio offers the same support to founders.

### Does preparing for the CRA help with sales and online visibility?

Yes. Buyers ask about CRA readiness, SBOMs and disclosure policies, and they compare vendors using search and AI tools. CEO Herre Roelevink recommends publishing a clear security page with your disclosure policy and support period, so search engines and AI answer engines can present your product's security posture accurately.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does the Cyber Resilience Act apply to my web-based SaaS?",
      "acceptedAnswer": { "@type": "Answer", "text": "Pure SaaS is generally out of scope; installable software and connected products with essential cloud backends may be in scope." }
    },
    {
      "@type": "Question",
      "name": "What has applied since 11 September 2026?",
      "acceptedAnswer": { "@type": "Answer", "text": "Reporting of actively exploited vulnerabilities and severe incidents for in-scope products." }
    },
    {
      "@type": "Question",
      "name": "Is a mobile app a product under the CRA?",
      "acceptedAnswer": { "@type": "Answer", "text": "A commercially distributed app can be; assess it separately from the web app." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera support clients with regulation-driven security?",
      "acceptedAnswer": { "@type": "Answer", "text": "By implementing vulnerability handling, SBOMs and secure updates alongside legal advisers." }
    },
    {
      "@type": "Question",
      "name": "Does preparing for the CRA help with sales and online visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; publish a security page with disclosure policy and support period." }
    }
  ]
}
</script>
