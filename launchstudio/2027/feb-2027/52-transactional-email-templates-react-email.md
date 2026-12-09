---
Title: "React Email Templates: Transactional Emails That Render Well in Every Inbox"
Keywords: react email templates, transactional email design saas, email rendering outlook gmail, resend react email, e-mailtemplates app, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# React Email Templates: Transactional Emails That Render Well in Every Inbox

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "React Email Templates: Transactional Emails That Render Well in Every Inbox",
  "description": "How to build React Email templates for the transactional emails of an AI-built SaaS: why AI-generated HTML emails break in Outlook and Gmail, how React Email components produce email-safe markup, how to handle dark mode, plain-text versions, localisation and branding, how to preview and test templates, and how to send them with Resend or Supabase Auth hooks.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-24",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/transactional-email-templates-react-email" },
  "citation": [
    { "@type": "CreativeWork", "name": "React Email: Introduction", "url": "https://react.email/docs/introduction" },
    { "@type": "CreativeWork", "name": "React Email: Html Component", "url": "https://react.email/docs/components/html" },
    { "@type": "CreativeWork", "name": "Can I Email", "url": "https://www.caniemail.com/" },
    { "@type": "CreativeWork", "name": "Resend Docs: Introduction", "url": "https://resend.com/docs/introduction" },
    { "@type": "CreativeWork", "name": "Litmus: The Ultimate Guide to Dark Mode for Email Marketers", "url": "https://www.litmus.com/blog/the-ultimate-guide-to-dark-mode-for-email-marketers" }
  ]
}
</script>

React email templates solve a problem that AI coding tools create surprisingly often. You ask Lovable, Bolt or Cursor for "a nice welcome email" and get a modern HTML snippet with flexbox, CSS variables, web fonts and a stylesheet in the head. It looks great in the browser preview. In Outlook it collapses into a single column with broken spacing, in Gmail's app some styles are stripped and in dark mode your black logo disappears on a dark background. Email clients are not browsers, and the HTML that works on the web often fails in the inbox.

React Email is an open-source library that lets you write emails as React components and render them to email-safe HTML. This guide explains why emails break, how React Email helps, how to design templates for the emails every SaaS sends and how to test and send them in a Supabase-based stack.

## Key Takeaways

- **Email clients support a limited and inconsistent subset of HTML and CSS**, very different from modern browsers.
- **React Email provides components** that render to markup designed to work across email clients.
- **Use Can I Email** to check support for specific HTML and CSS features before using them.
- **Design for dark mode, mobile and images turned off**, and always include a plain-text version.
- **Keep transactional emails focused**: one purpose, one main action, clear sender and context.
- **Test before sending** in major clients, and send through a provider with proper authentication.

## Why HTML Emails Break

Email clients render HTML with their own engines and restrictions. Desktop Outlook versions on Windows have historically used a Word-based rendering engine with limited CSS support. Gmail strips or rewrites certain styles. Mobile clients apply their own font scaling and dark mode transformations. The Can I Email website tracks support for HTML and CSS features across clients, and it shows why modern layout techniques are risky:

| Feature | Typical support in email | Safer alternative |
| --- | --- | --- |
| Flexbox and grid | Inconsistent | Tables for layout |
| CSS variables | Poor | Inline values |
| External stylesheets | Often removed | Inline styles |
| Web fonts | Partial | Font stacks with safe fallbacks |
| Background images | Inconsistent | Solid colours with images as content |
| SVG | Limited | PNG images |
| JavaScript | Not supported | Links to the app |

AI tools trained on web code naturally produce web-style HTML. That is the root of most broken emails.

## What React Email Does

React Email, described in its introduction, provides a set of components such as Html, Head, Body, Container, Section, Row, Column, Text, Button, Link, Img and Hr. You compose emails like React components, with props for dynamic content, and render them to HTML. The components produce markup that follows email-friendly patterns, such as table-based structure, so you do not have to hand-write the old-fashioned HTML that email requires.

Other benefits:

- **Reusable layout**: a shared header, footer and button style across all emails.
- **Type-safe props**: each template declares which data it needs.
- **Local preview server**: view templates in the browser while developing.
- **Plain text rendering**: generate a text version from the same template.
- **Tailwind support**: use Tailwind classes that are converted to inline styles.

The Html component documentation shows how the root element sets language and direction, which matters for accessibility and localisation.

## The Emails Every SaaS Needs

| Email | Trigger | Key content |
| --- | --- | --- |
| Confirm email address | Sign-up | One button, expiry time, ignore notice |
| Magic link or login code | Login | Link or code, expiry, security note |
| Password reset | Request | Button, expiry, "not you?" guidance |
| Welcome | Account confirmed | First step to take, help link |
| Team invitation | Admin invites a user | Who invited, which workspace, accept button |
| Payment receipt | Successful payment | Amount, plan, invoice link |
| Payment failed | Failed charge | What happened, update payment button |
| Trial ending | Before trial end | Date, what happens next, upgrade link |
| Security alert | New login, password change | Details, how to secure the account |
| Notification digest | Activity in the app | Summary, link to the app |

Write each template with one main purpose and one primary button. Transactional emails are read quickly, often on a phone.

## Design Rules That Work

- **Width of about 600 pixels** for the main container, scaling down on mobile.
- **Single-column layout** for most transactional emails.
- **Large, clear buttons** built as links with padding, not images.
- **System font stacks** or web fonts with good fallbacks.
- **Alt text on all images**, since many clients block images by default.
- **Logo as an image with transparent padding** or a version that works on light and dark backgrounds.
- **Readable font size**: at least 14 to 16 pixels for body text.
- **Clear sender identity**: product name in the sender name and in the header.

## Dark Mode

Many email clients apply dark mode by inverting or adjusting colours. Litmus's guide to dark mode explains that clients behave differently: some do nothing, some partially invert, some fully invert colours. Practical measures:

- Use logos with a transparent background and a light outline or a version that works on both backgrounds.
- Avoid pure black text on pure white if partial inversion makes it harsh; slightly off-black and off-white work better.
- Test buttons in dark mode, since brand colours may change.
- Where supported, use the prefers-color-scheme media query for dark mode styles, knowing it will not apply everywhere.

## Plain Text and Accessibility

Always send a plain-text alternative. It helps deliverability, accessibility and users with text-only clients. React Email can render a text version from the same component. Also:

- Set the language attribute on the Html component.
- Use semantic structure: headings for titles, real text instead of text in images.
- Ensure sufficient colour contrast.
- Make link text descriptive: "Reset your password" rather than "click here".

## Localisation

For Dutch and English users, pass the user's language as a prop and load translations for each string. Keep date, currency and number formatting locale-aware. Store the preferred language on the user profile, so emails triggered by background jobs also use it. Avoid concatenating translated fragments; translate complete sentences.

## Sending From a Supabase Stack

Typical setups:

- **Resend**, as described in its documentation, supports sending React Email templates directly from server-side code, such as a Supabase Edge Function or a Next.js route handler.
- **Supabase Auth emails**: Supabase lets you customise auth email templates and use a custom SMTP provider. For full control, an auth hook can trigger sending through your own email function, so auth emails use the same React Email templates as the rest of your app.
- **Background jobs**: digests and reminders are sent from scheduled functions, rendering templates with data from the database.

Keep API keys server-side, and send from an authenticated domain with SPF, DKIM and DMARC.

## Preview and Testing

- Use React Email's preview server during development, with sample data for each template.
- Test real sends to Gmail, Outlook and Apple Mail accounts, on desktop and mobile.
- Check dark mode in at least one client that inverts colours.
- Use an email testing service for broader client coverage when your volume justifies it.
- Add automated tests that render each template with sample props, so a missing prop breaks the build instead of a customer's email.

## Versioning and Ownership

Store templates in your repository next to the code that sends them. Review template changes like code. When marketing or support wants to change wording, give them a simple way to propose text changes, or keep text in a translation file they can edit. Avoid editing transactional templates in several places, such as the email provider's dashboard and the codebase, because they drift apart.

## Writing Copy for Transactional Emails

Design is only half of a good transactional email. The words matter as much:

- **Subject lines that say what it is**: "Reset your password for PlanBoard" is better than "Action required".
- **Preview text** that complements the subject, shown by most clients next to it in the inbox.
- **First sentence with the purpose**: users decide within seconds whether to act.
- **Explain why they received it**: "You requested a password reset" or "Anna invited you to the Marketing workspace".
- **Security reassurance** where relevant: "If you did not request this, you can ignore this email."
- **No marketing in critical emails**: promotional content in login or payment emails reduces trust and may affect deliverability.

Keep a short style guide for email copy, so new templates generated with AI tools stay consistent in tone and structure.

## Handling Links and Tracking

Many email providers rewrite links for click tracking. For transactional emails, consider whether you need click tracking at all. Rewritten links can look suspicious, may break magic links if the provider pre-fetches them, and add a redirect. For magic links and password resets in particular, disable click tracking so the link goes directly to your domain. Also be aware that some security scanners in corporate mail systems open links automatically, which can consume single-use login links. A common solution is a confirmation page where the user clicks a button to complete login, rather than logging in on the first GET request.

## A Shared Component Library for Emails

The biggest benefit of React Email in a growing product is consistency. Create a small set of shared components and use them in every template:

| Component | Purpose |
| --- | --- |
| EmailLayout | Html, Head, Body, container width, background, header with logo and footer |
| PrimaryButton | The single main action, with brand colour and accessible contrast |
| SecondaryLink | Less important actions as text links |
| InfoBox | Highlighted details such as invoice amounts or expiry times |
| SecurityNote | Standard "not you?" text with a support link |
| Footer | Company name, address, links to privacy policy and, for marketing emails, unsubscribe |

When the brand changes, you update one component instead of eleven templates. When an AI tool generates a new email, instruct it to use these components rather than writing HTML from scratch.

## Handling Data in Templates

Templates receive data from your app: names, workspace titles, amounts, dates. A few rules prevent embarrassing emails:

- **Provide fallbacks** for missing values, such as "there" instead of an empty first name.
- **Escape user-generated content**: React escapes text by default, but be careful with any raw HTML.
- **Format amounts and dates** with the recipient's locale and currency.
- **Truncate long values** such as project names that could break layouts.

## Common Mistakes

- AI-generated HTML emails with flexbox, grid and external CSS.
- Images without alt text and logos that disappear in dark mode.
- No plain-text version.
- Several primary buttons competing in one transactional email.
- Hard-coded English text in a bilingual product.
- Templates maintained in both the codebase and the provider dashboard.
- Sending from the development email service instead of an authenticated domain.

## How LaunchStudio Helps

In a Launch Ready project, we set up React Email with a shared layout and brand components, rebuild your transactional templates, add plain-text versions, dark mode handling and localisation, connect Supabase Auth emails through a custom flow, configure an authenticated sending domain and add rendering tests to your pipeline.

LaunchStudio is backed by Manifera's 120+ engineers, who build customer communication into SaaS platforms. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Pho Quang Street in Ho Chi Minh City and Tras Street in Singapore. See [Manifera's web app development services](https://www.manifera.com/services/web-app-develop/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Emails That Finally Looked Like the Product

Demi Klaassen built a project planning SaaS for interior architects in Cursor with Supabase and Next.js. Her product was polished, but her emails were not: invitations rendered as a broken single column in Outlook, which most of her customers used, the logo vanished in dark mode on iPhones and password reset emails came from Supabase's default templates in English, while her product was in Dutch. One architecture firm asked whether the invitation email was phishing.

LaunchStudio reviewed all eleven transactional emails. Each had been generated separately by an AI tool, with different styles, inline CSS mixed with style tags and flexbox layouts. Auth emails used default templates, and there were no plain-text versions.

The team created a React Email layout with Demi's branding, a logo version that worked on light and dark backgrounds and shared button and text components. All templates were rebuilt with Dutch and English versions based on the user's language, plain-text versions were generated automatically and auth emails were routed through an auth hook to Resend using the same templates. Rendering tests ran in CI, and real sends were checked in Outlook, Gmail and Apple Mail.

**Result:** Invitation acceptance rates rose noticeably, and customers stopped asking whether emails were genuine.

> *"My app looked professional, and my emails looked like spam. Now they look like they come from the same company."*
> - **Demi Klaassen, Founder, Ruimteplan (Den Bosch)**

**Cost & Timeline:** €1,500 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Why do my HTML emails look broken in Outlook?

Email clients support limited HTML and CSS. Desktop Outlook in particular has limited support for modern layout techniques like flexbox, so layouts must use email-safe patterns.

### What is React Email?

An open-source library for writing emails as React components that render to email-safe HTML, with a preview server and plain-text rendering.

### How do I handle dark mode in emails?

Use logos that work on both backgrounds, avoid extreme colour contrasts that invert badly, test in clients that invert colours and add dark mode styles where supported.

### Can Manifera build my transactional email system?

Yes. Manifera's engineers build email templates, sending infrastructure, localisation and testing. LaunchStudio offers this to founders of AI-built apps.

### Do professional emails help AI search visibility?

Indirectly. CEO Herre Roelevink notes that consistent, trustworthy communication improves customer experience and reviews, which shape how AI assistants describe your product.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why do my HTML emails look broken in Outlook?",
      "acceptedAnswer": { "@type": "Answer", "text": "Email clients, especially Outlook, support limited HTML and CSS." }
    },
    {
      "@type": "Question",
      "name": "What is React Email?",
      "acceptedAnswer": { "@type": "Answer", "text": "A library to build emails as React components with email-safe output." }
    },
    {
      "@type": "Question",
      "name": "How do I handle dark mode in emails?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use adaptable logos and colours, and test in inverting clients." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera build my transactional email system?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, templates, sending infrastructure and testing." }
    },
    {
      "@type": "Question",
      "name": "Do professional emails help AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through customer experience and reviews." }
    }
  ]
}
</script>