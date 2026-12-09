---
Title: "Lighthouse Audit for AI-Built Apps: From a Red Score to Fast Core Web Vitals"
Keywords: lighthouse audit for ai-built apps, improve lighthouse score, core web vitals lovable, pagespeed insights react app, lighthouse score verbeteren, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Lighthouse Audit for AI-Built Apps: From a Red Score to Fast Core Web Vitals

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lighthouse Audit for AI-Built Apps: From a Red Score to Fast Core Web Vitals",
  "description": "How to run and interpret a Lighthouse audit for AI-built apps made with Lovable, Bolt or v0: what the performance score measures, the difference between lab data and real-user Core Web Vitals, the most common causes of poor scores in AI-generated React apps, how to fix LCP, INP and CLS, and how to prevent regressions with Lighthouse CI.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-23",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/lighthouse-audit-ai-built-apps" },
  "citation": [
    { "@type": "CreativeWork", "name": "Chrome for Developers: Lighthouse Overview", "url": "https://developer.chrome.com/docs/lighthouse/overview" },
    { "@type": "CreativeWork", "name": "Chrome for Developers: Lighthouse Performance Scoring", "url": "https://developer.chrome.com/docs/lighthouse/performance/performance-scoring" },
    { "@type": "CreativeWork", "name": "web.dev: Web Vitals", "url": "https://web.dev/articles/vitals" },
    { "@type": "CreativeWork", "name": "web.dev: Optimize Largest Contentful Paint", "url": "https://web.dev/articles/optimize-lcp" },
    { "@type": "CreativeWork", "name": "web.dev: Interaction to Next Paint (INP)", "url": "https://web.dev/articles/inp" },
    { "@type": "CreativeWork", "name": "Lighthouse CI on GitHub", "url": "https://github.com/GoogleChrome/lighthouse-ci" }
  ]
}
</script>

A Lighthouse audit for AI-built apps often produces a sobering result. You built a beautiful landing page and app in Lovable, it feels fast on your laptop, and then PageSpeed Insights shows a red performance score of 38 on mobile, with warnings about render-blocking resources, unused JavaScript and oversized images. Investors, agencies and SEO consultants regularly send founders these screenshots. The good news is that most problems in AI-generated React apps come from a short list of causes, and fixing them usually brings a large improvement.

This guide explains what Lighthouse measures, how to read the report without panicking, how lab scores relate to the real-user Core Web Vitals that matter for search and user experience, and which fixes have the most impact for apps built with AI tools.

## Key Takeaways

- **Lighthouse is a lab tool**: it tests one page load under simulated conditions and gives scores for performance, accessibility, best practices and SEO.
- **The performance score is a weighted mix of metrics**, with Largest Contentful Paint, Total Blocking Time and Cumulative Layout Shift weighing most.
- **Core Web Vitals from real users matter more** than one lab score: LCP, INP and CLS.
- **Most AI-built apps suffer from the same issues**: large JavaScript bundles, unoptimised images, client-side rendering of public pages and layout shifts.
- **Fix the biggest contributors first**, measure again and keep improvements with performance budgets.
- **Scores vary between runs**, so compare trends, not single numbers.

## What Lighthouse Measures

Lighthouse, described in the Chrome for Developers overview, is an open-source tool that audits a page and reports on four categories:

| Category | What it checks | Typical issues in AI-built apps |
| --- | --- | --- |
| Performance | Loading speed, interactivity, visual stability | Big bundles, large images, render-blocking fonts |
| Accessibility | Contrast, labels, headings, keyboard use | Missing labels, low contrast, buttons without names |
| Best practices | Security and modern web practices | Console errors, deprecated APIs, missing HTTPS details |
| SEO | Basic search engine readiness | Missing meta descriptions, non-crawlable links |

You can run Lighthouse in Chrome DevTools, through PageSpeed Insights or from the command line.

## How the Performance Score Works

The Lighthouse performance scoring documentation explains that the score is a weighted average of several metrics, each converted to a score based on real-world performance data. In recent versions, the metrics are First Contentful Paint, Speed Index, Largest Contentful Paint, Total Blocking Time and Cumulative Layout Shift. LCP, TBT and CLS carry the most weight.

| Metric | What it means | Common cause of poor values |
| --- | --- | --- |
| First Contentful Paint | When something first appears | Render-blocking CSS and fonts |
| Speed Index | How quickly content becomes visible | Client-side rendering |
| Largest Contentful Paint | When the main content appears | Large hero images, slow data fetching |
| Total Blocking Time | How long the main thread is blocked | Heavy JavaScript |
| Cumulative Layout Shift | How much the layout jumps | Images without dimensions, late-loading banners |

The mobile test simulates a mid-range phone on a slower network, which is why mobile scores are usually much lower than desktop.

## Lab Data Versus Field Data

Lighthouse runs in a lab. Real users have different devices, networks and behaviour. The Core Web Vitals, described on web.dev, are measured from real users:

| Core Web Vital | Good threshold | Measures |
| --- | --- | --- |
| Largest Contentful Paint (LCP) | 2.5 seconds or less | Loading |
| Interaction to Next Paint (INP) | 200 milliseconds or less | Responsiveness |
| Cumulative Layout Shift (CLS) | 0.1 or less | Visual stability |

These thresholds are assessed at the 75th percentile of page loads. PageSpeed Insights shows field data from the Chrome User Experience Report when your site has enough traffic, above the Lighthouse lab results. If field data is good and the lab score is mediocre, users are probably fine. If field data is poor, that is what to fix first.

Note that INP, which replaced First Input Delay, is not measured directly in a standard Lighthouse page load, because it needs real interactions. Total Blocking Time is a lab proxy.

## Why AI-Built Apps Score Poorly

AI coding tools optimise for working features, not for performance. Common patterns:

- **One huge JavaScript bundle** with every page, every icon set and every library loaded up front.
- **Public marketing pages rendered client-side**, so nothing appears until JavaScript downloads, runs and fetches data.
- **Hero images in full resolution**, sometimes several megabytes, without modern formats or responsive sizes.
- **Several web fonts** loaded in multiple weights, blocking rendering.
- **Animation libraries** running on page load.
- **Third-party scripts**: chat widgets, analytics, heatmaps and cookie banners all loaded immediately.
- **Images and embeds without width and height**, causing layout shifts.

## Fixing Largest Contentful Paint

The web.dev guide to optimising LCP breaks it into phases: time to first byte, resource load delay, resource load time and element render delay. Practical fixes:

- **Optimise the hero image**: resize to the displayed size, use WebP or AVIF, serve responsive sizes with srcset and do not lazy-load the LCP image.
- **Preload the LCP image** or give it high fetch priority.
- **Render public pages without waiting for JavaScript**: prerender or server-render landing pages, or use a static site for marketing and keep the React app for logged-in users.
- **Reduce render-blocking resources**: inline critical CSS, load fonts with font-display swap and limit font weights.
- **Use a CDN** and caching for static assets.

## Fixing Total Blocking Time and INP

Responsiveness suffers when the main thread is busy with JavaScript. The web.dev article on INP explains how long tasks delay interactions. Fixes:

- **Code splitting**: load each route's code only when needed, using lazy imports.
- **Remove unused libraries**: AI tools often add libraries that are barely used. Check the bundle with a bundle analyser.
- **Replace heavy libraries**: a full date library or icon set for one function adds kilobytes.
- **Defer third-party scripts** until after load or user interaction.
- **Avoid expensive re-renders**: large lists without virtualisation and state updates that re-render the whole app.

## Fixing Cumulative Layout Shift

- Set width and height or aspect ratio on images, videos and embeds.
- Reserve space for banners, cookie notices and ads.
- Avoid inserting content above existing content after load.
- Use font-display strategies that minimise layout shifts from font swaps.
- Show skeleton placeholders with the same size as the final content.

## Accessibility and SEO Findings

Do not ignore the other categories. Accessibility findings, such as missing form labels, buttons without accessible names and low contrast, affect real users and may matter for compliance with accessibility rules. SEO findings, such as missing meta descriptions or links that are not crawlable, are quick wins. Note that Lighthouse's accessibility checks are automated and cover only part of the WCAG criteria; manual testing is still needed.

## Measuring Correctly

- Test the pages that matter: homepage, main landing pages, pricing and a logged-in key page.
- Run several times and use the median, since scores vary.
- Test in an incognito window without extensions.
- Compare mobile and desktop separately.
- Track field data over time in Search Console's Core Web Vitals report.

## Preventing Regressions With Lighthouse CI

Lighthouse CI, available on GitHub, runs Lighthouse automatically in your deployment pipeline. You can set budgets, such as a minimum performance score, maximum bundle size or LCP limit, and fail a build that breaks them. For AI-built apps where every prompt can add a library, this is an effective guardrail.

## Prioritising Fixes by Business Impact

Not every page deserves the same effort. Start with pages where performance affects revenue or acquisition:

| Page | Why it matters | Priority |
| --- | --- | --- |
| Landing pages for paid campaigns | You pay for every visitor who bounces | High |
| Homepage and pricing | First impression and conversion | High |
| Blog posts and SEO pages | Organic traffic depends on Core Web Vitals and experience | Medium to high |
| Sign-up and onboarding | Slow onboarding loses new users | High |
| Logged-in dashboard | Affects retention and satisfaction | Medium |
| Admin pages | Used by your own team | Low |

A logged-in dashboard with a performance score of 60 may be acceptable if it feels responsive, while a campaign landing page with the same score wastes money every day.

## Talking About Scores With Stakeholders

Investors, agencies and clients often focus on the single performance number. Explain the difference between a lab score and real-user experience, show field data where available and present a plan with concrete targets, such as "LCP under 2.5 seconds on mobile for the top five landing pages". Concrete targets based on Core Web Vitals are more meaningful than chasing a perfect 100.

## A Performance Checklist for Prompts

Since AI tools generate most of the code, it helps to ask for performance from the start. Add these instructions to your project's AI rules or prompt templates:

1. "Lazy-load routes and heavy components such as charts, editors and maps."
2. "Do not add a new library if the browser or an existing dependency can do the job."
3. "Import only the specific icons used, not entire icon sets."
4. "Always set width and height on images, and use responsive image sizes."
5. "Do not lazy-load the main hero image on landing pages."
6. "Load third-party scripts after the page is interactive."
7. "Use skeleton placeholders with fixed dimensions while data loads."

AI tools follow such rules surprisingly well when they are part of the project context. Combined with Lighthouse CI, they prevent most regressions before they reach users.

## Hosting and Caching Basics

Some performance problems are not in the code at all. Check your hosting configuration:

| Setting | Good practice |
| --- | --- |
| Static asset caching | Long cache lifetimes for hashed files such as JavaScript bundles and images |
| HTML caching | Short or no caching, so new deployments are visible |
| Compression | Brotli or gzip enabled for text assets |
| CDN | Assets served from locations close to users, including within Europe |
| HTTP/2 or HTTP/3 | Enabled by default on most modern hosts |
| Image delivery | An image CDN or optimisation service for user uploads |

User-uploaded images are a frequent blind spot. Customers upload 8 MB photos from their phones, and the app displays them as 200-pixel thumbnails. Resizing on upload or using an image transformation service solves this.

## Third-Party Script Audit

List every third-party script on your public pages and ask three questions: do we still use it, does it need to load on every page and can it load later? A typical audit removes one or two forgotten scripts, moves analytics to load after interaction where acceptable and replaces heavy embeds, such as video players, with a lightweight preview image that loads the player on click. Each removed or deferred script improves Total Blocking Time and real-user responsiveness.

## Common Mistakes

- Chasing a perfect score instead of good real-user Core Web Vitals.
- Testing only the desktop version.
- Lazy-loading the LCP hero image.
- Rendering marketing pages entirely client-side.
- Adding third-party scripts without measuring their cost.
- Comparing single runs and drawing conclusions from small differences.
- Fixing performance once and never measuring again.

## How LaunchStudio Helps

In a Launch Ready project, we audit your key pages with Lighthouse and field data, analyse your bundle, implement code splitting, image optimisation, font and script loading strategies and prerendering for public pages, fix layout shifts and accessibility issues and set up Lighthouse CI with performance budgets.

LaunchStudio is backed by Manifera's 120+ engineers, who build fast web applications for European clients. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Explore [Manifera's portfolio](https://www.manifera.com/portfolio/) or [use the LaunchStudio calculator](https://launchstudio.eu/#calculator).

## Real example

### An AI-Native Founder in Action: From 31 to 89 on Mobile

Iris Sluiter built a booking platform for yoga and pilates studios in Lovable. Her marketing site and app were one React application. A growth agency she hired for paid campaigns sent her a PageSpeed Insights screenshot: a mobile performance score of 31, LCP of 7.8 seconds and poor field data for LCP and CLS. Landing page bounce rates from paid ads were high, and the agency advised fixing speed before spending more.

LaunchStudio's audit found a 2.1 MB JavaScript bundle loaded on the landing page, including the full booking calendar, a charting library and three icon sets. The hero image was a 4.6 MB photo. Two web fonts were loaded in six weights each, a chat widget and two analytics scripts loaded immediately and studio logos without dimensions shifted the layout.

The team split the code by route, removed unused libraries, prerendered the marketing pages, converted and resized images with responsive sizes, preloaded the hero image, reduced fonts to two weights, deferred the chat widget until interaction and added dimensions to all images. Lighthouse CI was added to the deployment pipeline with a performance budget.

**Result:** The mobile performance score rose to 89, field LCP dropped below 2.5 seconds within a month and the agency reported a clear decrease in bounce rate on campaign landing pages.

> *"The app looked finished, but it was carrying everything on every page. Now the landing page loads what it needs and nothing more."*
> - **Iris Sluiter, Founder, StudioRooster (Amersfoort)**

**Cost & Timeline:** €2,000 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### What is a good Lighthouse performance score?

Lighthouse marks 90 and above as good. More important is passing Core Web Vitals for real users: LCP within 2.5 seconds, INP within 200 milliseconds and CLS of 0.1 or less.

### Why is my mobile score much lower than desktop?

The mobile test simulates a mid-range phone on a slower network, so large JavaScript bundles and images have a much bigger effect.

### What are the most common performance problems in AI-built apps?

Large JavaScript bundles, client-side rendering of public pages, unoptimised images, many fonts and third-party scripts, and images without dimensions causing layout shifts.

### Can Manifera improve my app's performance?

Yes. Manifera's engineers analyse bundles, implement code splitting, prerendering and image optimisation and set up performance budgets. LaunchStudio offers this to founders of AI-built apps.

### Does performance affect AI search visibility?

It can. CEO Herre Roelevink notes that fast, well-structured pages are easier for search engines and AI crawlers to process, and they keep visitors who arrive from AI recommendations.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is a good Lighthouse performance score?",
      "acceptedAnswer": { "@type": "Answer", "text": "90+ is good, but real-user Core Web Vitals matter more." }
    },
    {
      "@type": "Question",
      "name": "Why is my mobile score much lower than desktop?",
      "acceptedAnswer": { "@type": "Answer", "text": "Mobile simulates slower devices and networks." }
    },
    {
      "@type": "Question",
      "name": "What are the most common performance problems in AI-built apps?",
      "acceptedAnswer": { "@type": "Answer", "text": "Big bundles, client rendering, large images and third-party scripts." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera improve my app's performance?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, code splitting, prerendering, images and budgets." }
    },
    {
      "@type": "Question",
      "name": "Does performance affect AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, fast pages are easier to crawl and keep visitors." }
    }
  ]
}
</script>