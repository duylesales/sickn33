---
Title: "Cloudflare Pages vs Vercel: Where Should Your AI-Built Next.js App Run?"
Keywords: cloudflare pages vs vercel, cloudflare workers next.js, opennext cloudflare, vinext, vercel alternative, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Cloudflare Pages vs Vercel: Where Should Your AI-Built Next.js App Run?

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Cloudflare Pages vs Vercel: Where Should Your AI-Built Next.js App Run?",
  "description": "A founder's comparison of Cloudflare Pages and Workers versus Vercel for AI-built apps: what changed with Cloudflare recommending Workers for new projects, how Next.js runs on each platform through Vercel's native support, vinext and the OpenNext adapter, pricing models, limits, security features and a safe migration approach.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-28",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/cloudflare-pages-vs-vercel" },
  "citation": [
    { "@type": "CreativeWork", "name": "Cloudflare Pages documentation", "url": "https://developers.cloudflare.com/pages/" },
    { "@type": "CreativeWork", "name": "Cloudflare Workers documentation", "url": "https://developers.cloudflare.com/workers/" },
    { "@type": "CreativeWork", "name": "Cloudflare Workers: Next.js framework guide", "url": "https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/" },
    { "@type": "CreativeWork", "name": "OpenNext: Cloudflare adapter", "url": "https://opennext.js.org/cloudflare" },
    { "@type": "CreativeWork", "name": "Vercel Docs: Next.js on Vercel", "url": "https://vercel.com/docs/frameworks/full-stack/nextjs" },
    { "@type": "CreativeWork", "name": "Vercel Docs: Pricing", "url": "https://vercel.com/docs/pricing" }
  ]
}
</script>

Cloudflare Pages vs Vercel is a common question when a founder wants to lower hosting costs or move an AI-built app closer to Cloudflare's security tools. Many apps generated with v0, Bolt, Lovable or Cursor are Next.js or React applications, and both platforms can host them. The answer has changed recently, though: Cloudflare now recommends starting new projects on Workers rather than Pages, and the way you run Next.js on Cloudflare has its own options and trade-offs. This guide compares the platforms from a founder's point of view, so you can make a decision based on your app rather than on a benchmark tweet.

## Key Takeaways

- **Cloudflare now points new projects to Workers.** Its Pages documentation says to start with Cloudflare Workers for new static sites and full-stack applications, and offers a migration guide from Pages to Workers.
- **Next.js is maintained by Vercel**, and Vercel describes deploying Next.js there as zero-configuration.
- **Next.js on Cloudflare runs through an adapter or compatibility layer**: Cloudflare recommends vinext, currently in beta, while the OpenNext adapter is another established path.
- **Static sites and simple React apps move easily**; complex Next.js apps need a compatibility check.
- **Pricing models differ**, so compare with your own usage, not list prices.
- **You can mix platforms**, for example Cloudflare in front of Vercel for DNS and security.

## What Changed With Cloudflare Pages

Cloudflare Pages has been a popular home for static sites and front-end frameworks, with Git integration, preview deployments, rollbacks and Pages Functions for server-side code. Pages is still available on all plans, with limits such as 500 deploys per month on the Free plan. But Cloudflare's documentation now says that for new static sites and full-stack applications, you should start with Workers, which supports static assets, framework guides, automatic configuration and Git-connected builds.

For founders, this means the realistic comparison today is usually **Vercel versus Cloudflare Workers** (with static assets), even if people still say "Pages". If you already run a Pages project, it keeps working, and Cloudflare provides a guide for moving it to Workers when you are ready.

## How Next.js Runs on Each Platform

**On Vercel**, Next.js is supported natively. Vercel's documentation describes Next.js as a full-stack React framework maintained by Vercel, notes that it also works when self-hosting and states that deploying to Vercel is zero-configuration, with additional enhancements for scalability, availability and performance. Features such as incremental static regeneration, server rendering, streaming, image optimization and middleware work without extra setup; Vercel's docs also note that when self-hosting, ISR is limited to a single region.

**On Cloudflare Workers**, there are two main paths:

- **vinext.** Cloudflare's Next.js guide recommends vinext as the default way to run Next.js applications on Workers. vinext is a Vite plugin that reimplements the Next.js API surface, so you keep your `app/`, `pages/` and configuration files while using the Vite toolchain. Cloudflare notes it is in beta and advises running its compatibility check before adopting it for an existing production app. Its listed support includes the App Router, Pages Router, React Server Components, Server Actions, server-side rendering, static generation, ISR and middleware, with image optimization only partially supported.
- **OpenNext.** The `@opennextjs/cloudflare` adapter deploys Next.js apps to Workers using the Node.js runtime from Next.js. It has been the main community path for some time, and Cloudflare documents it as another deployment option.

The practical consequence: on Vercel, new Next.js features generally work on release day. On Cloudflare, they work once the adapter supports them, and some features behave differently.

## Side-by-Side Comparison

| Aspect | Vercel | Cloudflare Workers (and Pages) |
|---|---|---|
| Next.js support | Native; Next.js is maintained by Vercel | Through vinext (beta) or the OpenNext adapter |
| Setup effort for Next.js | Minimal | Moderate; compatibility check recommended |
| Other frameworks | Many supported | Many supported, with framework guides |
| Pricing model | Plan fee plus usage-based charges, with a monthly credit on Pro | Free tier plus paid usage-based plans |
| Data services | Marketplace integrations | Native D1, KV, R2, Queues, Hyperdrive and more |
| Security tooling | Vercel Firewall with WAF, DDoS mitigation | Cloudflare's WAF, DDoS protection, Turnstile, rate limiting |
| Size limits to watch | Function limits per plan | Worker size limits per plan |
| Previews per branch | Yes | Yes |

## Limits That Matter on Cloudflare

Workers run in a different environment from a traditional Node.js server. The OpenNext documentation notes a Worker size limit of 3 MiB on the Workers Free plan and 10 MiB on the Workers Paid plan, measured on the compressed upload. Large Next.js apps with many dependencies can approach these limits. Other things to check in your app:

- Packages that rely on Node.js features not available in the Workers runtime, although Cloudflare supports a growing set of Node.js APIs.
- Image optimization, which works differently and is only partially supported with vinext.
- Database connections: traditional Postgres connections from many Workers need pooling or Cloudflare Hyperdrive; Supabase's HTTP-based client usually works well.
- Long-running tasks, which belong in Queues or Workflows rather than a request handler.

## Pricing: Compare With Your Own Numbers

Both platforms offer free tiers and usage-based paid plans, and both change their pricing over time. Vercel's Pro plan includes a monthly usage credit and then charges on-demand rates per resource, such as data transfer, function compute and image optimization. Cloudflare's developer platform has its own free and paid plans for Workers, with separate pricing for services like KV, D1 and R2, and R2 is known for zero egress fees.

The right comparison uses your real numbers: monthly requests, function execution time, data transfer, images processed and storage. Export your current usage, model it on the other platform's pricing page and include the cost of migration work. Moving to save a small amount each month is rarely worth weeks of developer time.

## Security and Performance

Both platforms offer strong security features. Vercel provides automated DDoS mitigation on all plans and a WAF with custom rules, rate limiting and attack mode. Cloudflare's core business is security and network performance: DDoS protection, a WAF, rate limiting rules, bot management and Turnstile for CAPTCHA-like challenges.

A common and practical setup is to keep the app on Vercel and use Cloudflare for DNS and selected security features, or the reverse. If you put Cloudflare's proxy in front of Vercel, configure it carefully to avoid double caching, conflicting firewall rules and confusing error pages, and test it on a preview domain first.

## When to Choose Vercel

- Your app is a Next.js app that uses many recent framework features.
- You want the least configuration and the fastest path to production.
- Your team has no time to manage adapter updates and compatibility issues.
- Usage-based costs are acceptable and predictable with budgets and alerts.

## When to Choose Cloudflare Workers

- Your app is a static site, a single-page React app or uses a framework with first-class Workers support.
- You want to use Cloudflare's data services, such as D1, KV, R2 or Queues, close to your code.
- Your traffic is high and your cost model on Cloudflare is clearly better with your real numbers.
- Your Next.js app passes the compatibility check and you can test it thoroughly.

## A Safe Migration Approach

1. Run the compatibility check for your Next.js app or review framework support.
2. Deploy a preview on the new platform with production-like environment variables and test data.
3. Test every critical flow: sign-up, login, payments, webhooks, file uploads, emails and admin pages.
4. Measure performance and error rates compared with the current platform.
5. Lower DNS TTLs, switch at a quiet moment and keep the old deployment ready for rollback.
6. Update webhook URLs and allowed origins at Stripe, Supabase and other services.
7. Monitor closely for a week before shutting down the old setup.

## A Decision Matrix for Typical AI-Built Apps

| Type of app | Usually the simpler choice | Why |
|---|---|---|
| Marketing site or landing page | Either; Cloudflare Workers static assets is very cost-effective | Static content, no server logic |
| Single-page React app (Vite) with Supabase | Either | Static hosting plus an external backend |
| Next.js SaaS using Server Actions, ISR and image optimization heavily | Vercel | Native support, fewer surprises |
| Next.js app with simple pages and an external API | Either, after a compatibility check | Few framework-specific features |
| App needing edge storage, queues or object storage close to code | Cloudflare Workers | Native data services and bindings |
| App with long-running background jobs | Neither alone; add a worker service or queue | Request handlers are the wrong place for long jobs |

## What Your Developer Should Check Before Recommending a Move

Ask for a short written assessment before any migration. It should cover:

- **Framework features in use.** A list of Next.js features the app depends on, and whether each is supported on the target platform.
- **Dependencies.** Packages that need Node.js APIs or native modules, and whether they run in the Workers runtime.
- **Bundle size.** The compressed size of the built Worker compared with the plan limit.
- **Integrations.** Every external service with a callback or allowed-origin setting: Stripe, Supabase Auth redirect URLs, OAuth providers, email links and analytics.
- **Environment variables and secrets.** Where each one lives today and where it will live after the move.
- **Cost model.** Expected monthly costs on both platforms using the last three months of real usage.
- **Rollback.** How long it takes to return to the old platform if something goes wrong.

If the assessment shows that most of the cost or performance problem comes from the app itself, fix that first. Uncached pages, oversized images and chatty API calls are expensive on every platform.

## Keeping Your Options Open

Whichever platform you choose, a few habits keep a future move cheap. Keep business logic in plain TypeScript modules rather than platform-specific APIs where you can. Store configuration in environment variables, document your build and deploy steps and use a managed database that is independent of the hosting platform, such as Supabase. Then a platform change is a project measured in days, not a rewrite.

## Preview Deployments and Team Workflow

Both platforms create preview deployments for branches or pull requests, which is valuable for AI-assisted development: every change an AI tool makes can be checked on its own URL before it reaches customers. Make sure previews use test keys for payments and a separate database or Supabase project, and protect preview URLs if they expose unreleased features or admin pages. The platform you choose matters less than having this review step at all.

## Common Mistakes With Cloudflare Pages vs Vercel

- Starting a new Cloudflare project on Pages without reading the Workers recommendation.
- Migrating a complex Next.js app without a compatibility check.
- Comparing list prices instead of modelling real usage.
- Forgetting the Worker size limit until deployment fails.
- Switching DNS without a rollback plan.
- Assuming security features carry over automatically between platforms.

## How LaunchStudio Helps

LaunchStudio helps founders choose and set up the right hosting for their AI-built app: analysing current usage and costs, checking Next.js compatibility, running preview deployments on Cloudflare Workers or Vercel, configuring security features, migrating with a tested rollback plan or optimizing your existing platform instead.

LaunchStudio is powered by Manifera, which has delivered more than 160 software projects for clients in Europe and Asia. Manifera works from Herengracht 420 in Amsterdam and from Tras Street in Singapore, with development in Ho Chi Minh City. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: A Half-Finished Move to Cloudflare

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Zwolle runs a recipe-planning app built with v0 and Next.js on Vercel. To lower costs, they asked an AI assistant to move it to Cloudflare Pages. The build failed on size, image handling broke and authentication callbacks pointed to the wrong domain. The app now runs half on Vercel, half on Cloudflare, and nobody is sure which version customers see.

LaunchStudio analyses the actual usage and finds that most costs come from uncached pages and oversized images, not the platform itself. It consolidates the app back on a single platform, fixes caching and images, adds Cloudflare as DNS and security layer with a careful configuration and documents a tested path to Workers with vinext or OpenNext for the future.

**Result:** one clear production setup, lower usage and a migration option based on data instead of guesswork.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: starting a new project on Cloudflare) Should I use Cloudflare Pages or Workers?

Cloudflare's documentation recommends Workers for new static sites and full-stack applications. Existing Pages projects keep working and can be migrated later.

### (Scenario: a Next.js app on Vercel) Can my Next.js app run on Cloudflare?

Usually, through vinext or the OpenNext adapter. Run a compatibility check first, as some features, such as image optimization, behave differently.

### (Scenario: lowering hosting costs) Is Cloudflare cheaper than Vercel?

It depends on your usage. Model your real requests, compute, data transfer and images on both pricing pages, and include migration effort.

### (Scenario: choosing a hosting partner) Can Manifera help decide on hosting architecture?

Yes. Manifera's engineers design and migrate cloud architectures, and LaunchStudio applies this to AI-built apps.

### (Scenario: wanting Cloudflare security on Vercel) Can I use both platforms together?

Yes. Many teams host on Vercel and use Cloudflare for DNS and selected security features, configured carefully to avoid conflicts.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Should I use Cloudflare Pages or Workers?",
      "acceptedAnswer": { "@type": "Answer", "text": "Cloudflare recommends Workers for new projects." }
    },
    {
      "@type": "Question",
      "name": "Can my Next.js app run on Cloudflare?",
      "acceptedAnswer": { "@type": "Answer", "text": "Usually, via vinext or OpenNext, after a compatibility check." }
    },
    {
      "@type": "Question",
      "name": "Is Cloudflare cheaper than Vercel?",
      "acceptedAnswer": { "@type": "Answer", "text": "It depends on your real usage and migration effort." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera help decide on hosting architecture?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, through LaunchStudio for AI-built apps." }
    },
    {
      "@type": "Question",
      "name": "Can I use both platforms together?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, for example Vercel hosting with Cloudflare DNS and security." }
    }
  ]
}
</script>
