# OnlyAIJobs - Digital Marketing Plan (Brief)

**Date:** 1 December 2026 · **Scope:** 12 months (Dec 2026 → Nov 2027) · **Full plan (Vietnamese):** [`digital_marketing_plan_full_2026-12-01.md`](./digital_marketing_plan_full_2026-12-01.md)

---

**Current state (site checked on 1 December 2026):**
- **1,050 jobs** are live, of which 338 are in the Netherlands (about one third).
- **295 companies** have open jobs, of which 145 are in the Netherlands.
- The site runs in 4 languages, has `JobPosting` schema and a pricing page: the first job is free, then **€20 per credit**.
- The blog has a separate version per language: 40 posts in English, 17 in Dutch. None of them come from the local library of 687 articles.
- The site is not linked to any social media accounts, and GA4 and Google Search Console (GSC) have not been verified yet.

The bottleneck: the site **has enough jobs, but not enough people know about it**.

**5 issues that set the order of work:**
1. **Clicking Apply requires a login.** This creates job seeker accounts, but it may reduce clicks through to employers, and those clicks are the reason employers buy credits. Measure first, then A/B test.
2. **Blog content sits inside an iframe and has no article schema.** AI crawlers struggle to read it. The template must be fixed before the local library is published; until then, publish only 5-10 test articles.
3. **Two blog streams run in parallel.** Merge them: the career path articles already on the site become pillar pages, articles from the local library become supporting articles, and both follow one shared publishing calendar.
4. **No job has salary in its schema.** Add a salary field to the job posting form and show a "Salary shown" label on jobs that include pay.
5. **Basic SEO issues.** 14% of open jobs lack `JobPosting` schema. Only 15 Dutch cities have 5 or more jobs, so most city pages are thin but still indexed. Old `/pages/*` URLs return 404, and there is no `sameAs`.

**Targets for November 2027:**
- 2,000 live jobs
- 3,000 job alert subscribers
- 150 paying employers
- €3,000 credit revenue per month

**North Star:** number of paying employers per month.

**Positioning:** *"Only AI jobs, on the map, close to home."* The product is an AI job board for all of Europe, but paid media is spent only in the Netherlands, with content in Dutch and English.

**5 priorities:**
1. **Measurement (December):**
   - verify GA4 and GSC
   - set up 6 conversion events, using the `data-track` attributes already on the site
   - agree on one UTM convention
   - measure the rate from Apply clicks to clicks through to the company site
2. **Developer SEO fixes, in this order:**
   - jobs missing `JobPosting`
   - blog using an iframe
   - blog missing `BlogPosting` schema and hreflang
   - thin city pages
   - old `/pages/*` URLs returning 404
   - `llms.txt` contradicting the FAQ
   - add `baseSalary`
3. **Content:**
   - publish 5-10 test articles, then scale to 30-60 articles per month once the template is fixed
   - write city articles only for the 15 cities with 5 or more jobs
   - add a Data Engineer role page and province pages
4. **Employers:**
   - first wave: direct outreach to the 145 Dutch companies with open jobs
   - send a job performance email after 7 days
   - run Google Ads and LinkedIn ABM (ads targeted at a list of specific companies)
5. **Job seekers:**
   - job alerts are the main channel for bringing users back
   - create a LinkedIn company page
   - run Meta ads in the 5 cities with the most jobs: Utrecht, Amsterdam, Rotterdam, Eindhoven, Zwolle
   - serve the "career switchers into AI" group with content only, no ad spend yet

**Ad budget (proposed Standard level):** start at €900 in January 2027, rising to €1,500 per month from April. The €1,500 is split as follows:

| Channel | €/month |
|---|---|
| Google | 600 |
| LinkedIn | 400 |
| Meta | 400 |
| Experiments | 100 |

Do not raise the budget while the cost of acquiring one paying employer is above €60.

**Roadmap:**
- **December:** measurement, developer SEO and blog template fixes, test articles, first outreach wave to 145 companies.
- **Q1 2027:** employer-facing ads, steady content publishing, A/B test of the login step before Apply.
- **Q2 2027:** job seeker ads, partnerships with universities and regional organisations.
- **Q3 and Q4 2027:** publish a Dutch AI job market report, consider expanding to Germany or Flanders (Belgium).

**Decisions needed:**
- budget
- owner for each role
- where the jobs on the site come from (crawler or posted by employers)
- current GA4 figures
- who writes the blog on the site, and whether it will share one publishing calendar with the local library
- whether the login step before Apply is a deliberate product decision, and whether it can be A/B tested
- whether the developers can remove the iframe from the blog template in December
