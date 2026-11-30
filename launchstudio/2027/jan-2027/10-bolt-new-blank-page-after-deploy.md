---
Title: "Bolt.new Blank Page After Deploy: A Step-by-Step Diagnosis"
Keywords: bolt.new blank page after deploy, bolt new blank page, bolt.new white screen after deploy, bolt new deploy error, netlify blank page react vite, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# Bolt.new Blank Page After Deploy: A Step-by-Step Diagnosis

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Bolt.new Blank Page After Deploy: A Step-by-Step Diagnosis",
  "description": "A structured diagnosis for the white screen that appears when a Bolt.new app works in the editor but shows a blank page after deployment: reading the browser console, missing build-time environment variables, base paths and asset URLs, single-page app routing, case-sensitive imports, caching and third-party scripts, plus how to make the next failure visible instead of blank.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-05",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/bolt-new-blank-page-after-deploy" },
  "citation": [
    { "@type": "CreativeWork", "name": "Netlify: Deploy your Bolt app to Netlify", "url": "https://www.netlify.com/knowledge-base/deploy-your-bolt-app-to-netlify/" },
    { "@type": "CreativeWork", "name": "Vite: Env variables and modes", "url": "https://vite.dev/guide/env-and-mode" },
    { "@type": "CreativeWork", "name": "Netlify Docs: Rewrites and proxies", "url": "https://docs.netlify.com/routing/redirects/rewrites-proxies/" },
    { "@type": "CreativeWork", "name": "React: Catching rendering errors with an error boundary", "url": "https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary" }
  ]
}
</script>

It worked in Bolt. You clicked publish, opened the live URL and saw nothing: a white page, no error, no content. Refreshing does not help. Prompting Bolt to "fix the blank page" produces changes that do not help either. The Bolt.new blank page after deploy is one of the most common and most frustrating moments in AI-assisted building, because the screen gives you no clue.

The good news is that a blank page is almost never mysterious. It is nearly always one of about eight causes, and a calm, ordered diagnosis finds the right one in under an hour. This guide walks through that order.

## Why the Editor and the Live Site Behave Differently

Bolt runs your project inside StackBlitz WebContainers, a Node.js environment that runs in your browser tab. That environment is forgiving in ways a production build is not. It runs a development server with helpful error overlays, it may serve files from paths that do not exist after a build and it has your environment variables available in ways your hosting provider might not.

When you publish, the project is built into static files, usually with Vite, and served by Bolt's hosting or by Netlify. Netlify's knowledge base article on Bolt deployments describes this flow. The production build is optimised, minified and served from a different origin. Anything that depended on the development environment can break silently there.

A blank page in a React single-page app usually means one thing: the JavaScript bundle either did not load or crashed before React could render anything. Your job is to find out which, and why.

## Step 1: Open the Browser Console

Open the live site, open developer tools and look at the Console tab. Reload the page with the console open.

What you might see:

- **A red error such as "Cannot read properties of undefined"** or "supabaseUrl is required". The bundle loaded and crashed. Go to Step 2.
- **"Failed to load module script" or 404 errors for `.js` files.** The bundle did not load. Go to Step 3.
- **"Refused to load the script because it violates the Content Security Policy".** A security header is blocking your code. Go to Step 6.
- **Nothing at all.** Check the Network tab next; sometimes the page itself is the wrong file.

Write down the exact first error. Later errors are often consequences of the first one.

## Step 2: Missing Environment Variables at Build Time

This is the single most common cause. In Vite projects, environment variables prefixed with `VITE_` are replaced with their values when the app is built, as Vite's documentation on env variables explains. If the hosting environment does not have `VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY` (or their equivalents) at build time, the built code contains `undefined`, the Supabase client throws on startup and React never renders.

How to check:

1. Search the console error for your service name: Supabase, Firebase, Stripe, an API base URL.
2. Open the hosting dashboard and look at the environment variables for the production context.
3. Remember that changing variables requires a **new build**. Values added after the last deploy are not in the current files.

Fix: add the variables in the hosting environment, redeploy and confirm. While you are there, check that no secret value has a `VITE_` prefix, because everything with that prefix ends up publicly visible in the bundle.

Also add a guard in code. A startup check that shows "Configuration error: missing Supabase URL" is far better than a blank page.

## Step 3: Wrong Base Path or Asset URLs

If the console shows 404 errors for JavaScript or CSS files, open the Network tab and look at the URLs being requested. Common patterns:

- **Assets requested from the wrong folder**, for example `/assets/index.js` when the site is served from a sub-path such as `/app/`. Vite's `base` setting controls this.
- **Absolute URLs pointing to the development server**, such as a StackBlitz or localhost address hard-coded in configuration.
- **The publish directory is wrong**, so the hosting serves the source `index.html` instead of the built one in `dist`. The source file references `/src/main.tsx`, which does not exist in production.

Fix: confirm the build command (usually `npm run build`), the publish directory (usually `dist`) and the `base` setting match how the site is hosted.

## Step 4: Single-Page App Routing

A slightly different symptom: the home page works, but refreshing `/dashboard` or opening a shared link to `/projects/42` shows a blank page or a 404. The hosting looks for a file at that path, does not find one and returns an error page that does not load your app.

Single-page apps need a rewrite rule that serves `index.html` for all routes that are not real files. On Netlify, this is a rule such as `/* /index.html 200`, as described in Netlify's documentation on rewrites. Other hosts have their own equivalent.

Fix: add the rewrite, redeploy, then test deep links in a private window.

## Step 5: Case-Sensitive Imports and Build-Only Errors

Your code imports `./components/Header` but the file is called `header.tsx`. Some development environments resolve this anyway; the Linux machines that build production sites do not. Depending on the setup, the build fails or produces a bundle that crashes on that import.

Check the build log in your hosting dashboard, not just the live site. Warnings and errors during the build often point directly at the problem. Then run the production build yourself where you can: `npm run build` followed by `npm run preview` serves the production output locally and reproduces most deployment-only bugs.

## Step 6: Security Headers Blocking Your Own Code

If you or a previous prompt added a Content Security Policy, it may block inline scripts, external fonts, analytics or the Supabase domain. The console message is explicit. Adjust the policy to allow what your app genuinely needs, rather than removing it entirely.

## Step 7: Third-Party Scripts and Browser Extensions

Sometimes the crash comes from a chat widget, analytics snippet or font loader that fails on the live domain, for example because the widget is configured for a different domain. Ad blockers can also block files with names like `analytics.js` or `tracking.js`, and if your app imports them synchronously, the whole app fails.

Test in a private window with extensions disabled, and load non-essential third-party scripts asynchronously so their failure cannot take down your app.

## Step 8: Caching and Old Builds

If the problem appears for some users and not others, caching may be involved. A service worker from an earlier version, or a CDN caching an old `index.html` that references assets that no longer exist, produces blank pages only for returning visitors.

Check whether your app registers a service worker. If it does, make sure updates are handled, or remove it if you do not need offline support. Hard-refresh and test in a private window to separate cache issues from code issues.

## A Quick Reference Table

| Symptom | Likely cause | First check |
| --- | --- | --- |
| Error mentioning Supabase or an API URL | Missing build-time env variables | Hosting env settings, then redeploy |
| 404 on `.js` or `.css` files | Base path or publish directory | Network tab URLs, build settings |
| Home works, deep links blank | Missing SPA rewrite | Hosting redirect rules |
| Build log shows module not found | Case-sensitive import | File names versus imports |
| CSP violation in console | Security header too strict | Policy directives |
| Only some users affected | Cached old build or service worker | Private window, service worker registration |
| Works without extensions only | Blocked third-party script | Async loading, script names |

## Make the Next Failure Visible

A blank page is a symptom of missing safety nets. Once you have fixed today's cause, add three things so the next failure tells you what happened:

**An error boundary.** React's documentation describes error boundaries, components that catch rendering errors and show a fallback instead of a white screen. Wrap the app in one that shows a friendly message and a reload button.

**Error tracking.** Connect an error tracking service so crashes in production reach you with a stack trace, the browser and the page. Configure it not to collect personal data unnecessarily.

**A post-deploy smoke test.** After each deploy, an automated check loads the home page and one deep link and confirms that a known element appears. If it fails, you know within minutes, not when a customer emails.

## A Deploy Checklist for Bolt Projects

Most blank pages are prevented by a short routine before each publish:

1. **Run the production build locally or in a preview**, not only the development server, and open the result.
2. **Compare environment variables** between Bolt, your hosting provider and any preview environments. Keep a list of required variables in your project documentation.
3. **Confirm build settings**: build command, publish directory and Node version.
4. **Check routing rules** for single-page apps after any change to routes.
5. **Open the live site in a private window** on desktop and on a phone after deploying.
6. **Visit one deep link directly**, such as a detail page, not only the home page.
7. **Watch the error tracker** for the first hour after a release.

It takes ten minutes and replaces a stressful evening with a boring one.

## Why Prompting Rarely Fixes It

When you ask Bolt to fix a blank page without the console error, the model has to guess. It may rewrite components, change routing or add code that hides the error without fixing it. Paste the exact first console error and the build log into your prompt, and the success rate improves dramatically. Even better, decide on the cause using the steps above and ask for a specific change.

## When to Ask for Help

If you have worked through these steps and still see a blank page, or if the fix keeps breaking with each new prompt, the project probably has deeper issues: configuration spread across files, no separation between development and production settings, or secrets in the frontend that should not be there. That is the point where an hour with an experienced engineer saves a week of trial and error.

LaunchStudio fixes deployment problems like this every week as part of small, fixed-price Launch Ready projects, and leaves you with error boundaries, monitoring and a deploy checklist so it does not happen again. Our engineers have shipped 160+ projects for enterprise clients. Now they're here to launch yours. LaunchStudio is part of Manifera, with offices at Herengracht 420 in Amsterdam and Tras Street in Singapore and its development centre on Pho Quang Street in Ho Chi Minh City. Explore Manifera's [technology stack](https://www.manifera.com/about-us/manifera-technologies/) or [send us your live URL](https://launchstudio.eu/#contact) for a free first look.

## Real example

### An AI-Native Founder in Action: The Invoice Scanner That Went White on Launch Day

Tim Kuipers built an invoice-scanning tool for freelancers in Bolt: users photograph receipts, the app extracts amounts with an AI model and prepares a quarterly VAT overview. In Bolt's preview everything worked. He published to Netlify the evening before a planned announcement in two freelancer communities, opened the link and saw a white page.

Tim spent three hours prompting Bolt with "the deployed site is blank, fix it". Each attempt changed different files; none helped. The next morning he contacted LaunchStudio.

The console showed the first error within a minute: the Supabase client was created with an undefined URL. Tim's environment variables existed in Bolt but had never been added to the Netlify site, so the build baked in `undefined`. The investigation also found two further problems that would have surfaced next: deep links to `/receipts/:id` returned a 404 because no rewrite rule existed, and an OCR API key had been given a `VITE_` prefix, making it public in the bundle.

LaunchStudio added the correct variables to Netlify, moved the OCR call into a Netlify Function so the key stayed server-side and rotated the exposed key, added the single-page app rewrite and wrapped the app in an error boundary with error tracking. A post-deploy smoke test now checks the home page and one deep link after every deploy.

**Result:** The app went live the same afternoon, and Tim made his announcement one day late instead of not at all. In the following two months, the error tracker caught two production errors before any user reported them.

> *"I asked the AI the same question ten times and got ten different answers. An engineer opened the console and found the real problem in a minute. Now if something breaks I see an error, not a white screen."*
> - **Tim Kuipers, Founder, Bonnetje (Breda)**

**Cost & Timeline:** €950 Launch Ready project, completed in 3 working days, with the site live on day one.

## Frequently Asked Questions

### Why does my Bolt.new app work in the preview but not after deployment?

The preview runs a forgiving development server in your browser with your environment available. The deployed site is a production build served by a host, which needs its own environment variables, correct paths and routing rules. Differences between those two environments cause most blank pages.

### How do I see what is going wrong on a blank page?

Open developer tools on the live site, reload with the Console open and read the first red error. Then check the Network tab for failed file requests and the build log in your hosting dashboard. Those three views explain almost every blank page.

### Are my environment variables safe once I add them to Netlify?

Server-side variables used in functions stay private. Any variable with a `VITE_` prefix is embedded in the public JavaScript bundle and readable by anyone. Use that prefix only for values that are meant to be public, such as a Supabase publishable key.

### How does Manifera prevent deployment surprises in larger projects?

Manifera's teams separate environment configuration from code, run production builds in continuous integration before release and check every deploy automatically. LaunchStudio applies a lighter version of the same discipline to founder projects, so a deploy either works or fails loudly.

### Does a blank page hurt my SEO?

Yes, if search engines crawl it while it is broken they may see an empty page. Fix it quickly, then request re-indexing of key pages. CEO Herre Roelevink recommends a post-deploy check for exactly this reason: what visitors and crawlers see after a release should never be a surprise.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why does my Bolt.new app work in the preview but not after deployment?",
      "acceptedAnswer": { "@type": "Answer", "text": "The preview is a forgiving dev server; production needs its own env variables, paths and routing rules." }
    },
    {
      "@type": "Question",
      "name": "How do I see what is going wrong on a blank page?",
      "acceptedAnswer": { "@type": "Answer", "text": "Read the first console error, check failed network requests and review the hosting build log." }
    },
    {
      "@type": "Question",
      "name": "Are my environment variables safe once I add them to Netlify?",
      "acceptedAnswer": { "@type": "Answer", "text": "Server-side variables are private; VITE_-prefixed variables are public in the bundle." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera prevent deployment surprises in larger projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "By separating configuration from code, building in CI and checking every deploy automatically." }
    },
    {
      "@type": "Question",
      "name": "Does a blank page hurt my SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes if crawled while broken; fix quickly and request re-indexing." }
    }
  ]
}
</script>
