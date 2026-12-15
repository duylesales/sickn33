---
Title: "HTML Injection in Transactional Emails: When User Input Turns Your Emails Into Phishing"
Keywords: html injection in transactional emails, email template escaping, invite email phishing, supabase email templates security, react email escaping, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# HTML Injection in Transactional Emails: When User Input Turns Your Emails Into Phishing

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "HTML Injection in Transactional Emails: When User Input Turns Your Emails Into Phishing",
  "description": "How HTML injection in transactional emails happens in apps built with Lovable, Bolt, v0 or Cursor: user-controlled names, company names and messages inserted into invite, notification and receipt emails without escaping, how attackers abuse your domain for phishing, and how to escape, limit and template emails safely.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-12",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/html-injection-transactional-emails" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet: Cross Site Scripting Prevention", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP Web Security Testing Guide", "url": "https://wstg.owasp.org/latest/" },
    { "@type": "CreativeWork", "name": "React Email Documentation", "url": "https://react.email/docs/introduction" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Email Templates", "url": "https://supabase.com/docs/guides/auth/auth-email-templates" },
    { "@type": "CreativeWork", "name": "Google Workspace Admin Help: Email Sender Guidelines", "url": "https://support.google.com/mail/answer/81126" }
  ]
}
</script>

HTML injection in transactional emails is a vulnerability most founders have never heard of, yet it appears in a large share of AI-built apps that send invite, notification or receipt emails. The pattern is simple. A user can set a name, a company name, a project title or a short message. Your app inserts that text into an email template and sends it from your domain to someone else. If the text is not escaped, the user can insert HTML: a big red button, a fake "verify your account" link, a hidden image, a convincing login form layout. The recipient sees an email that genuinely comes from your domain, passes all authentication checks and carries your branding, with the attacker's content inside.

Attackers love this, because your domain's reputation does the hard work of getting past spam filters. This guide explains how the problem arises in apps built with Lovable, Bolt, v0 or Cursor, why it is more dangerous than it looks and how to fix it properly.

## Key Takeaways

- **Every user-controlled value in an email is untrusted input**: names, company names, project titles, comments, invite messages.
- **Escape values for HTML** before inserting them into email templates, and prefer template systems that escape by default.
- **Never insert raw HTML from users** into emails, and treat rich text fields with extra care.
- **Limit length and characters** of fields that appear in emails, especially display names.
- **Control links and subjects**: build URLs on the server, and keep user text out of subject lines and sender names where possible.
- **Your domain reputation is at stake.** Phishing sent through your app can get your domain blocked for all customers.

## How the Problem Appears

The OWASP Web Security Testing Guide describes HTML injection as a vulnerability where a user can inject arbitrary HTML into content shown to others. It is closely related to cross-site scripting, and the OWASP XSS Prevention Cheat Sheet's core advice applies directly: encode untrusted data for the context where it is placed.

In emails, scripts usually do not run, because email clients block JavaScript. But HTML and CSS do render, and that is enough for abuse. Typical vulnerable places in AI-generated code:

| Email | User-controlled value | Abuse |
| --- | --- | --- |
| Team invitation | Inviter's name, workspace name, personal message | "Your account will be suspended, click here" with a link to a phishing site |
| Comment or mention notification | Comment text | Fake security alerts, hidden content |
| Shared document notification | Document title | Large fake buttons, misleading text |
| Receipt or invoice | Company name, billing address | Altered payment instructions with a different bank account |
| Contact or support form confirmation | Message text echoed back | Turning your form into a mail relay for spam |

The last case deserves attention. A contact form that sends a "we received your message" copy to the email address entered in the form lets anyone send arbitrary content from your domain to anyone else, just by entering the victim's address.

## Why AI-Generated Code Gets This Wrong

AI builders usually create emails by building HTML strings with template literals, such as a backtick string containing the inviter's name inserted directly. That approach does no escaping at all. Even when the app uses React for its interface, which escapes text automatically on screen, the email path is often a separate string-based template in an Edge Function, and the protection does not carry over.

Supabase Auth email templates use variables for things like the confirmation link and site URL. Those built-in values are controlled by Supabase. The risk appears when you add your own data, such as user metadata or a workspace name, into templates or custom email functions, or when you send emails from your own code with values users can change.

## Step 1: Escape Every Value

The fundamental fix is encoding user-controlled values for HTML before inserting them. Characters such as `<`, `>`, `&`, `"` and `'` must be converted to their HTML entities, so `<a href=...>` is displayed as text rather than rendered as a link.

The cleanest way is to use a template system that escapes by default:

- **React Email** builds emails from React components and renders them to HTML. Text inserted as React children is escaped automatically, just as in your app's interface. The React Email documentation describes rendering components to HTML for sending through your email provider.
- **Other template engines** with auto-escaping, such as Handlebars with double braces, also escape by default.

Avoid functions or options that disable escaping, such as React's `dangerouslySetInnerHTML` or triple braces in Handlebars, for any value that a user can influence.

## Step 2: Treat Attributes and Links Separately

Escaping text is not enough when values go into attributes, especially links. If a user can control part of a URL, they may insert a different domain or a `javascript:` scheme.

- Build all URLs in emails on the server from trusted parts: your base URL plus an ID or token you generated.
- Never put a user-supplied URL into an email as a clickable link unless you have validated the scheme and domain, and ideally avoid it entirely.
- Do not let users set button labels or link texts that appear next to your trusted links.

## Step 3: Limit Length and Characters

Many abuse cases rely on long text. A display name like "Anna from Accounting" is fine; a display name containing three sentences about an urgent account suspension is not. Set sensible maximum lengths for names, company names and titles, for example 50 to 100 characters, and enforce them on the server.

For fields that should not contain line breaks or URLs, such as names, reject or strip them. Some teams also strip characters that look like URLs from display names used in emails, since email clients may auto-link plain text such as "evil-site.com" even when it is escaped correctly.

## Step 4: Keep User Text Out of Subjects and Sender Names

Subject lines and the visible sender name are what recipients read first, and they are the most powerful places for deception. An invite email with the subject "Sarah invited you to Project X" is useful; a subject that contains whatever the user typed as their name can be turned into "URGENT: Payment failed, update your card".

- Use fixed subject templates with limited user content, and limit the length of inserted names.
- Keep your product name as the visible sender name, such as "YourApp" or "YourApp on behalf of Sarah", with your own address, rather than letting users set the full sender display name.
- Make sure no user input can reach email headers directly. Line breaks in header values can, in badly written code, allow attackers to add extra headers or recipients.

## Step 5: Be Careful With Personal Messages and Rich Text

Invite flows often include an optional personal message from the inviter. If you keep it, render it as plain text with escaping, line breaks converted safely, a strict length limit and a clear visual boundary such as a quoted box labelled "Message from Sarah". That framing helps recipients distinguish your content from user content.

If your product has rich text, such as comments with formatting, do not paste the HTML into notification emails. Render a plain-text excerpt instead, or sanitise with a strict allowlist of basic formatting tags and no links, and test the output.

## Step 6: Stop Your Forms From Becoming Mail Relays

For contact, feedback and "send to a friend" forms:

- Do not send copies of submissions to addresses entered in the form. Send them only to your own team.
- If a confirmation to the sender is necessary, send a fixed text without echoing their message, and only after verifying the address belongs to a logged-in user.
- Add rate limits and bot protection to all forms that trigger emails.
- For invitations, limit how many invites an account can send per day, especially new accounts.

## Plain-Text Versions and Preview Text

Most transactional emails are sent in two versions: HTML and plain text. Developers often focus on escaping the HTML version and forget that the plain-text version carries the same user values, sometimes with URLs that email clients turn into clickable links. Generate the plain-text part from the same trusted template and apply the same length limits and URL rules.

The preview text, the short line many inboxes show next to the subject, is another place where user input does a lot of damage in a small space. Build it from fixed wording, such as "Sarah invited you to join a workspace", rather than from the first characters of a user's message.

## Where Notifications Are Sent Also Matters

HTML injection is most harmful when attackers can choose the recipient. Review which emails can be sent to arbitrary addresses on a user's request: invitations, shares, "send a copy" features, referral emails and guest access. For each one, ask whether a new or unverified account should be able to send it at all, and at what volume. Requiring email confirmation before a user can invite others, and raising limits gradually as an account builds trust, removes most of the value for attackers even before escaping is perfect.

## Why Domain Reputation Matters

Email providers such as Gmail evaluate senders based on authentication, spam complaints and content. Google's sender guidelines describe requirements such as authentication with SPF, DKIM and DMARC and keeping spam rates low. If attackers use your invite flow to send phishing, recipients report it as spam, your domain's reputation drops and your legitimate password resets, receipts and notifications start landing in spam folders, for all customers. In severe cases, your email provider may suspend your account. Fixing HTML injection protects your deliverability as much as your users.

## Testing Your Emails

- Set your display name to `<b>Bold</b> <a href="https://example.com">Click here</a>` and send yourself an invite. The email should show the characters literally, not a bold word and link.
- Try a very long name and confirm it is rejected or truncated.
- Put a URL-like text in a company name and check how email clients display it.
- Submit the contact form with someone else's address and confirm no copy is sent there.
- Check every custom email function and template for string concatenation of user values.

## Common Mistakes in AI-Built Email Features

- HTML emails built with template strings and no escaping.
- Personal messages and comment text inserted as raw HTML.
- User-controlled names in subject lines without length limits.
- Contact forms that send copies to any address.
- No rate limits on invites and notifications.
- Rich text from the app pasted into emails unchanged.

## How LaunchStudio Helps

In a Launch Ready project, we move your emails to templates that escape by default, add server-side limits to names and messages, rebuild links from trusted values, fix subject lines and sender names, close form relays and add rate limits to invites. We also check SPF, DKIM and DMARC so your legitimate emails keep reaching inboxes.

Unlike freelancers, LaunchStudio is backed by Manifera, trusted by organisations such as Vodafone, TNO and CFLW. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Invitations That Asked for Bank Details

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Hilversum runs a collaboration tool for video production teams, built with Lovable and Supabase. One morning, the email provider sends a warning about spam complaints, and several recipients forward an "invitation" that asks them to confirm bank details for a payment.

The review finds that the workspace name and the inviter's personal message are inserted into the invite email as raw HTML, that new free accounts can send unlimited invitations and that the inviter's name appears in the subject line without a length limit. Attackers had created free accounts with workspace names containing a fake payment notice and a link.

The fix moves emails to React Email components with automatic escaping, limits workspace and display names, renders personal messages as quoted plain text, fixes the subject template, limits invites for new accounts and adds bot protection to sign-up.

**Result:** injected HTML appears as harmless text, spam complaints stop and the email provider lifts the warning.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically under a week.

## Frequently Asked Questions

### (Scenario: invite emails with workspace names) What is HTML injection in emails?

It happens when user-controlled text, such as a name or message, is inserted into an HTML email without escaping. Attackers then add their own links and layout, sending phishing that appears to come from your domain.

### (Scenario: emails sent from Edge Functions) How do I prevent HTML injection in transactional emails?

Use a template system that escapes by default, such as React Email, never insert raw user HTML, build links on the server, limit field lengths and keep user text out of subject lines.

### (Scenario: a contact form) Can my contact form be abused to send spam?

Yes, if it sends copies to addresses entered in the form. Send submissions only to your own team, avoid echoing user text to others and add rate limits and bot protection.

### (Scenario: a platform sending many notifications) How does Manifera build email features for clients?

Manifera's engineers use escaped templates, server-generated links, strict input limits, rate limits and authenticated sending domains. LaunchStudio applies the same approach to AI-built apps.

### (Scenario: emails landing in spam) Can HTML injection hurt my email deliverability?

Yes. Phishing sent through your app leads to spam complaints, which damage your domain's reputation and push legitimate emails such as password resets into spam folders.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is HTML injection in emails?",
      "acceptedAnswer": { "@type": "Answer", "text": "Unescaped user text in HTML emails that lets attackers add links and layout from your domain." }
    },
    {
      "@type": "Question",
      "name": "How do I prevent HTML injection in transactional emails?",
      "acceptedAnswer": { "@type": "Answer", "text": "Escaping templates, no raw user HTML, server-built links, length limits and fixed subjects." }
    },
    {
      "@type": "Question",
      "name": "Can my contact form be abused to send spam?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes if it sends copies to entered addresses; send only to your team and rate limit." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build email features for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Escaped templates, server links, input limits, rate limits and authenticated domains." }
    },
    {
      "@type": "Question",
      "name": "Can HTML injection hurt my email deliverability?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, complaints damage your domain reputation for all emails." }
    }
  ]
}
</script>
