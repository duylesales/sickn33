---
Title: "Preview Deployments Leaking Production Data: Separating Environments on Vercel and Netlify"
Keywords: preview deployments leaking production data, preview deployments production data, vercel deployment protection, netlify deploy contexts environment variables, staging database supabase branching, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Preview Deployments Leaking Production Data: Separating Environments on Vercel and Netlify

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Preview Deployments Leaking Production Data: Separating Environments on Vercel and Netlify",
  "description": "How preview deployments on Vercel and Netlify end up connected to production databases, payment keys and email services in AI-built apps, why public preview URLs are a data risk, and how to separate environments properly: scoped environment variables, deployment protection, separate Supabase projects or branches, test-mode payments, email sandboxes, seed data instead of production copies and safe handling of pull requests.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-24",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/preview-deployments-production-data" },
  "citation": [
    { "@type": "CreativeWork", "name": "Vercel Docs: Deployment Protection", "url": "https://vercel.com/docs/deployment-protection" },
    { "@type": "CreativeWork", "name": "Vercel Docs: Environment variables", "url": "https://vercel.com/docs/environment-variables" },
    { "@type": "CreativeWork", "name": "Netlify Docs: Environment variables overview", "url": "https://docs.netlify.com/environment-variables/overview/" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Branching", "url": "https://supabase.com/docs/guides/deployment/branching" }
  ]
}
</script>

Preview deployments are one of the best features of modern hosting. Push a branch, get a URL, click around before merging. In many AI-built apps, though, every preview is quietly a copy of production: same database, same Stripe keys, same email service, sometimes reachable by anyone who has the link. A designer testing a new onboarding flow creates real accounts, sends real emails to real customers and sees real data. Preview deployments leaking production data is one of the most common environment mistakes we find, and one of the easiest to fix.

This guide explains how previews end up connected to production and how to separate environments on Vercel and Netlify without slowing down your workflow.

## Key Takeaways

- **Preview deployments often inherit production configuration** because environment variables were added once, for all environments.
- **Preview URLs can be publicly reachable** unless you enable protection.
- **Separate every external dependency**: database, auth, payments, email, storage, AI keys and analytics.
- **Use seed data, not production copies**, in preview and staging.
- **Protect previews** with the hosting platform's deployment protection, and keep them out of search engines.
- **Be careful with pull requests from forks and external contributors**, which should not receive secrets.

## How Previews End Up Pointing at Production

The usual story: the founder adds `SUPABASE_URL`, `SUPABASE_KEY`, `STRIPE_SECRET_KEY` and the email API key to the hosting dashboard while getting the app live, ticking all environments to make it work. Weeks later, a branch with a new feature is pushed, and the preview build receives exactly the same values.

Vercel's documentation on environment variables explains that variables can be scoped to Production, Preview and Development environments, and that a variable available only to Preview is not present in Production builds, and vice versa. Netlify's documentation describes a similar model with deploy contexts such as production, deploy previews and branch deploys. The tools support separation; it just has to be configured.

## What Can Go Wrong

| Shared resource | What happens in a preview |
| --- | --- |
| Production database | Test accounts, test orders and schema changes in live data; reviewers see real customer data |
| Production auth | Test sign-ups create real users; redirect URLs point to previews |
| Live payment keys | Real charges during testing, or refunds triggered by mistake |
| Email provider | Real customers receive test emails, newsletters or password resets |
| File storage | Test uploads mixed with customer files; deletion tests remove real files |
| AI provider keys | Test runs count against production budgets and logs |
| Analytics | Metrics polluted with test traffic |
| Webhooks | Provider events sent to the wrong environment |

Each of these has happened in apps we have reviewed. The database and email cases are the most damaging.

## Public Preview URLs

Preview URLs are typically long and hard to guess, but they are not secret. They appear in pull requests, chat messages, issue trackers and browser histories, and they are shared with designers and testers. If a preview connects to production data and has no access protection, anyone with the link can see whatever the app shows.

Vercel's Deployment Protection documentation describes options to require authentication for deployments, configurable per environment, with standard protection covering preview URLs and stronger options available for protecting all deployments. Netlify offers password protection and other access controls for deploys, depending on your plan. Enable protection for previews, and make sure the protected preview still cannot reach production data.

## The Target Setup

A clean setup for a small team:

- **Production**: production database, live payment keys, real email sending, production storage and analytics.
- **Preview**: a separate database project or branch with seed data, payment test mode, an email sandbox or test provider, separate storage, AI keys with low limits and analytics disabled or separated.
- **Development**: local or a personal development project, similar to preview.

Each environment has its own set of variables, scoped in the hosting platform, with no production secret available to preview or development builds.

## Separating the Database

Options with Supabase:

- **A separate Supabase project** for staging and previews, with the same schema applied through migrations.
- **Supabase branching**, which Supabase's documentation describes as creating separate database environments for branches, so previews can have their own database tied to a Git branch.

Whichever you choose, apply schema changes through migrations in version control, run them on preview or staging first and only then on production. Never point a preview at production "just for this test".

## Seed Data, Not Production Copies

It is tempting to copy production data into staging to test with "real" data. That copies personal data into an environment with weaker controls, more people with access and public preview URLs. Instead:

- Write a seed script that generates realistic data: organisations, users, records with long names, accented characters, edge cases and realistic volumes.
- Include specific test accounts for each role.
- If you truly need production-like data for a specific problem, use anonymised extracts with personal fields replaced, and delete them afterwards.

## Payments, Email and Other Services

**Payments.** Use test mode keys in preview, with webhooks configured for the preview or staging URL. Stripe, Mollie and Paddle all have test modes. A preview with live keys is a real payment system.

**Email.** Route preview emails to a sandbox service that captures messages without delivering them, or restrict delivery to an allow-list of team addresses. This alone prevents the classic "all customers received a test email" incident.

**Auth.** Configure redirect URLs per Supabase project or auth environment. Preview environments should not be able to authenticate against production users.

**Storage.** Use separate buckets or projects, so a test that deletes files cannot touch customer uploads.

**AI providers.** Separate keys with spending limits for non-production use make costs visible and limit the impact of runaway tests.

## Staged Production Deployments

Some platforms let you build a production deployment and test it before promoting it to your domain. Vercel's documentation notes that such staged production deployments use production environment variables. That is intended: it is production code with production configuration, not a test environment. Treat it as production, and do not run destructive tests against it.

## Pull Requests From Forks and External Contributors

If your repository is public, or you accept contributions from outside your team, builds triggered by external pull requests should not receive secrets. Hosting and CI platforms have settings for this; check them. Otherwise a malicious pull request could print environment variables in build logs.

## Visual Cues That Prevent Mistakes

Technical separation is the foundation, but people still make mistakes when environments look identical. A small banner at the top of every non-production environment, such as "STAGING - test data only" in a bright colour, prevents a surprising number of mistakes. Testers, designers and founders instantly know where they are, and screenshots shared with customers cannot be confused with production.

## Cleaning Up Old Previews

Previews accumulate. Months-old preview deployments with outdated code and old dependencies remain reachable at their URLs unless you remove or protect them. Configure retention for old deployments where your platform allows it, and delete preview databases or branches when the related branch is merged or abandoned.

## Keeping Previews Out of Search Engines

Preview and staging URLs should not be indexed. Use deployment protection, which blocks crawlers along with everyone else, and add `noindex` headers for non-production environments as an extra layer. Duplicate content on preview domains can otherwise appear in search results.

## Background Jobs and Cron in Non-Production

Scheduled jobs are easy to forget. A reminder job, a billing run or a nightly export configured in a preview or staging environment with production credentials can email customers or charge cards at 3 a.m. Make sure scheduled jobs either do not run outside production or run against non-production resources only. Check this specifically for Supabase cron jobs, hosting-level cron and any automation tool connected to your app.

## Third-Party Integrations and Webhooks

Integrations such as accounting, CRM and messaging tools usually have a single connection configured for production. When a preview runs integration code with production credentials, it can create invoices in your real accounting system or contacts in your real CRM. Use sandbox accounts where providers offer them, such as Xero's demo company or HubSpot test accounts, and keep integration credentials scoped to production. For webhooks, register separate endpoints per environment, each with its own signing secret, so events from a test-mode provider never reach production handlers and vice versa.

## Who Can Deploy and Who Can Read Secrets

Separation is also about people. Designers and freelancers who need to see previews usually do not need access to the hosting project's environment variables or the production database. Give them preview access through deployment protection, keep production secrets readable only by the people who operate production, and remove access when collaborations end. Review the member list of your hosting, database and payment accounts every few months.

## A Migration Plan

1. **Inventory** every environment variable and which environments it is available to.
2. **Create non-production resources**: database project or branches, test payment keys, email sandbox, storage, AI keys.
3. **Re-scope variables** so production values are available only to production.
4. **Seed** the preview database and configure auth redirect URLs.
5. **Enable deployment protection** for previews.
6. **Test a preview end to end** and confirm nothing reaches production systems: no rows in the production database, no emails delivered, no live charges.
7. **Document the setup** and add a project rule for your AI tool: "Never use production keys outside production. New services need separate preview configuration."

## How LaunchStudio Helps

In a Launch Ready project, we map your environments, create separate preview and staging resources, re-scope environment variables on Vercel or Netlify, set up Supabase projects or branching with migrations and seed data, configure test-mode payments and email sandboxes, enable deployment protection and document the workflow so your team, and your AI tool, can keep it clean.

Unlike freelancers, LaunchStudio is backed by Manifera, trusted by Vodafone, TNO and CFLW, with 11+ years of running software across development, staging and production environments. Meet us at Herengracht 420 in Amsterdam; engineering is done at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Learn more about [Manifera's offshore software development](https://www.manifera.com/services/offshore-software-development/) or [estimate your project](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: The Test Email That Reached Every Candidate

Sarah Kooistra built a recruitment assessment SaaS in Drachten with v0 and Next.js on Vercel, using Supabase and a transactional email provider. Employers invite candidates to complete assessments; results go to recruiters. A freelance designer worked on a redesigned candidate invitation flow on a branch, testing on Vercel preview deployments.

One afternoon, about 300 candidates of three employers received an email titled "TEST invitation - ignore", with a link to a preview URL. The designer had used a bulk re-invite feature to test the new template. The preview used the production database, so it sent to real candidates, and the production email key, so the emails were delivered. The preview URL was not protected, and the link in the email showed a candidate dashboard with real assessment data to anyone who opened it while logged in as the right candidate. Recruiters at one employer were not pleased.

LaunchStudio helped Sarah send a short apology to affected candidates and employers. The team then created a separate Supabase project for previews and staging with migrations and a seed script generating employers, recruiters and candidates with realistic assessments. All environment variables on Vercel were re-scoped: production keys only for production, preview builds with the staging database, a test email provider that captures messages and allows delivery only to the team's domain, Stripe test keys and a low-limit AI key. Deployment Protection was enabled for previews, auth redirect URLs were separated per project, and a `noindex` header was added for non-production environments. A checklist for designers and freelancers now explains how previews work.

**Result:** Previews became safe to share with designers and customers' HR teams for feedback, without any connection to real candidates. In the following months, several template experiments ran on previews without a single email reaching a real person.

> *"A preview looked like a harmless copy of the app. It was actually the real app with a different URL. Now previews are a sandbox, and the worst a test can do is fill a test inbox."*
> - **Sarah Kooistra, Founder, Talentscan (Drachten)**

**Cost & Timeline:** €1,900 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Do Vercel and Netlify previews use production environment variables?

Only if you configured them that way. Both platforms let you scope variables to specific environments or deploy contexts. Many founders tick all environments when first adding variables, which gives previews production access. Re-scope them.

### Is a long, random preview URL secret enough?

No. Preview links are shared in pull requests, chats and emails. Enable deployment protection for previews and make sure they cannot reach production data in any case.

### Can I copy production data into staging for realistic tests?

It copies personal data into an environment with weaker controls. Use seed data with realistic volumes and edge cases, or anonymised extracts for specific problems, deleted afterwards.

### How does Manifera separate environments for clients?

Manifera's teams maintain separate development, staging and production environments with their own databases, keys and services, and promote changes through migrations and pipelines. LaunchStudio sets up a lightweight version of that for founders.

### Can preview deployments hurt SEO?

They can if indexed, creating duplicate content on hosting subdomains. CEO Herre Roelevink's rule is that only production should be visible to search engines and AI answer engines; protect previews and add noindex headers to everything else.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do Vercel and Netlify previews use production environment variables?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only if configured so; scope variables per environment." }
    },
    {
      "@type": "Question",
      "name": "Is a long, random preview URL secret enough?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; enable deployment protection and keep previews away from production data." }
    },
    {
      "@type": "Question",
      "name": "Can I copy production data into staging for realistic tests?",
      "acceptedAnswer": { "@type": "Answer", "text": "Prefer seed data or anonymised extracts deleted afterwards." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera separate environments for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Separate environments with their own databases, keys and services, promoted through pipelines." }
    },
    {
      "@type": "Question",
      "name": "Can preview deployments hurt SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes if indexed; protect previews and add noindex headers." }
    }
  ]
}
</script>
