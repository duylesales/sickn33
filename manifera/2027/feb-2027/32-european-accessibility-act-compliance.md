---
title: "European Accessibility Act Compliance for Web Shops, Apps and SaaS: WCAG 2.2 in Practice"
keywords: "european accessibility act compliance, wcag 2.2 compliance, accessible web development, digital accessibility audit, en 301 549"
buyer_stage: "Awareness"
target_persona: "Head of Digital / Product Owner"
---

# European Accessibility Act Compliance for Web Shops, Apps and SaaS: WCAG 2.2 in Practice

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "European Accessibility Act Compliance for Web Shops, Apps and SaaS: WCAG 2.2 in Practice",
  "description": "A practical guide to European Accessibility Act compliance for digital products: which products and services are covered, the link with EN 301 549 and WCAG, what WCAG 2.2 requires in practice, common accessibility failures, auditing, design systems, development practices, testing with automated tools and assistive technologies, accessibility statements, procurement and a roadmap for existing products.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-16",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/european-accessibility-act-compliance"},
  "about": [{"@type": "Legislation", "name": "European Accessibility Act"}, {"@type": "Thing", "name": "Web Content Accessibility Guidelines"}],
  "citation": [
    {"@type": "CreativeWork", "name": "European Commission: European Accessibility Act", "url": "https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en"},
    {"@type": "CreativeWork", "name": "W3C: WCAG 2.2", "url": "https://www.w3.org/TR/WCAG22/"},
    {"@type": "CreativeWork", "name": "W3C WAI: WCAG overview", "url": "https://www.w3.org/WAI/standards-guidelines/wcag/"},
    {"@type": "CreativeWork", "name": "ETSI EN 301 549", "url": "https://www.etsi.org/deliver/etsi_en/301500_301599/301549/03.02.01_60/en_301549v030201p.pdf"},
    {"@type": "CreativeWork", "name": "WebAIM Million", "url": "https://webaim.org/projects/million/"},
    {"@type": "CreativeWork", "name": "Digitoegankelijk", "url": "https://www.digitoegankelijk.nl/"}
  ]
}
</script>

Since 28 June 2025, the European Accessibility Act has applied across the European Union. For many companies selling online, it changed accessibility from a nice-to-have into a legal requirement. Online shops, consumer banking services, e-books, ticketing and passenger transport services, electronic communications and a range of consumer devices must now meet accessibility requirements, with national authorities responsible for enforcement in each member state.

Yet many websites and apps remain hard or impossible to use for people with disabilities. The WebAIM Million project, which analyses the home pages of a million popular websites every year, consistently finds detectable accessibility errors on the vast majority of them, most commonly low contrast text, missing alternative text for images, empty links and missing form labels. These are not exotic problems. They are basic issues that good design and development practices prevent. This guide explains what the European Accessibility Act means for digital products, how WCAG 2.2 translates into concrete work and how to make an existing product accessible without stopping all other development.

## Key Takeaways

- **The European Accessibility Act applies from 28 June 2025** to a defined set of products and services, including e-commerce for consumers.
- **Technical requirements are aligned with EN 301 549**, which references the Web Content Accessibility Guidelines (WCAG).
- **WCAG 2.2 at level AA** is the practical target for most web and app teams.
- **Most failures are basic**: contrast, alternative text, labels, keyboard access, focus visibility and error handling.
- **Accessibility must be built into design systems and development**, not bolted on after an audit.
- **Test with automated tools and real assistive technologies**; tools alone catch only part of the issues.
- **Publish an accessibility statement** and provide a way to report barriers.

## What the European Accessibility Act Covers

The European Commission describes the Act as harmonising accessibility requirements for key products and services in the EU. Covered services include:

- **E-commerce services** offered to consumers, such as webshops and marketplaces.
- **Consumer banking services.**
- **Electronic communications services**, including emergency communications.
- **Services providing access to audiovisual media.**
- **Elements of passenger transport services**, such as websites, apps, electronic ticketing and travel information.
- **E-books** and dedicated reading software.

Covered products include computers and operating systems, smartphones, self-service terminals such as ticket machines and payment terminals, e-readers and certain other consumer devices.

There are exemptions, notably for microenterprises providing services, and transitional provisions for some existing products and contracts. Each member state has transposed the Act into national law, with its own enforcement arrangements. Check the national implementation in the countries where you operate and seek legal advice on whether your products and services are in scope.

## The Link With EN 301 549 and WCAG

The European standard EN 301 549, published by ETSI, CEN and CENELEC, specifies accessibility requirements for ICT products and services. For web content and documents, it incorporates the success criteria of the Web Content Accessibility Guidelines at level AA. EN 301 549 is the reference for public sector websites under the Web Accessibility Directive and serves as the basis for presumed conformity with accessibility requirements under EU law, with updates aligning it further with the European Accessibility Act.

WCAG, developed by the W3C Web Accessibility Initiative, is organised around four principles: content must be perceivable, operable, understandable and robust. WCAG 2.2, published in 2023, added new success criteria focused on focus visibility, dragging movements, target size, consistent help, redundant entry and accessible authentication. Building to WCAG 2.2 level AA is the most practical way to meet current and expected requirements.

## What WCAG 2.2 AA Means in Practice

| Area | What it requires in practice |
| --- | --- |
| Text alternatives | Meaningful alt text for informative images, empty alt for decorative ones |
| Colour and contrast | Sufficient contrast for text and interface components; information not conveyed by colour alone |
| Keyboard access | All functionality usable with a keyboard, logical focus order, no keyboard traps |
| Focus visibility | A clearly visible focus indicator that is not hidden by other content |
| Forms | Visible labels, clear instructions, descriptive error messages, no unnecessary re-entry of information |
| Structure | Proper headings, landmarks, lists and tables, so assistive technologies understand the page |
| Media | Captions for videos, transcripts or audio descriptions where relevant |
| Responsiveness | Content usable when zoomed and on small screens without loss of information |
| Target size | Interactive targets large enough or spaced to be easily activated |
| Authentication | Login that does not depend on cognitive tests such as remembering or transcribing, unless alternatives exist |
| Timing | Users can extend or turn off time limits |
| Consistency | Consistent navigation and help mechanisms across pages |

These requirements apply to websites, web applications and, through EN 301 549, to mobile apps and documents as well.

## Common Failures in Webshops and Apps

Typical issues found in accessibility audits of commercial products:

- **Product images without alternative text**, or with file names as alt text.
- **Low contrast** in grey text, placeholder text and buttons.
- **Custom dropdowns, sliders and filters** that do not work with a keyboard or screen reader.
- **Missing form labels** in checkout, especially in address and payment fields.
- **Error messages** shown only in red or without explaining how to fix the problem.
- **Modal dialogs and cookie banners** that trap focus or cannot be closed with a keyboard.
- **Carousels** that move automatically without pause controls.
- **Captcha challenges** without accessible alternatives.
- **Third-party widgets** for chat, reviews or payments that are not accessible.
- **PDF documents**, such as invoices or terms, without tags or structure.

Many of these issues come from component libraries and third-party scripts, which is why fixing them centrally has a large impact.

## Start With an Audit

An accessibility audit establishes the current state:

1. **Define scope**: key user journeys such as search, product page, cart, checkout, account and support, plus templates and documents.
2. **Automated scans** across pages to catch detectable issues at scale.
3. **Manual expert review** against WCAG success criteria, using keyboard navigation, screen readers and zoom.
4. **User testing** with people who use assistive technologies, where possible.
5. **Report** issues by severity, success criterion, location and recommended fix.
6. **Prioritise** by impact on key journeys and by fix effort.

Audit findings often cluster around a few components. Fixing the button, form field, modal and navigation components in the design system resolves many issues across the whole site.

## Build Accessibility Into the Design System

Design systems are the most effective lever:

- **Colour palettes** with tested contrast ratios for text and components.
- **Typography** with sufficient size and line spacing.
- **Accessible components**: buttons, links, forms, dropdowns, tabs, modals, tooltips and tables built to established patterns, such as those in the W3C ARIA Authoring Practices.
- **Focus styles** that are visible and consistent.
- **Documentation** explaining how to use components accessibly, such as when alt text is required.
- **Testing** of each component with keyboard and screen readers before release.

When the design system is accessible, product teams get accessibility by default.

## Development Practices

Developers can prevent most issues with a few habits:

- **Use semantic HTML** first: real buttons, links, headings, lists and form elements. Add ARIA attributes only when native elements cannot express the behaviour.
- **Associate labels with inputs** and link error messages to fields.
- **Manage focus** when content changes, such as opening dialogs or navigating in single-page applications.
- **Provide text alternatives** from the content management system or PIM, making alt text a required field for product images.
- **Avoid disabling zoom** and support responsive layouts.
- **Include accessibility in the definition of done** and in code review checklists.

## Testing: Automated Tools and Real Assistive Technology

Automated testing tools, such as the open-source axe engine from Deque, can be integrated into development and CI pipelines, catching issues such as missing labels and contrast problems early. However, automated tools can detect only a portion of accessibility issues. Questions such as whether alt text is meaningful, whether focus order is logical or whether an interaction is understandable require human judgement.

A practical testing approach:

- **Automated checks** in component tests and end-to-end tests.
- **Keyboard-only testing** of every new feature.
- **Screen reader testing** with common combinations, such as NVDA or JAWS on Windows, VoiceOver on macOS and iOS and TalkBack on Android.
- **Zoom and reflow testing** at high magnification.
- **Periodic expert audits** and user testing.

## An Accessible Checkout, Step by Step

The checkout is where accessibility failures cost the most, because a barrier there means a lost sale and, under the Act, a potential compliance issue. Walk through it with a keyboard and a screen reader. The cart should announce item names, quantities and prices, with quantity controls that work by keyboard and have clear labels. Address forms need visible labels rather than placeholder text alone, autocomplete attributes so browsers can fill in known details, and grouped fields for related information. Shipping options should be a proper radio group with descriptive text. Error messages must appear next to the relevant field, be announced to screen readers and explain how to fix the problem, and the form should not clear what the user already entered. Payment steps, often provided by a third party, must be tested as part of the journey. Order confirmation should be announced clearly and offer an accessible receipt. A checkout that passes this walk-through usually converts better for everyone.

## Content Editors, Marketing and Product Data

Many accessibility issues are introduced after launch, through content rather than code. Product descriptions with images of text, campaign banners without alternative text, videos without captions, tables pasted from spreadsheets and headings chosen for their visual size rather than structure all create barriers. Train content editors and marketers in the basics, make alternative text a required field in the CMS and PIM, provide accessible templates for campaign pages and include accessibility checks in the content review workflow. Short guidance with examples from your own site is more effective than generic rules.

## Emails, Documents and Notifications

Order confirmations, invoices, terms and conditions, newsletters and in-app notifications are part of the service. Use semantic HTML in emails with sufficient contrast and meaningful link text, generate tagged, structured PDFs or offer HTML alternatives for invoices and contracts, and make sure notifications in apps are announced to assistive technologies. Documents generated automatically by your software deserve the same attention as web pages, because they are produced in large numbers and errors repeat in every copy.

## Estimating Effort

The effort to reach WCAG 2.2 AA depends on the state of the design system, the amount of custom interactive components, the number of third-party widgets and the volume of content. For products built on an accessible component library, the work may be modest and focused on content and edge cases. For older products with many custom controls, remediation is a substantial project, best planned in phases by user journey. An audit provides a reliable basis for estimation and lets you show regulators and customers a credible plan with dates.

## Mobile Apps

Native apps must also be accessible. Platform accessibility APIs on iOS and Android support screen readers, dynamic text sizes, voice control and switch access. Common issues include unlabelled icon buttons, fixed text sizes, insufficient touch target sizes and custom gestures without alternatives. Cross-platform frameworks such as React Native and Flutter provide accessibility properties that developers must set deliberately.

## Accessibility Statements and Feedback

An accessibility statement describes the conformance level of your product, known limitations, planned improvements and how users can report barriers or request information in an accessible format. Public sector bodies in the Netherlands use a standard format, and the Dutch government's Digitoegankelijk platform provides guidance and a register of statements. Commercial organisations can follow similar principles. A visible feedback channel, monitored and answered, helps you find issues and demonstrates good faith.

## Third-Party Components and Procurement

Many accessibility barriers come from third-party services: payment pages, chat widgets, review plugins, booking engines and embedded maps. Include accessibility requirements in procurement:

- **Ask vendors for conformance information**, such as an accessibility conformance report.
- **Test critical third-party components** before integration.
- **Include accessibility obligations in contracts.**
- **Prefer vendors with accessible alternatives** for essential functions.

## A Roadmap for Existing Products

1. **Audit** key journeys and templates.
2. **Fix critical blockers** that prevent users from completing purchases or core tasks.
3. **Remediate the design system** components.
4. **Add automated checks** to pipelines.
5. **Train designers, developers, testers and content editors.**
6. **Fix remaining issues** by priority, journey by journey.
7. **Publish an accessibility statement** and feedback channel.
8. **Monitor** with regular scans and periodic audits.

Accessibility is not a project with an end date. Every new feature, content update and third-party integration can introduce barriers, so practices must become part of normal work.

## Roles and Responsibilities

Accessibility succeeds when responsibility is shared and explicit. Product owners include accessibility acceptance criteria in stories and prioritise fixes. Designers use accessible design system components, check contrast and design focus states and error messages. Developers implement semantic markup and test with keyboard and screen readers. Testers include accessibility in test plans and regression suites. Content editors write alternative text and structure content correctly. Procurement includes accessibility in vendor requirements. A named accessibility lead, internal or from a partner, coordinates audits, training and the accessibility statement, and is the contact point for user feedback and regulators. Without such a lead, accessibility tends to fall between teams.

## Monitoring After Remediation

Once a product reaches its target level, keep it there. Run automated scans on a schedule across key templates and journeys, include accessibility checks in the release checklist for new features, review new third-party scripts before they go live and repeat a manual audit periodically, for example yearly or after major redesigns. Track the number of open accessibility issues by severity, just like security or performance issues, and report progress to management. Feedback from users through the accessibility statement channel is a valuable early warning: respond quickly and record what you learned.

## The Business Case Beyond Compliance

Accessibility is a legal obligation for many, but also a commercial opportunity:

- **Larger audience**: people with disabilities, older users and people with temporary impairments.
- **Better usability for everyone**: clear forms, good contrast and keyboard support help all users.
- **Search visibility**: semantic structure, headings and alt text help search engines understand content.
- **Reduced legal and reputational risk.**

## Common Mistakes

- Relying on overlay widgets that promise instant compliance; they do not fix underlying code.
- Running only automated scans.
- Fixing pages individually instead of components centrally.
- Ignoring documents such as PDFs and emails.
- Forgetting mobile apps.
- Treating accessibility as a one-time audit.
- Leaving content editors and marketers out of training, so new barriers appear with every campaign.
- Assuming third-party payment, chat or booking components are accessible without testing them.

Accessibility work rewards consistency more than heroics. Fix the components, train the people, test every release and listen to users, and compliance follows naturally.

## How Manifera Builds Accessible Products

Manifera designs and builds webshops, portals, SaaS products and mobile apps to WCAG 2.2 AA, with accessible design system components, semantic code, automated checks in pipelines and testing with screen readers and keyboard navigation. For existing products, we audit key journeys, remediate design systems and fix issues in priority order. Our Amsterdam office at Herengracht 420 works with your product and legal stakeholders, and our engineering and QA teams in Ho Chi Minh City implement and test the improvements. Since 2014 we have delivered more than 160 projects for over 120 clients. See our [web app development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: E-commerce manager) Does the European Accessibility Act apply to our webshop?

If you sell products or services to consumers online in the EU and are not a microenterprise service provider, it very likely does. Check the national implementation in your markets and seek legal advice for your specific situation.

### (Scenario: Product owner planning work) Which standard should we build to?

WCAG 2.2 at level AA is the practical target. EN 301 549 references WCAG for web content and is the basis for presumed conformity with EU accessibility requirements.

### (Scenario: Head of digital considering an overlay) Can an accessibility overlay make our site compliant?

No. Overlays do not fix underlying code issues such as missing labels, keyboard traps or poor structure. Fix the design system and code instead.

### (Scenario: QA lead) Are automated accessibility tests enough?

No. They catch a portion of issues. Combine them with keyboard testing, screen reader testing, zoom testing and periodic expert audits.

### (Scenario: SEO and content manager) Does accessibility help our search visibility?

Yes. Semantic headings, meaningful alt text and clear structure help search engines and AI assistants understand your content. CEO Herre Roelevink sees accessibility and discoverability as two sides of the same coin: content that is clear for every person is also clear for machines.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: E-commerce manager) Does the European Accessibility Act apply to our webshop?", "acceptedAnswer": {"@type": "Answer", "text": "Very likely, if you sell to EU consumers online and are not an exempt microenterprise; check national rules."}},
    {"@type": "Question", "name": "(Scenario: Product owner planning work) Which standard should we build to?", "acceptedAnswer": {"@type": "Answer", "text": "WCAG 2.2 level AA, referenced by EN 301 549."}},
    {"@type": "Question", "name": "(Scenario: Head of digital considering an overlay) Can an accessibility overlay make our site compliant?", "acceptedAnswer": {"@type": "Answer", "text": "No, fix the design system and code instead."}},
    {"@type": "Question", "name": "(Scenario: QA lead) Are automated accessibility tests enough?", "acceptedAnswer": {"@type": "Answer", "text": "No, combine them with manual and assistive technology testing."}},
    {"@type": "Question", "name": "(Scenario: SEO and content manager) Does accessibility help our search visibility?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, structure and alt text help search engines and AI assistants."}}
  ]
}
</script>
