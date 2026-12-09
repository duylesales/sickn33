---
Title: "XML Sitemap for React Apps: Getting Lovable and Vite Pages Discovered by Google"
Keywords: xml sitemap for react apps, sitemap lovable app, vite react seo sitemap, dynamic sitemap supabase, sitemap react website, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# XML Sitemap for React Apps: Getting Lovable and Vite Pages Discovered by Google

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "XML Sitemap for React Apps: Getting Lovable and Vite Pages Discovered by Google",
  "description": "How to create an XML sitemap for React apps built with Lovable, Bolt or Vite: why single-page apps often serve an HTML page instead of a sitemap, how to generate static and dynamic sitemaps from Supabase content, which URLs to include, how lastmod works, how to use sitemap indexes and how to submit and monitor your sitemap in Google Search Console.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-22",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/xml-sitemap-react-apps" },
  "citation": [
    { "@type": "CreativeWork", "name": "Google Search Central: Learn About Sitemaps", "url": "https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview" },
    { "@type": "CreativeWork", "name": "Google Search Central: Build and Submit a Sitemap", "url": "https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap" },
    { "@type": "CreativeWork", "name": "Sitemaps.org: Sitemaps XML Format", "url": "https://www.sitemaps.org/protocol.html" },
    { "@type": "CreativeWork", "name": "Google Search Central: JavaScript SEO Basics", "url": "https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics" },
    { "@type": "CreativeWork", "name": "Google Search Central: Canonicalization", "url": "https://developers.google.com/search/docs/crawling-indexing/canonicalization" }
  ]
}
</script>

An XML sitemap for React apps sounds like a five-minute task: ask your AI tool to add one, deploy, done. Then you open Google Search Console, submit /sitemap.xml and get "Sitemap could not be read" or "Sitemap is HTML". Many apps built with Lovable, Bolt or a Vite React template are single-page applications. When a URL does not exist as a file, the hosting serves index.html, so /sitemap.xml returns your app's HTML shell with a 200 status instead of XML. Even when a sitemap exists, it often lists only the homepage, misses your blog posts or product pages stored in Supabase, or includes URLs that redirect or require login.

This guide explains what a sitemap does, what to include, how to generate static and dynamic sitemaps for React apps and how to submit and monitor them.

## Key Takeaways

- **A sitemap helps search engines discover your URLs**, especially new pages and pages that are poorly linked.
- **In single-page apps, a missing sitemap file often returns index.html** with status 200, which Google cannot read.
- **Include only canonical, indexable, public URLs**: no login pages, redirects, duplicates or noindex pages.
- **Generate sitemaps from your data** for content stored in Supabase, such as blog posts, listings or profiles.
- **Use lastmod only when accurate**; Google ignores priority and changefreq.
- **Submit in Search Console** and reference the sitemap in robots.txt.

## What a Sitemap Does and Does Not Do

Google's sitemap documentation explains that a sitemap is a file where you provide information about pages and their relationships, helping search engines crawl your site more efficiently. It is especially useful for large sites, new sites with few external links and sites with content that is not well linked internally.

A sitemap does not guarantee indexing. Google still decides whether a page is worth indexing based on its content and quality. And a sitemap does not fix rendering problems: if your React pages are empty until JavaScript runs and Google has trouble rendering them, the sitemap only helps Google find URLs, not understand them. Google's JavaScript SEO basics explain how rendering works for JavaScript-based sites.

## The SPA Fallback Problem

Single-page apps typically have a hosting rule: "for any path that is not a file, serve index.html". That makes client-side routing work. But it also means:

| Request | Expected | What an SPA often returns |
| --- | --- | --- |
| /sitemap.xml without a file | 404 or XML | index.html with status 200 |
| /robots.txt without a file | Text file | index.html with status 200 |
| /non-existing-page | 404 status | index.html with status 200, "soft 404" |

Check by opening /sitemap.xml in your browser and viewing the source, or by using a command-line request to see the content type. If you see HTML, the sitemap does not exist as far as search engines are concerned.

## Static Sitemaps for Fixed Pages

If your site has a fixed set of public pages, such as home, pricing, features, about and contact, a static sitemap file is enough. In a Vite project, place `sitemap.xml` in the `public` folder so it is copied to the build output and served as a file. A minimal sitemap following the sitemaps.org protocol:

| Element | Purpose |
| --- | --- |
| urlset | Root element with the sitemap namespace |
| url | One entry per page |
| loc | The full canonical URL, including https |
| lastmod | Date of the last significant change, optional |

Keep URLs consistent with your canonical URLs: same protocol, same domain with or without www and the same trailing slash convention.

## Dynamic Sitemaps for Content in Supabase

Many apps have public pages generated from database content: blog posts, job listings, recipes, public profiles, product pages. A static file cannot keep up. Options:

1. **Build-time generation**: a script runs during the build, queries Supabase for published content and writes sitemap.xml to the output. Simple, but the sitemap only updates when you rebuild.
2. **Serverless function**: an Edge Function or a hosting function that generates the sitemap on request from Supabase, with caching. Always up to date.
3. **Scheduled generation**: a scheduled job writes the sitemap to storage or triggers a rebuild daily.

For a Supabase Edge Function, the function queries published rows, builds the XML with the right content type (`application/xml`) and returns it. Configure your hosting to route /sitemap.xml to that function, or reference the function's URL in robots.txt and Search Console if it is on the same domain.

Only include rows that are public and published. Respect your RLS assumptions: use a query that only returns content meant for anonymous visitors.

## What to Include and Exclude

| Include | Exclude |
| --- | --- |
| Public marketing pages | Login, sign-up and password reset pages |
| Published blog posts and articles | Dashboard and app pages behind login |
| Public listings, products, profiles | Drafts and unpublished content |
| Language versions of pages | URLs that redirect |
| Canonical URLs only | Duplicates with tracking parameters |
| | Pages with noindex |

Google's canonicalization guidance explains that sitemaps are one of the signals for which URL should be considered canonical, so listing non-canonical variants sends mixed signals.

## lastmod, priority and changefreq

Google's build-and-submit documentation states that Google uses the lastmod value if it is consistently and verifiably accurate, and ignores priority and changefreq. So:

- Set lastmod from the content's updated_at column, but only when the visible content actually changed.
- Do not set lastmod to the current time on every request, which makes it meaningless.
- Leave out priority and changefreq, or keep them without expecting effect.

## Large Sites and Sitemap Indexes

A single sitemap can contain up to 50,000 URLs or 50 MB uncompressed. Above that, split it into several sitemaps and create a sitemap index that lists them. Even below the limit, splitting by type, such as one sitemap for blog posts and one for listings, makes it easier to monitor indexing per type in Search Console.

## Multilingual Sites

If your site has Dutch and English versions, include both in the sitemap. You can indicate language alternates with hreflang annotations, either in the HTML head or in the sitemap using xhtml:link elements. Make sure each language version is a real URL, such as /nl/ and /en/, not a language toggle that changes content without changing the URL.

## Submitting and Monitoring

1. Add a line to robots.txt: `Sitemap: https://www.yourdomain.com/sitemap.xml`. Make sure robots.txt itself is a real text file, not the SPA fallback.
2. Submit the sitemap in Google Search Console under Sitemaps.
3. Check the status: Search Console shows whether it was read, how many URLs were discovered and errors.
4. Use the page indexing report to see which submitted URLs are indexed and why others are not.
5. Recheck after significant site changes.

## When the Sitemap Is Not Enough

If Search Console shows pages as "Discovered, currently not indexed" or "Crawled, currently not indexed", the problem is usually not the sitemap. Common causes for React apps:

- Pages render content only after JavaScript and API calls, and rendering is slow or fails.
- Each page has the same title and meta description because the SPA does not update them per route.
- Thin or duplicate content.
- Weak internal linking: pages are only reachable through search or filters.

Solutions include prerendering or server-side rendering for public pages, unique metadata per route and stronger internal links. A sitemap gets pages discovered; content and rendering get them indexed.

## Robots.txt and the Sitemap Together

Robots.txt and the sitemap work as a pair. Robots.txt tells crawlers which paths they may crawl, and its Sitemap line points to your sitemap. In SPAs, the same fallback problem applies: without a real robots.txt file, crawlers receive your HTML. A sensible robots.txt for a typical SaaS marketing site allows public pages, disallows app paths behind login such as /dashboard and /settings, and lists the sitemap. Remember that robots.txt is not a security measure: disallowed paths can still be visited, so protect private pages with authentication, not with robots rules.

Be careful not to block resources Google needs to render your pages, such as JavaScript bundles and CSS. If Google cannot load your JavaScript, it cannot see the content of a client-rendered page at all.

## A Step-by-Step Fix for a Typical Lovable Site

For a typical Lovable or Vite site with a few marketing pages and a Supabase-powered blog, the fix usually looks like this:

1. Confirm the current state by opening /sitemap.xml and /robots.txt and viewing the source.
2. Create a real robots.txt in the public folder with the Sitemap line.
3. Write a build script or Edge Function that generates the sitemap from the static routes plus published blog posts.
4. Make sure each public route sets its own title, meta description and canonical tag.
5. Configure non-existing routes to show a "not found" page and, where the hosting allows it, return a 404 status.
6. Deploy, verify the XML and content type, and submit in Search Console.
7. Check the indexing report after one to two weeks and address any pages that remain unindexed.

## Image and Video Information

If images are important for your traffic, for example product photos on a marketplace or portfolio images, you can add image information to the sitemap using Google's image sitemap extension. Each URL entry can list the images that appear on that page. This helps Google discover images that are loaded by JavaScript or served from a storage bucket on another domain. Make sure image URLs are publicly accessible and stable; signed URLs that expire after an hour are useless in a sitemap. The same applies to video: if videos are central to your pages, a video sitemap or structured data helps search engines understand them.

## Keeping the Sitemap Healthy Over Time

A sitemap is not a one-time task. Sites change: pages are removed, URLs are renamed, new content types are added. A few habits keep it healthy:

- **Remove deleted content quickly.** A sitemap full of URLs that return 404 wastes crawl attention and signals poor maintenance.
- **Update when URL structures change.** If you rename /listings/ to /products/, update the sitemap and set up redirects from old URLs.
- **Add new content types.** When you launch a new public section, add it to the sitemap generation, ideally as a separate sitemap in the index.
- **Check Search Console monthly.** Look at the number of submitted versus indexed URLs per sitemap and investigate large gaps.
- **Test after deployments.** A quick automated check that /sitemap.xml returns XML with the right content type prevents silent regressions after hosting or routing changes.

These checks take minutes and prevent the gradual decay that often follows the initial setup.

## Common Mistakes

- /sitemap.xml returning the SPA's index.html.
- A sitemap with only the homepage.
- Including pages behind login or with noindex.
- lastmod set to the current date for every URL on every request.
- Mixing www and non-www, or http and https.
- Forgetting to regenerate the sitemap when content is published.
- No robots.txt, so the sitemap line is missing too.

## How LaunchStudio Helps

In a Launch Ready project, we fix SPA fallback issues for robots.txt and sitemap.xml, build a dynamic sitemap from your Supabase content, align URLs with canonical tags, add unique metadata per route, set up prerendering for public pages where needed and configure Search Console monitoring.

LaunchStudio is backed by Manifera's 120+ engineers, who build web applications that need to perform in search. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Pho Quang Street in Ho Chi Minh City and Tras Street in Singapore. See [Manifera's web app development services](https://www.manifera.com/services/web-app-develop/) or [book a free 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: 400 Listings Google Could Not Find

Matthijs Bulten built a marketplace for second-hand sailing equipment in Lovable with Supabase. Sellers created listings, each with its own URL. After four months, Google had indexed the homepage and two category pages, but none of the 400 listings. Search Console reported that his sitemap was HTML. His AI tool had created a sitemap component as a React page, which rendered XML-like text inside the app's HTML.

LaunchStudio confirmed that /sitemap.xml and /robots.txt both returned the SPA's index.html. Listings were only reachable through the search page, and every listing had the same page title.

The team created a Supabase Edge Function that generated the sitemap from active listings with accurate lastmod values from the updated_at column, configured hosting to route /sitemap.xml and /robots.txt correctly, added unique titles and descriptions per listing, introduced category pages with links to listings and prerendered public pages so their content was visible without running JavaScript. The sitemap was submitted in Search Console.

**Result:** Within six weeks, more than 300 listings were indexed, and organic traffic to listing pages became the marketplace's largest source of new buyers.

> *"I had a sitemap page that looked right to me and meant nothing to Google. Now new listings show up in search within days."*
> - **Matthijs Bulten, Founder, ZeilMarkt (Lemmer)**

**Cost & Timeline:** €1,800 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Why does Google say my sitemap is HTML?

In single-page apps, a missing sitemap file often falls back to index.html with status 200. Serve a real XML file or a function with the application/xml content type.

### Which URLs belong in a sitemap?

Only public, indexable, canonical URLs, such as marketing pages and published content. Exclude login pages, app pages, drafts, redirects and noindex pages.

### Does Google use priority and changefreq?

No. Google ignores priority and changefreq. It uses lastmod when the value is consistently accurate.

### Can Manifera improve SEO for my React app?

Yes. Manifera's engineers implement sitemaps, metadata, prerendering and server-side rendering for public pages. LaunchStudio offers this to founders of AI-built apps.

### Does a sitemap help with AI search visibility?

Indirectly. CEO Herre Roelevink notes that pages need to be discoverable and indexable before search engines and AI assistants can use them, and a clean sitemap supports that.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why does Google say my sitemap is HTML?",
      "acceptedAnswer": { "@type": "Answer", "text": "The SPA fallback serves index.html; serve real XML instead." }
    },
    {
      "@type": "Question",
      "name": "Which URLs belong in a sitemap?",
      "acceptedAnswer": { "@type": "Answer", "text": "Public, indexable, canonical URLs only." }
    },
    {
      "@type": "Question",
      "name": "Does Google use priority and changefreq?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, only an accurate lastmod is used." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera improve SEO for my React app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, sitemaps, metadata and prerendering." }
    },
    {
      "@type": "Question",
      "name": "Does a sitemap help with AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, by making pages discoverable." }
    }
  ]
}
</script>