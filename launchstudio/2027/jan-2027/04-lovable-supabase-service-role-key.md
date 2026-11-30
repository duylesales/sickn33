---
Title: "Lovable Supabase Service Role Key: Finding and Fixing the Most Dangerous Leak"
Keywords: lovable supabase service role key, supabase service role key exposed, supabase secret key, supabase api keys rotation, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# Lovable Supabase Service Role Key: Finding and Fixing the Most Dangerous Leak

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lovable Supabase Service Role Key: Finding and Fixing the Most Dangerous Leak",
  "description": "A hands-on guide for founders using Lovable with Supabase: what the service role key and the new secret keys can do, the five places they leak in AI-built apps, how to check your own project, how to rotate safely, how to rebuild the features that relied on the key and how to prevent it from happening again.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-02",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/lovable-supabase-service-role-key" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Understanding API keys", "url": "https://supabase.com/docs/guides/getting-started/api-keys" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Migrating to publishable and secret API keys", "url": "https://supabase.com/docs/guides/getting-started/migrating-to-new-api-keys" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Row Level Security", "url": "https://supabase.com/docs/guides/database/postgres/row-level-security" },
    { "@type": "CreativeWork", "name": "GitHub Docs: About secret scanning", "url": "https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning" }
  ]
}
</script>

There is one string in your Supabase project that can read, change and delete every row in every table, regardless of the security rules you wrote. For years it was called the `service_role` key. In newer projects it is a secret key starting with `sb_secret_`. If your Lovable Supabase service role key ends up in a browser bundle, a public repository or a log file, Row Level Security stops protecting you. Anyone who copies it owns your data.

This is the leak we fix most often in AI-built apps, and it is usually created with good intentions: a feature did not work, someone asked the AI to "make it work", and the AI reached for the key that never says no.

## Two Kinds of Keys, One Crucial Difference

Supabase gives every project two families of keys.

**Client keys** are meant to be public. Historically this was the `anon` key; newer projects use a publishable key starting with `sb_publishable_`. They identify your project to Supabase. On their own they grant only what your Row Level Security policies allow for anonymous or logged-in users.

**Server keys** are meant to be secret. The legacy `service_role` key and the newer secret keys bypass Row Level Security entirely. Supabase's documentation describes them as keys for servers, Edge Functions and other backend code, never for browsers or mobile apps.

Supabase is moving projects from the legacy keys to the publishable and secret keys. Its migration guide pairs `anon` with the publishable key and `service_role` with the secret key, and explains that the new keys can be substituted where the old ones were used. Supabase has also signalled that the legacy keys will be deprecated. If your Lovable project still uses `anon` and `service_role`, the migration is a good moment to audit where each key lives.

## Why AI Tools Leak This Key

Language models are trained to make code work. When a query fails because a Row Level Security policy blocks it, there are two fixes: write the correct policy, or use a key that ignores policies. The second fix is one line and always succeeds, so it is tempting for both humans and AI.

We see the pattern in three forms:

- A developer or founder pastes the server key into the frontend environment because "the dashboard does not load".
- An AI-generated admin page creates a second Supabase client with the server key so admins can see all users.
- A server function or Edge Function uses the server key for everything, including actions that should run with the user's own permissions.

The first two are critical leaks. The third is not a leak but a design weakness: any bug in that function becomes a full-database bug.

## The Five Places the Key Leaks

1. **The browser bundle.** Any environment variable used in frontend code ends up in JavaScript files that every visitor downloads. Prefixes such as `VITE_` exist precisely to mark variables as public.
2. **Git history.** A key committed once and removed later is still in the repository history. If the repository was ever public, assume it was harvested.
3. **Screenshots and support chats.** Founders share screenshots of settings pages or paste environment files into forums and AI chats while debugging.
4. **Logs.** Server functions that log full request headers or configuration objects can write the key into hosting logs.
5. **Third-party tools.** Automation platforms, no-code connectors and analytics tools that were given the server key "to make the sync work".

## How to Check Your Own Project in 15 Minutes

You do not need to read every file. Work through these checks:

**Search the deployed bundle.** Open your live app, open developer tools, go to the Sources or Network tab and search the JavaScript for `service_role`, `sb_secret_` and the first characters of your actual server key. If you find it, stop reading and go to the rotation section.

**Search the repository.** In GitHub, search the repository for the same strings, including closed branches. Check the history of files such as `.env`, `supabase.ts` and `client.ts`.

**Decode legacy keys.** A legacy Supabase key is a JWT. Paste it into a JWT decoder you trust, locally if possible, and look at the `role` claim. If a key used in your frontend says `service_role`, it is the wrong key.

**List every Supabase client.** Search for `createClient(` across the codebase. For each one, note which key it uses and whether the file runs in the browser or on a server.

**Check your integrations.** Look at Zapier, Make, n8n or any external service connected to your database. Which key did you give them?

**Enable secret scanning.** On GitHub, secret scanning and push protection can alert you when known secret formats are committed, as GitHub's documentation describes.

## If the Key Is Exposed: Rotate First, Investigate Second

Treat an exposed server key like an exposed master password.

1. **Create a replacement.** With the newer key system, create a new secret key in the Supabase dashboard. With legacy keys, rotation involves the project's JWT secret, which also changes the `anon` key, so every client must be updated. Supabase documents both paths in its guidance on rotating leaked keys.
2. **Update servers and functions** with the new key, deploy them and confirm they work.
3. **Revoke the old key** so it can no longer be used.
4. **Remove the key from the frontend** and replace the code that depended on it, as described below.
5. **Review database activity.** Look at logs for unusual reads, mass updates or deletions in the period the key was exposed. Check recently created users and changed roles.
6. **Check for persistence.** An attacker with full access could create admin users, change policies or add triggers. Review `auth.users`, role tables, policies and functions for changes you did not make.
7. **Assess notification duties.** If personal data was accessed or could have been, GDPR may require you to notify the Dutch Data Protection Authority and possibly affected users. Get advice quickly; the clock starts when you become aware.

Rotation without fixing the code that needs the key only buys time. The next deploy will leak the new key the same way.

## Rebuilding Features Without the Key

Every leaked key exists because some feature needed more access than a normal user has. The fix is to give that feature the access it needs, in a controlled place.

**Admin dashboards.** Instead of a browser client with the server key, give admins a role in your own `profiles` or `roles` table and write RLS policies that allow admins to read what they need. For truly privileged actions, such as deleting a user, create an Edge Function that verifies the caller is an admin and then performs that one action with the server key.

**Cross-user reads.** If users need to see data from other users, such as public profiles or team members, write policies for exactly that relationship: "members of the same organisation can read each other's names". Do not open the whole table.

**Background jobs.** Scheduled tasks, webhooks and imports legitimately need server keys. Run them only in Edge Functions or a server environment, keep the key in that environment's secrets and log what each job does.

**Webhooks from Stripe or other providers.** These run server-side and may use the server key, but they must verify signatures first so that nobody can call them with fake events.

**Database functions.** Postgres functions marked `security definer` run with their owner's privileges. They can replace a server key for specific operations, but they need careful input validation and a fixed `search_path`.

## Least Privilege for Server Code

Even on the server, the server key should be the exception, not the default. A good pattern:

- User-initiated actions in server functions use a client created with the user's own access token, so RLS still applies.
- Only narrowly scoped jobs use the server key, each in its own function.
- Every privileged function checks who is calling, validates input and records what it changed.

This way, a bug in an ordinary function cannot become a full-database incident.

## Preventing the Next Leak

| Control | What it prevents |
| --- | --- |
| Clear naming: public variables prefixed, secrets never prefixed | Accidental exposure in the bundle |
| Secret scanning and push protection on the repository | Keys committed to Git |
| Server key stored only in hosting and Edge Function secrets | Keys in local files that get shared |
| Project rules for your AI tool that forbid server keys in client code | AI "fixes" that reach for the master key |
| A test that fails the build if the bundle contains `sb_secret_` or `service_role` | Regressions after future prompts |
| Quarterly review of integrations and their keys | Forgotten third-party access |

The AI rule matters more than it sounds. Lovable, Cursor and Claude Code all accept project instructions. A short line such as "Never use the Supabase service role or secret key in browser code; if a query is blocked by RLS, propose a policy instead" changes the default behaviour of every future prompt.

## Where Row Level Security Fits

All of this assumes your RLS policies are correct. If tables have RLS disabled, even the public key gives broad access, and the server key debate is secondary. Supabase's RLS documentation explains how to enable it per table and write policies. In our audits, the order is: enable RLS on every table in exposed schemas, write and test policies, then remove every server key from client code.

## Moving to the New Key System Without Downtime

If your project still runs on the legacy `anon` and `service_role` keys, plan the move to publishable and secret keys as a small, controlled change rather than a hurried edit. Supabase's migration guide explains that new keys can be created alongside the old ones, so a safe order is: create the publishable and secret keys, deploy server-side code with the new secret key, deploy the frontend with the new publishable key, verify that every flow works, and only then disable the legacy keys. Do this outside busy hours, and keep a short list of every place a key is configured: hosting environment, Edge Function secrets, automation tools and local development files. That list is also what you need the next time a rotation is required.

## How LaunchStudio Fixes This

In a Launch Ready project, we search the bundle, repository and integrations for privileged keys, rotate them with you, rebuild the features that depended on them with proper policies and Edge Functions, add tests that block regressions and give your AI tool project rules to keep it that way. If the key was exposed publicly, we help you review database activity and document what happened.

Unlike freelancers, LaunchStudio is backed by Manifera, trusted by Vodafone, TNO and CFLW, with 11+ years of security-minded engineering. CEO Herre Roelevink co-founded the cyber firm now known as CFLW Cyber Strategies before building Manifera, and that background shapes how we treat credentials. Find out more about [Manifera's team](https://www.manifera.com/about-us/) or [describe your project](https://launchstudio.eu/#contact) and we will reply within one working day.

## Real example

### An AI-Native Founder in Action: The Admin Page That Opened Every Quote

Gert-Jan Lansink built a quoting tool for solar panel and heat pump installers in Lovable with Supabase. Installers create quotes on site, homeowners accept them online, and Gert-Jan sees aggregated statistics in an admin dashboard. The admin dashboard had not worked with normal permissions, so a prompt in Lovable had created a second Supabase client using the `service_role` key, stored in a frontend environment variable.

Gert-Jan discovered the problem when an installer's IT-savvy son mentioned that he could see the key in the browser's developer tools. The key gave read and write access to every installer's quotes, homeowner addresses and pricing.

LaunchStudio rotated the project's keys the same afternoon, moved Gert-Jan to the new publishable and secret key system and checked the database logs for the exposure period, finding no signs of misuse. The team rebuilt the admin dashboard on an `is_admin` role with dedicated RLS policies for aggregated views, moved two privileged actions (deleting an installer account and exporting all data) into Edge Functions that verify the caller, and added a build check that fails if a secret key pattern appears in the frontend bundle. Lovable project instructions now forbid server keys in client code.

**Result:** The admin dashboard works without any privileged key in the browser. A later prompt that tried to reintroduce the key was caught by the build check before deployment. Gert-Jan sent a short, factual note to his installers explaining what was fixed, and none left.

> *"The scariest part was how normal it looked. One prompt to make the admin page work, and every quote in the system was readable by anyone. Now there's a test that would stop me doing it again."*
> - **Gert-Jan Lansink, Founder, Offerteklaar (Enschede)**

**Cost & Timeline:** €1,900 Launch Ready project, completed in 5 working days, with key rotation done on day one.

## Frequently Asked Questions

### Is the Supabase anon or publishable key safe to expose?

It is designed to be public, but only safe if Row Level Security is enabled and correct on every exposed table. Without RLS, the public key can give anyone broad access. Treat RLS as the real lock and the public key as a door handle.

### My service role key is only in a server function. Is that fine?

That is where it belongs, but use it narrowly. Run ordinary user actions with the user's own token so RLS applies, and reserve the server key for specific jobs such as webhooks or admin operations that check the caller first.

### Do I have to report an exposed key to the Dutch Data Protection Authority?

Not for the exposure alone, but if personal data was accessed or the risk cannot be excluded, GDPR's breach rules may apply. Review logs quickly and seek advice. Manifera's security practice helps clients document these assessments.

### How did Herre Roelevink's cybersecurity background influence LaunchStudio's approach?

Before Manifera, Herre Roelevink co-founded the company now known as CFLW Cyber Strategies and worked on dark web monitoring with TNO. That experience is why LaunchStudio treats credential handling as a launch blocker rather than a later improvement.

### Can search engines index a leaked key?

Yes. Public repositories, pasted configuration files and some error pages get crawled and archived, and automated tools scan public code for credentials continuously. Assume a key that was public for any length of time has been copied, and rotate it.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is the Supabase anon or publishable key safe to expose?",
      "acceptedAnswer": { "@type": "Answer", "text": "It is designed to be public but only safe with correct Row Level Security on every exposed table." }
    },
    {
      "@type": "Question",
      "name": "My service role key is only in a server function. Is that fine?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, but use it narrowly and run ordinary user actions with the user's own token." }
    },
    {
      "@type": "Question",
      "name": "Do I have to report an exposed key to the Dutch Data Protection Authority?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not for exposure alone, but GDPR breach rules may apply if personal data was or may have been accessed." }
    },
    {
      "@type": "Question",
      "name": "How did Herre Roelevink's cybersecurity background influence LaunchStudio's approach?",
      "acceptedAnswer": { "@type": "Answer", "text": "His cyber security background is why credential handling is treated as a launch blocker." }
    },
    {
      "@type": "Question",
      "name": "Can search engines index a leaked key?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; public code and pasted configs are crawled and scanned, so rotate any key that was public." }
    }
  ]
}
</script>
