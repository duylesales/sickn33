---
Title: "Account Deletion Flow for Apps: GDPR, Apple and Google Play Requirements in One Design"
Keywords: account deletion flow, gdpr right to erasure app, apple account deletion requirement, google play account deletion, account verwijderen app, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Account Deletion Flow for Apps: GDPR, Apple and Google Play Requirements in One Design

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Account Deletion Flow for Apps: GDPR, Apple and Google Play Requirements in One Design",
  "description": "How to design an account deletion flow that satisfies the GDPR right to erasure, Apple's in-app deletion requirement and Google Play's web deletion link: what to delete and what you may keep, soft versus hard deletion in Supabase, deleting data at processors, subscriptions and Sign in with Apple, confirmation and logging, and common mistakes in AI-generated deletion code.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-21",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/account-deletion-flow" },
  "citation": [
    { "@type": "CreativeWork", "name": "GDPR Article 17: Right to Erasure", "url": "https://gdpr-info.eu/art-17-gdpr/" },
    { "@type": "CreativeWork", "name": "GDPR Article 12: Transparent Information and Modalities", "url": "https://gdpr-info.eu/art-12-gdpr/" },
    { "@type": "CreativeWork", "name": "Apple Developer: Offering Account Deletion in Your App", "url": "https://developer.apple.com/support/offering-account-deletion-in-your-app/" },
    { "@type": "CreativeWork", "name": "Google Play Console Help: Understanding Account Deletion Requirements", "url": "https://support.google.com/googleplay/android-developer/answer/13327111" },
    { "@type": "CreativeWork", "name": "EDPB: Respect Individuals' Rights", "url": "https://www.edpb.europa.eu/sme-data-protection-guide/respect-individuals-rights_en" }
  ]
}
</script>

An account deletion flow is one of those features AI coding tools generate in seconds and get wrong in subtle ways. Ask Lovable or Bolt for a "delete account" button and you usually get a call that deletes the auth user, leaving profiles, uploads, messages, Stripe customers and email list entries behind. Or worse, a cascade that also deletes invoices you are legally required to keep. Meanwhile, three sets of rules expect a working deletion flow: the GDPR's right to erasure, Apple's App Store requirement for in-app account deletion and Google Play's requirement for both in-app and web-based deletion requests.

This guide shows how to design one deletion flow that satisfies all three: what to delete, what you may retain, how to handle data at processors and subscriptions, and how to implement it safely in a Supabase-based app. It is practical guidance, not legal advice.

## Key Takeaways

- **The GDPR gives users the right to erasure** in many situations, including when they withdraw consent or the data is no longer needed.
- **Apple requires apps that support account creation** to let users initiate account deletion from within the app.
- **Google Play requires an in-app path and a web link** where users can request deletion without reinstalling the app.
- **Deletion means the account and associated personal data**, not just disabling login.
- **Some data may be retained** for legal obligations, such as invoices, or legitimate reasons like fraud prevention, but must be disclosed and minimised.
- **Deletion must reach processors**: payment, email, analytics, storage and AI providers.

## The Three Rule Sets

| Rule set | Core requirement | Practical consequence |
| --- | --- | --- |
| GDPR Article 17 | Erase personal data without undue delay when a ground applies | Complete deletion process, response within one month as set out in Article 12 |
| Apple App Store | Apps with account creation must offer in-app account deletion | Deletion initiated from within the app, not only by email |
| Google Play | Apps with account creation must offer in-app deletion and a web resource | Deletion request URL declared in Play Console |

Apple's guidance on offering account deletion notes that temporarily deactivating or disabling an account is not sufficient, and that apps should make the option easy to find. Google's requirements, described in Play Console Help, also explain that you must delete associated user data and disclose any data you retain and why.

## What Does Deletion Include?

Make an inventory, ideally from your records of processing activities. For a typical app:

| Data | Location | Action |
| --- | --- | --- |
| Auth user | Supabase auth.users | Delete |
| Profile | profiles table | Delete |
| User content | posts, messages, documents | Delete or anonymise, depending on context |
| Uploaded files | Supabase Storage | Delete files and folders |
| Shared content in workspaces | Organisation tables | Decide: delete, transfer or anonymise authorship |
| Payment data | Stripe customer, subscriptions | Cancel subscription, delete or minimise customer |
| Invoices | Accounting records | Retain for the legal period, restrict access |
| Email marketing | Email provider list | Remove, keep on suppression list |
| Analytics | Product analytics tool | Delete user profile via API where supported |
| Support tickets | Helpdesk | Delete or anonymise after resolution |
| AI provider data | Depends on provider settings | Rely on retention settings and agreements |
| Logs | Application and access logs | Expire through normal retention |
| Backups | Database backups | Expire through backup rotation |

## What You May Keep

The right to erasure is not absolute. Article 17 lists exceptions, such as compliance with a legal obligation and the establishment or defence of legal claims. Common examples:

- **Invoices and payment records**: Dutch tax law requires businesses to keep financial records for seven years.
- **Fraud and abuse records**: a minimal record that an account was banned, to prevent immediate re-registration.
- **Suppression lists**: an email address on a do-not-email list, to respect an earlier objection.
- **Ongoing disputes**: data needed for a pending legal claim.

Keep only what is necessary, separate it from active data, restrict access and explain it in your privacy policy and in the deletion confirmation.

## Backups

Deleting data from backups immediately is usually impractical. A common, accepted approach is to let backups expire through normal rotation, ensure deleted data is not restored into production after a restore, for example by re-applying deletions from a deletion log, and mention backup retention in your privacy policy.

## Soft Delete Versus Hard Delete

Many AI-generated apps implement "deletion" by setting deleted_at on the profile. That is fine as a short grace period, for example 14 or 30 days to allow users to change their mind, but not as the end state. A practical design:

1. User requests deletion.
2. The account is deactivated immediately, sessions are revoked and the user is informed of the grace period.
3. After the grace period, a scheduled job performs the hard deletion and anonymisation.
4. A minimal deletion log records that the deletion happened, without personal data.

Tell users clearly when data will be permanently deleted.

## Implementing Deletion in Supabase

Deletion of the auth user requires the service role key, so it must run server-side, in an Edge Function or backend route, never in the browser. A robust implementation:

- **Verify identity**: require recent authentication or re-entry of the password or a one-time code before deletion.
- **Use database foreign keys deliberately**: ON DELETE CASCADE for data that should disappear with the user, ON DELETE SET NULL for content that stays in a shared workspace with anonymised authorship and no cascade for records that must be retained.
- **Delete storage objects explicitly**: deleting database rows does not delete files in storage buckets.
- **Call processor APIs**: cancel Stripe subscriptions, remove the contact from the email provider, delete the analytics profile.
- **Make it idempotent**: if a step fails, the job can retry without errors.
- **Log the outcome** of each step for troubleshooting, without storing the deleted data.

## Subscriptions and Payments

An active subscription complicates deletion. Decide and communicate:

- Is the subscription cancelled immediately or at the end of the period?
- Is there a refund for the remaining period?
- Does the user need to cancel separately in the App Store or Google Play when the subscription was bought there?

Apple notes that for apps with auto-renewable subscriptions purchased in-app, users should be informed how billing continues through Apple and how to cancel. Stripe subscriptions you manage yourself should be cancelled by your deletion job.

## Sign in With Apple

If your app supports Sign in with Apple, Apple expects you to revoke the user's tokens through its REST API when the account is deleted. Without this, the link between the Apple ID and your app remains. Supabase handles the Sign in with Apple login itself, but revocation at deletion is something you add in your deletion function.

## The Google Play Web Link

Google Play requires a web resource where users can request account deletion without the app, for example if they already uninstalled it. This can be a page on your website with a form, combined with identity verification by email. Declare the URL in Play Console's data safety section. Make sure the page explains what is deleted, what is retained and how long it takes.

## Organisations and Workspaces

In B2B apps, a user often belongs to an organisation. Decide in advance:

- When a member deletes their account, their personal data goes, but the organisation's shared content stays, with authorship anonymised where appropriate.
- When the last admin wants to leave, the app should ask to transfer ownership or delete the organisation.
- When an organisation is deleted, all members' access ends, and the organisation's data is deleted according to your contract with the customer.

Your contract with business customers, including the data processing agreement, determines what happens to their data at the end of the service.

## Confirmation and Transparency

Good deletion UX:

- Easy to find, typically in account settings.
- A clear explanation of consequences before confirming.
- An option to export data first, which also supports the right to data portability.
- Confirmation by email that the request was received, and again when deletion is complete.
- Information about retained data and why.

Avoid dark patterns such as hiding the option, requiring a phone call or making users chat with retention offers before they can delete.

## Handling Deletion Requests Outside the App

Not every request arrives through the button. Users email support, send a letter, ask via social media or reach out through a parent or lawyer. The GDPR does not require a specific form for requests, so your process must cover these channels too:

1. **Recognise the request**: train support to identify deletion requests even when phrased informally, such as "please remove all my data".
2. **Verify identity proportionately**: ask the user to confirm from the email address linked to the account, rather than requesting a copy of their ID.
3. **Trigger the same deletion job** used by the in-app button, so the outcome is identical.
4. **Respond within one month**, as Article 12 requires, and confirm completion.
5. **Record the request and response** in a simple log.

Using one deletion job for all channels prevents inconsistent manual deletions where some data is forgotten.

## Testing the Deletion Flow

Create a test user with data in every location: profile, uploads, messages, workspace content, a test subscription, an email list entry and analytics events. Run the deletion flow and check each location. Repeat after significant changes, because new features often add new tables that the deletion job does not know about. Adding a deletion test to your end-to-end test suite prevents silent regressions.

## A Deletion Checklist for Every New Feature

The deletion flow decays as the app grows. Each new feature can add a table, a bucket or a third-party service that the deletion job does not know about. Add these questions to your feature checklist:

- Does this feature store personal data in a new table or column?
- Does it upload files to a new storage bucket or folder?
- Does it send personal data to a new provider?
- Should this data be deleted, anonymised or retained when the user leaves?
- Has the deletion job and its test been updated?

Five questions take a minute per feature and keep your deletion promise true over time.

## Common Mistakes

- Deleting only the auth user and leaving profile, content and files behind.
- Deleting storage rows but not storage objects.
- Cascading deletes that remove invoices you must keep.
- Calling the admin delete API from the frontend with an exposed service role key.
- No in-app deletion, only "email us", which fails Apple's review.
- No web deletion link for Google Play.
- Soft delete forever.
- Forgetting the email marketing list, analytics and support tools.

## How LaunchStudio Helps

In a Launch Ready project, we map all personal data in your app and its processors, design the deletion and retention rules, implement a server-side deletion job with grace period, storage cleanup, processor API calls and Sign in with Apple revocation, add the in-app flow and the Google Play web link, and add deletion tests to your test suite.

LaunchStudio is backed by Manifera's 120+ engineers, who build web and mobile apps that pass App Store and Google Play review. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Pho Quang Street in Ho Chi Minh City and Tras Street in Singapore. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: Passing App Review With a Real Deletion Flow

Laurens Bosman built a running club app in Lovable and wrapped it as a mobile app for iOS and Android, with Supabase, Stripe memberships and Sign in with Apple. Apple rejected the app because account deletion was only possible by emailing support. Laurens asked the AI tool for a delete button, which then called the Supabase admin API directly from the app with the service role key embedded in the client bundle.

LaunchStudio reviewed the setup. Besides the exposed key, which was rotated immediately, the deletion only removed the auth user. Route photos stayed in storage, run logs remained in the database, the Stripe subscription kept billing and the user stayed on the newsletter list. There was no web page for Google Play.

The team built a server-side deletion Edge Function with re-authentication, a 14-day grace period and a scheduled hard deletion that removed database records, storage files, the Stripe customer's subscription, the email list entry and the analytics profile, while keeping invoices in a restricted table. Sign in with Apple tokens were revoked, a web deletion request page was published for Google Play and an end-to-end test verified the whole flow.

**Result:** The app passed Apple review on the next submission and was approved on Google Play, and support no longer handles deletion requests manually.

> *"I thought deleting an account meant deleting a user. It meant deleting a person's whole footprint in my app, and keeping exactly the right things."*
> - **Laurens Bosman, Founder, Loopmaatje (Nijmegen)**

**Cost & Timeline:** €2,200 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### Does Apple require in-app account deletion?

Yes. Apps that support account creation must let users initiate account deletion from within the app. Deactivation alone is not enough.

### What does Google Play require for account deletion?

An in-app path and a web resource where users can request deletion without the app, declared in Play Console, plus deletion of associated data and disclosure of retained data.

### Can I keep invoices after a user deletes their account?

Yes, where a legal obligation requires it, such as tax retention rules. Keep them separate, restrict access and explain the retention to users.

### Can Manifera build compliant deletion flows?

Yes. Manifera's engineers implement server-side deletion jobs, retention rules, processor clean-up and app store requirements. LaunchStudio offers this to founders of AI-built apps.

### Does a clear deletion policy help AI search visibility?

Indirectly. CEO Herre Roelevink points out that clear privacy and deletion information on your website helps AI assistants answer user questions about your app accurately, which builds trust.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does Apple require in-app account deletion?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, deletion must be initiated in the app, not only by email." }
    },
    {
      "@type": "Question",
      "name": "What does Google Play require for account deletion?",
      "acceptedAnswer": { "@type": "Answer", "text": "An in-app path plus a web deletion request page." }
    },
    {
      "@type": "Question",
      "name": "Can I keep invoices after a user deletes their account?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, where required by law, separated and disclosed." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera build compliant deletion flows?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, deletion jobs, retention rules and app store compliance." }
    },
    {
      "@type": "Question",
      "name": "Does a clear deletion policy help AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, clear information helps AI assistants answer accurately." }
    }
  ]
}
</script>