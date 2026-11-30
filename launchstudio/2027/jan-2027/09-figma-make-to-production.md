---
Title: "Figma Make to Production: What a Designer's Prototype Still Needs"
Keywords: figma make to production, figma make supabase, figma make publish app, designer prototype to production, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Agency / Freelancer (White-Label Partner)
---

# Figma Make to Production: What a Designer's Prototype Still Needs

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Figma Make to Production: What a Designer's Prototype Still Needs",
  "description": "A guide for design studios and freelance designers who build functional prototypes in Figma Make and are asked to ship them: what Figma Make produces, its Supabase and hosted backend options, the gaps between a prototype and a production app, how to scope the handover with clients and how a white-label engineering partner fits in.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-05",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/figma-make-to-production" },
  "citation": [
    { "@type": "CreativeWork", "name": "Figma Help: Add a backend to a functional prototype or web app", "url": "https://help.figma.com/hc/en-us/articles/32640822050199" },
    { "@type": "CreativeWork", "name": "Supabase: Create a Supabase backend using Figma Make", "url": "https://supabase.com/blog/figma-make-support-for-supabase" },
    { "@type": "CreativeWork", "name": "W3C: Web Content Accessibility Guidelines (WCAG) 2.2", "url": "https://www.w3.org/TR/WCAG22/" }
  ]
}
</script>

Designers have always been asked, "Can we click through it?" With Figma Make, the answer is now "yes, and it works". A prompt turns a design into a functional web app, and with a backend connected it can save data, log people in and look ready to launch. Then the client asks the question that changes the project: "So when can we go live?" Moving from Figma Make to production is a different job from making a prototype, and studios that understand the gap can turn it into their most profitable work instead of their riskiest.

This article is written for design studios and freelance designers who want to say yes to that question without becoming an engineering firm overnight.

## Key Takeaways

- **A Make prototype proves the experience**; production makes it safe, reliable and owned by the client.
- **Seven gaps** usually remain: data security, full authentication flows, server-side business logic, payments and email, ownership, accessibility and operations.
- **Scope production as its own phase** with a fixed price, separate from design.
- **Design authority stays with the studio**: no visible change without designer approval.
- **Decide on hosting and account ownership early**, before the app grows.
- **White-label engineering** lets studios keep the client and the margin without hiring backend engineers.

## What Figma Make Gives You

Figma Make generates a working web application from prompts and design context inside Figma. According to Figma's help centre, you can add a backend in two ways: connect Supabase, or use Figma's hosted Payload backend. Supabase's own announcement describes Figma Make creating Supabase tables, authentication and functions from prompts. Figma's documentation also explains that API keys belong in the environment variable settings rather than in the chat, and that publishing deploys your app to Figma's hosted infrastructure, together with the Payload backend when you use that option.

For a client presentation or a user test, that is remarkable. For a product that real customers will depend on, it is a starting point.

## The Seven Gaps Between a Make Prototype and a Product

### 1. Data Security

Generated Supabase setups often start with permissive rules so the prototype works. Before launch, every table needs Row Level Security policies that reflect who may read and write what. A museum member should see their own membership, not everyone's. An admin role should exist explicitly, not as "whoever knows the URL".

### 2. Authentication Flows Beyond Login

Login works in the demo. Production needs password reset, email confirmation, session expiry, account deletion, perhaps social login and protection against brute-force attempts. Each of these has edge cases that generated code rarely covers completely.

### 3. Business Logic in the Right Place

Prices, discounts, availability and permissions calculated in the browser can be changed by the user. Production apps move these rules to the server, in Supabase functions or an API, and treat the browser as untrusted.

### 4. Payments and Email

If the product charges money, payments need verified webhooks, receipts, refunds and a way for customers to manage subscriptions. Transactional email needs a proper sending domain with authentication records, or confirmations land in spam.

### 5. Hosting, Domains and Ownership

Figma-hosted publishing is convenient. For a client product, ask early: who owns the hosting account, the domain, the database and the code? Can the app be exported and run elsewhere if the client changes tools or the studio relationship ends? Clients increasingly ask these questions in procurement, and so do their lawyers.

### 6. Accessibility

Designers know accessibility better than most developers, but generated code can still miss semantics: buttons that are divs, missing labels, focus traps in modals, colour contrast in hover states. The W3C's WCAG 2.2 is the reference, and for many consumer-facing services in the EU the European Accessibility Act now makes accessibility a legal expectation, not a preference.

### 7. Operations

Who is notified when the app is down? Where are backups and have they been restored once? What happens when a dependency has a security update? A prototype has no answers to these questions. A product must.

## Code Patterns Engineers Usually Change

When we open a Figma Make export or repository, a few patterns appear again and again. None of them are mistakes in a prototype; all of them need attention in production.

**Data fetched directly from components.** Each screen talks to the database on its own, often with slightly different queries for the same data. In production we consolidate these into a small data layer, which makes permissions easier to review and caching possible.

**Optimistic assumptions about the user.** Code that assumes a user is always logged in, always has a profile row and always belongs to one organisation. Real users sign up halfway, abandon onboarding and come back months later.

**Hard-coded content.** Opening hours, prices, membership types and legal texts written directly into components. Clients will want to change them without a developer, so they move into configuration or an admin screen.

**No loading or error states.** The prototype shows the happy path. Production needs states for slow connections, empty lists, failed saves and expired sessions, designed in the studio's visual language.

**Large single files.** Generated screens can grow into very long components. We split them along the lines of the design system, so future changes, by people or by AI tools, touch less code.

**Missing tests.** We add end-to-end tests for the critical journeys, such as sign-up, purchase and booking, so the design can keep evolving without breaking the flows the client depends on.

Sharing this list with your client is also useful. It explains, in concrete terms, why production is a phase and not a button.

## How to Talk About the Gap With Clients

Clients see a working app and assume it is 90% done. The most valuable thing a studio can do is reframe the conversation honestly, early and in business terms.

A useful framing: "The prototype proves the experience. Production makes it safe, reliable and yours." Then list the seven areas above, with what each means for the client:

- **Security**: "Members' personal data is protected and only visible to the right people."
- **Authentication**: "People can reset passwords and delete accounts without contacting you."
- **Business logic**: "Prices and discounts cannot be changed by a clever user."
- **Payments and email**: "Money and receipts work, every time."
- **Ownership**: "You own the code, data and accounts."
- **Accessibility**: "Everyone can use it, and you meet legal expectations."
- **Operations**: "Someone notices problems before your customers do."

Clients rarely object to these when they understand them. They object to surprises after launch.

## Scoping the Production Phase

Treat production as a separate phase with its own scope and price. A practical structure:

| Phase | Owner | Output |
| --- | --- | --- |
| Experience design and prototype | Studio | Figma designs, Make prototype, user test results |
| Production readiness review | Engineering partner | List of gaps, risks and fixed-price quote |
| Production build | Engineering partner, studio reviews UI | Secured, tested app on client-owned accounts |
| Launch and handover | Both | Live app, documentation, access transferred |
| Ongoing care | Engineering partner, optional | Monitoring, updates, small changes |

Expect the production readiness review to take a few days, and present its findings to the client in the same language you use for design reviews: what the user would experience if each gap stayed open, and what it costs to close it. Clients approve production budgets much faster when they can picture the risk.

Keep design authority with the studio throughout. The engineering partner's job is to keep the interface you designed, not to redesign it.

## Keeping the Design Intact

The biggest fear designers have about handing over is that engineers will "simplify" the interface. A good production partner does the opposite: keeps the frontend, changes only what is unsafe or broken underneath, and asks before altering anything visible. Agree on a rule such as "no visible change without designer approval" in writing.

It also helps to extract design tokens, such as colours, spacing and typography, into a shared configuration so later changes stay consistent across screens.

## Should You Stay on Figma's Hosting?

It depends on the product. Figma-hosted publishing can be fine for internal tools, campaign microsites and early pilots. For products with paying customers, regulated data or long lifespans, most clients prefer an app running on accounts they own, such as their own Supabase project and hosting. Decide with the client before building further, because the move is easier at 10 screens than at 60.

## Pricing and Margins for Studios

White-label production work can be a strong revenue line for studios. You keep the client relationship and the design work, an engineering partner delivers the production phase under your brand, and you add a margin for coordination and quality control. The client gets one supplier and one invoice; you avoid hiring backend engineers you cannot keep busy.

What makes it work is clarity: a fixed price for the production phase, a clear list of what is included and a partner who signs an NDA and works under your name.

## A Pre-Launch Checklist for Studio Projects

1. RLS enabled and tested on every table.
2. Password reset, email confirmation and account deletion working.
3. Prices and permissions enforced server-side.
4. Secrets only in environment settings, none in the code.
5. Payments with verified webhooks and test cases for failures.
6. Sending domain authenticated for transactional email.
7. Accounts, domain and repository owned by the client.
8. Keyboard navigation, labels and contrast checked against WCAG 2.2.
9. Monitoring, backups and a restore test in place.
10. Handover documentation and a support plan agreed.

## How LaunchStudio Works With Studios

"Freelancer of bureau? Wij werken ook als jouw stille productiepartner." That line on our website describes exactly this model. LaunchStudio works as the silent production partner for design studios and freelancers: your branding, our engineering. We review the Make prototype, give you a fixed-price quote you can present to your client, build on client-owned accounts and hand over documentation in your name.

LaunchStudio is backed by Manifera, trusted by Vodafone, TNO and CFLW, with 11+ years of experience and 120+ engineers. You meet us in Amsterdam at Herengracht 420; production work happens at Manifera's development centre on Pho Quang Street in Ho Chi Minh City, with a hub on Tras Street in Singapore. See Manifera's [web app development](https://www.manifera.com/services/web-app-develop/) work or [send us your prototype link](https://launchstudio.eu/#contact) for free advice.

## Real example

### An AI-Native Founder in Action: A Studio Ships a Museum Membership App Under Its Own Name

Yasmina Bouzid runs a five-person design studio in Rotterdam that designs digital experiences for cultural institutions. For a regional museum, the studio designed a membership app in Figma and built a functional prototype in Figma Make, connected to Supabase: members could sign up, choose a membership type, see their digital pass and book exhibition time slots. The museum loved it and asked to launch before its spring exhibition.

Yasmina knew her team could not secure, test and operate the app. A review by LaunchStudio confirmed the gaps: every table was readable by any logged-in user, membership prices were calculated in the browser, there was no password reset, time-slot booking could be overbooked by simultaneous requests and the Supabase project sat on the studio's own account.

Working white-label under Yasmina's studio name, LaunchStudio moved the project to a Supabase organisation owned by the museum, wrote RLS policies for members, staff and administrators, moved pricing and slot reservations into database functions with proper locking, added Mollie payments with verified webhooks, password reset and account deletion, fixed keyboard navigation and labels in the booking flow and set up monitoring and backups. Every visible change went to Yasmina's team for approval first. Handover documents carried the studio's branding.

**Result:** The app launched two weeks before the exhibition opened. In its first month it handled 1,900 membership sign-ups and several thousand time-slot bookings without overbooking. The museum signed a care agreement with the studio, which subcontracts operations to LaunchStudio.

> *"We design the experience, LaunchStudio makes it real behind the scenes, and our client sees one team. That's turned prototypes from a risk into our best-paid work."*
> - **Yasmina Bouzid, Creative Director, Studio Maaslicht (Rotterdam)**

**Cost & Timeline:** €3,800 fixed-price white-label production project, delivered in 2.5 weeks, plus €49 per month for managed hosting and monitoring resold by the studio.

## Frequently Asked Questions

### Can a Figma Make app be used in production as it is?

For low-risk uses, such as internal tools or campaign pages, sometimes yes. For products with personal data, payments or many users, it needs security policies, server-side logic, complete authentication flows, accessibility checks and operations before launch.

### Do I have to leave Figma's hosting to go to production?

Not necessarily, but for client products most teams prefer accounts the client owns, so code, data and hosting stay under their control. Decide early, because moving later is more work.

### Will the engineering partner change my design?

A good partner keeps your interface and only changes what is unsafe or broken underneath, with your approval for anything visible. Manifera's teams have worked alongside design agencies on enterprise projects for years, and LaunchStudio follows the same "designer has final say on visuals" rule.

### How does Herre Roelevink see the role of designers in AI-built products?

CEO Herre Roelevink sees designers moving closer to working software, which he considers good news. In his view, the challenge is no longer turning ideas into software but providing the architecture and security that let those products mature, which is where an engineering partner fits.

### Does a production rebuild affect SEO for the client's site?

It can improve it. Production builds can add server rendering or pre-rendering, correct metadata, structured data and fast load times, which help search engines and AI answer engines read and cite the pages. Plan redirects if any URLs change.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can a Figma Make app be used in production as it is?",
      "acceptedAnswer": { "@type": "Answer", "text": "Sometimes for low-risk uses; products with data, payments or many users need hardening first." }
    },
    {
      "@type": "Question",
      "name": "Do I have to leave Figma's hosting to go to production?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not necessarily, but client-owned accounts are usually preferred for client products." }
    },
    {
      "@type": "Question",
      "name": "Will the engineering partner change my design?",
      "acceptedAnswer": { "@type": "Answer", "text": "A good partner keeps the interface and asks approval for any visible change." }
    },
    {
      "@type": "Question",
      "name": "How does Herre Roelevink see the role of designers in AI-built products?",
      "acceptedAnswer": { "@type": "Answer", "text": "Designers move closer to working software; architecture and security are where engineering partners fit." }
    },
    {
      "@type": "Question",
      "name": "Does a production rebuild affect SEO for the client's site?",
      "acceptedAnswer": { "@type": "Answer", "text": "It can improve it through rendering, metadata, structured data and speed; plan redirects." }
    }
  ]
}
</script>
