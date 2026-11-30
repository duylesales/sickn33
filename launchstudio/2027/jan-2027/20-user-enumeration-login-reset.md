---
Title: "User Enumeration: How Your Login and Reset Pages Leak Who Your Customers Are"
Keywords: user enumeration, account enumeration login, password reset email exists, sign up email already registered message, gdpr special category data, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# User Enumeration: How Your Login and Reset Pages Leak Who Your Customers Are

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "User Enumeration: How Your Login and Reset Pages Leak Who Your Customers Are",
  "description": "A plain-language guide to user enumeration in AI-built apps: how login, sign-up, password reset, invitation and profile pages reveal whether an email address has an account, why that matters for privacy, phishing and credential stuffing, when it is legally sensitive under GDPR, and the wording, timing and design fixes that close the leak without frustrating real users.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-10",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/user-enumeration-login-reset" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Web Security Testing Guide: Testing for Account Enumeration and Guessable User Account", "url": "https://wstg.owasp.org/latest/07-Identity_Management/04-Account_Enumeration_and_Guessable_User_Account" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Authentication", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Forgot Password", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "GDPR Article 9: Processing of special categories of personal data", "url": "https://gdpr-info.eu/art-9-gdpr/" }
  ]
}
</script>

Type an email address into your app's password reset form and press the button. Does your app say "We've sent you a reset link" or "No account found with this email"? If it says the second, anyone in the world can check whether a particular person uses your product. That is user enumeration. It sounds like a technicality, and for many products it is a minor issue. For some products, revealing that someone is a customer is itself a privacy breach.

This article explains where enumeration happens, why it matters, when it becomes serious and how to fix it with wording that stays friendly for real users.

## What User Enumeration Means

User enumeration is any behaviour that lets an outsider find out whether an account exists for a given email address, phone number or username. The OWASP Web Security Testing Guide has a dedicated test for it, because it is so common. The leak can come from:

- **Different messages**: "wrong password" versus "unknown email".
- **Different pages**: the reset flow shows a confirmation for known emails and an error for unknown ones.
- **Different timing**: the server responds noticeably faster for unknown emails because it skips the password check.
- **Different status codes or response bodies** visible in developer tools, even if the screen looks the same.
- **Different emails**: sign-up sends "welcome" to new addresses and nothing to existing ones, and the form says so.

AI-generated authentication screens tend to produce the first two, because helpful, specific error messages feel like good user experience.

## Why It Matters

**Privacy.** Knowing that a specific person has an account on a product reveals something about them. For a project management tool, that is harmless. For a therapy platform, a debt-advice service, a dating app, a fertility clinic portal, a political party membership tool or an addiction support community, it is sensitive information.

**Targeted phishing.** An attacker who knows that an email belongs to your customers can send convincing emails pretending to be you, at exactly the people who will recognise your brand.

**Credential stuffing efficiency.** Attackers with leaked password lists first check which emails have accounts, then focus their attempts there. Enumeration makes their attacks cheaper and harder to detect.

**Business intelligence.** Competitors can check whether specific companies use your B2B product.

## When It Becomes a Legal Issue

Under GDPR, certain categories of personal data receive extra protection, as Article 9 sets out: health data, data revealing political opinions, religious beliefs, sexual orientation and others. If your product's very nature relates to one of these categories, the fact that someone has an account may itself reveal special category data. A login page that confirms "this email is registered" on a mental health platform effectively discloses that the person seeks mental health support.

That does not mean every enumeration issue is a reportable breach. It does mean that for sensitive products, preventing enumeration is part of protecting data appropriately, and supervisory authorities and enterprise customers will expect it.

## The Five Places to Check

### 1. Login

The classic leak. Messages such as "No account with this email" or "Incorrect password" tell an attacker which part was wrong. The OWASP Authentication Cheat Sheet recommends a generic response: "Invalid email or password." It is slightly less specific for real users and closes the leak.

### 2. Password Reset

The most common leak in AI-built apps. The safe pattern from OWASP's Forgot Password Cheat Sheet is to always show the same message, for example: "If an account exists for this address, we've sent a link to reset your password. Check your inbox and spam folder." Then send an email only if the account exists. The person who owns the address knows whether they received it; nobody else learns anything.

### 3. Sign-Up

Harder, because new users need to know if something went wrong. The leak occurs when the form says "This email is already registered" immediately. Safer options:

- Show the same "Check your email to continue" message for both new and existing addresses.
- Send a **different email** depending on the case: new addresses receive a confirmation link; existing addresses receive "Someone tried to create an account with your email. If this was you, you can log in or reset your password here."

This keeps the user experience clear for the real owner of the address, through their inbox, and reveals nothing on screen. If you use Supabase Auth, test how your project responds to sign-ups with existing emails, because behaviour can depend on settings such as email confirmation.

### 4. Invitations and Sharing

"Invite a colleague" or "share with a user" features sometimes reveal whether an email has an account: "This user is already on the platform" versus "We'll send an invitation". For B2B tools inside one company that may be acceptable. For products where users invite people outside their organisation, use one neutral message.

### 5. Public Profiles and URLs

Profile pages at predictable URLs, such as `/u/firstname-lastname` or sequential IDs, let outsiders confirm membership or list all users. Decide which profiles should be public at all, make URLs non-guessable where privacy matters and return the same "not found" for private and non-existent profiles.

## Timing: The Invisible Leak

Even with identical messages, response times can differ. Checking a password hash takes measurable time; rejecting an unknown email can be almost instant. An attacker sending many requests can see the difference.

Mitigations:

- Perform equivalent work for unknown emails, such as comparing against a dummy hash.
- Send emails asynchronously, through a queue, so the response time does not depend on whether an email was sent.
- Add rate limiting, so measuring timing differences at scale becomes impractical.

For most small apps, rate limiting plus asynchronous email removes the practical risk.

## Rate Limiting Makes Everything Harder

Even a perfectly worded app benefits from limits on how often one IP address or one email can be tried on login, sign-up and reset. Limits reduce enumeration, credential stuffing and abuse of your email sending, which can otherwise be used to spam people with reset emails from your domain.

## Balancing Security and User Experience

Founders worry that generic messages confuse users. In practice, a well-written message prevents most confusion:

| Situation | Leaky message | Safe message |
| --- | --- | --- |
| Login fails | "No account found for this email." | "Invalid email or password. Forgot your password?" |
| Reset requested | "This email is not registered." | "If an account exists for this address, we've sent a reset link." |
| Sign-up with existing email | "Email already in use." | "Check your email to continue." plus a tailored email |
| Invite existing user | "This person already has an account." | "Invitation sent." |
| Private profile | "This profile is private." | "Page not found." |

Pair these with good support: a help article explaining what to do if no email arrives, and a support contact for people who really cannot get in.

## Phone Numbers and SMS Codes

Apps that log users in with a phone number and a one-time SMS code have the same problem in a different form. If entering an unknown number shows "This number is not registered" while a known number triggers a code, anyone can check whether a phone number belongs to a customer. Phone numbers are also easier to guess in bulk than email addresses, because they follow predictable formats. Use the same neutral approach: always respond with "If this number is registered, we've sent a code", send the code only when appropriate and rate-limit aggressively, because SMS costs money and attracts abuse.

## Error Pages, APIs and the Network Tab

Founders often fix the visible message and forget what the browser receives. An API that returns `404 user_not_found` for an unknown email and `401 invalid_password` for a known one leaks exactly the same information, just one click deeper in developer tools. The same applies to error tracking messages shown in development mode, detailed validation errors and different redirect targets. When you change messages, check the network responses too: status codes, error codes and body text should be identical for both cases.

## Admin and Support Tools

Support staff legitimately need to look up whether a customer has an account. That is fine inside an authenticated admin area with proper access control and an audit log. Problems arise when support shortcuts leak into public pages, for example a "check your account status" page that was built for support but is reachable without logging in. Keep lookups behind authentication and log who searched for whom, especially in sensitive sectors.

## When Enumeration Is Acceptable

Not every app needs the strictest approach. Internal company tools, B2B products where accounts are created by administrators, and products where membership is public by design may decide that clearer messages are worth the small risk. Make it a conscious decision, documented in your security notes, rather than an accident of generated code.

## Prompting Your AI Tool

When you ask Lovable or another tool to improve error messages, it tends to make them more specific, because specific feels helpful. Add a project instruction such as: "Authentication messages must never reveal whether an email or phone number has an account. Use neutral wording for login, reset, sign-up and invitations." That one sentence prevents the leak from returning with the next design refresh.

## Testing Your App

1. Try logging in with a known email and wrong password, then with an unknown email. Compare messages, status codes and response bodies in developer tools.
2. Request a password reset for both. Compare everything again.
3. Try signing up with an existing email.
4. Try invitations with known and unknown addresses.
5. Measure response times over ten attempts each.
6. Check whether profile URLs can be guessed.
7. Check how many attempts you can make before any limit applies.

Write down the results; they are useful in security questionnaires.

## How LaunchStudio Helps

We review every authentication and account-related flow for enumeration, rewrite messages with you so they stay friendly, implement neutral sign-up flows with tailored emails, move email sending to queues, add rate limits and test timing. For products handling sensitive categories of data, we include enumeration in a wider privacy review.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience and 120+ engineers who build authentication for clients with strict privacy needs. You meet us in Amsterdam at Herengracht 420; reviews are carried out at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See Manifera's [custom software development](https://www.manifera.com/services/custom-software-development/) or [send us your app link](https://launchstudio.eu/#contact) for free advice.

## Real example

### An AI-Native Founder in Action: A Therapy Platform That Confirmed Its Clients

Anke de Graaf built a platform in Lovable that matches people looking for psychological support with independent therapists in the Gooi region and Utrecht. Clients create an account, complete an intake and book sessions. The login and reset screens, generated by Lovable, were friendly and specific: "We couldn't find an account with this email" and "This email is already registered, would you like to log in?"

A therapist joining the platform, who had previously worked for a mental health organisation, pointed out the problem: anyone could type a colleague's, partner's or employee's email into the reset form and learn whether that person was looking for therapy. For a platform whose users often keep their therapy private, that was unacceptable.

LaunchStudio changed login errors to a single "Invalid email or password" message, made the password reset page always respond with the same neutral confirmation and changed sign-up to always show "Check your email to continue", sending existing users an email explaining that someone tried to register with their address. Email sending moved to a queue so response times no longer differed, and rate limits were added to login, reset and sign-up. Therapist invitations now always show "Invitation sent". Therapist profiles stayed public by design, but client profiles were never reachable by URL. Anke added a help article for clients who do not receive emails.

**Result:** The reset, login and sign-up pages no longer reveal whether an email is registered. Support questions did not increase, and Anke now describes the measures on the platform's privacy page, which several therapists cite when recommending it to clients.

> *"The messages were helpful, and that was the problem. For my clients, being 'already registered' is something only they should know."*
> - **Anke de Graaf, Founder, Praatplek (Hilversum)**

**Cost & Timeline:** €1,450 Launch Ready project, completed in 4 working days.

## Frequently Asked Questions

### Is user enumeration a serious vulnerability?

It depends on the product. For general tools it is usually low severity, though it helps phishing and credential stuffing. For products where having an account reveals something sensitive, such as health, finances or sexuality, it can be a real privacy problem and should be fixed before launch.

### Won't generic error messages frustrate my users?

Well-written neutral messages, combined with clear emails and a help article, rarely cause problems. The real owner of an email address learns what they need through their inbox; outsiders learn nothing.

### Does Supabase Auth prevent enumeration automatically?

Some behaviour depends on project settings, such as email confirmation, and your own interface may add leaks through its messages. Test login, reset and sign-up with existing and new emails and check both the screen and the network responses.

### How does Manifera handle privacy-sensitive authentication?

Manifera's engineers treat the existence of an account as personal data when the product's context makes it sensitive, and design messages, emails and timing accordingly. LaunchStudio brings that perspective to founder apps in health, finance and social sectors.

### What does Herre Roelevink advise founders building in sensitive sectors?

CEO Herre Roelevink advises founders in sensitive sectors to ask one question about every screen: what does this tell someone who is not the user? Search engines and AI answer engines will also pick up anything public, so private information should never depend on obscurity.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is user enumeration a serious vulnerability?",
      "acceptedAnswer": { "@type": "Answer", "text": "Usually low severity, but serious when having an account reveals sensitive information." }
    },
    {
      "@type": "Question",
      "name": "Won't generic error messages frustrate my users?",
      "acceptedAnswer": { "@type": "Answer", "text": "Rarely, if paired with clear emails and a help article." }
    },
    {
      "@type": "Question",
      "name": "Does Supabase Auth prevent enumeration automatically?",
      "acceptedAnswer": { "@type": "Answer", "text": "Partly depending on settings; test your own screens and network responses." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle privacy-sensitive authentication?",
      "acceptedAnswer": { "@type": "Answer", "text": "By treating account existence as personal data when context makes it sensitive." }
    },
    {
      "@type": "Question",
      "name": "What does Herre Roelevink advise founders building in sensitive sectors?",
      "acceptedAnswer": { "@type": "Answer", "text": "Ask what each screen tells someone who is not the user." }
    }
  ]
}
</script>
