# OnlyAIJobs - Comprehensive Marketing Research & In-Depth Marketing / Digital Marketing Recommendations

> **Date:** 15 Dec 2026 · **Site:** onlyaijobs.eu · **Planning horizon:** Dec 2026 → Dec 2027
> **Based on:** a direct review of the site on 15 Dec 2026 (`llms-full.txt`, pricing page, About, blog, a sample of 45 job pages site-wide and 89 Dutch job pages) and external research (Indeed, Indeed Hiring Lab, CBS, UWV, Rijksoverheid, European Parliament, Google Search Central, OpenAI, LinkedIn). **Round 2 (same day):** added market research (Intelligence Group, Techleap, Dealroom, Eurostat, Lightcast/Stanford AI Index, ESB, Robert Half) and 20 new competitors (including substitutes), plus an employer coverage analysis built from the site's own data (§3.7-3.9, §4.4-4.9). Every source URL in §13 was checked as loading on 15 Dec 2026, except items explicitly marked "unverified".
> **Relationship to earlier documents:** [`digital_marketing_plan_full_2026-12-01.md`](./digital_marketing_plan_full_2026-12-01.md) and [`digital_marketing_plan_update_2026-12-01.md`](./digital_marketing_plan_update_2026-12-01.md) remain the channel execution plans. This file **does not rewrite** them. It adds what was missing: market research, competitors, regulation and user behaviour, and from these it derives strategic choices and deeper digital tactics. Where this file differs from the 1 Dec plan, this file takes precedence.
> **No access** to GA4, Search Console or the admin. All numeric targets are proposals and should be recalibrated once real data is available.
> **Language note:** this is the English version of [`marketing_research_strategy_2026-12-15.md`](./marketing_research_strategy_2026-12-15.md) (Vietnamese). Dutch search terms and product copy are kept in Dutch on purpose.

---

## Contents

1. [Executive summary](#1-executive-summary)
2. [Status on 15 Dec 2026: what has changed](#2-status-on-15-dec-2026-what-has-changed)
3. [Market research](#3-market-research)
4. [Competitors and competitive landscape](#4-competitors-and-competitive-landscape)
5. [SWOT](#5-swot)
6. [Strategic choices](#6-strategic-choices)
7. [Four differentiating "bets"](#7-four-differentiating-bets)
8. [In-depth digital marketing by channel](#8-in-depth-digital-marketing-by-channel)
9. [Employer pricing and packages](#9-employer-pricing-and-packages)
10. [Measurement, KPIs and budget](#10-measurement-kpis-and-budget)
11. [90-day and 12-month roadmap](#11-90-day-and-12-month-roadmap)
12. [Risks, compliance and open questions](#12-risks-compliance-and-open-questions)
13. [Sources](#13-sources)

---

## 1. Executive summary

### 1.1 Seven key findings

| # | Finding | Why it matters |
|---|---|---|
| 1 | **The job inventory is growing fast but drifting away from Europe.** 1,418 jobs (1 Dec: 1,050). US jobs rose from 105 to **511** in two weeks, more than the Netherlands (357). European jobs are now only **54%** of the inventory | The `.eu` domain, the "European job board" schema and the Brabant story all say "Europe, close to home". A Dutch user opening `/jobs` sees jobs in Mountain View, Baltimore and Racine. This is **the biggest positioning risk right now** |
| 2 | **The Netherlands is a slow AI adopter.** According to Indeed, the share of Dutch job postings mentioning AI terms only rose from 1.7% (2019) to 2.5% (end of 2025), the lowest in the comparison group; Ireland is at 11.2% | The supply of pure AI jobs in the NL is limited, so OnlyAIJobs cannot win on "more jobs" alone. It has to win on **specialisation, locality and data** |
| 3 | **The Dutch ICT market has cooled.** CBS: 15.1k open ICT vacancies at the end of 2025, versus a peak of 26.8k in Q1 2022. UWV: shortage is easing but still large; the sector hires few career switchers | Employers are cost-conscious. €20 per job is a major advantage. The "career switcher" persona is hard to convert into hires |
| 4 | **Salary transparency is a well-timed opportunity.** Only 48% of Dutch job postings show a salary (Indeed, May 2026). 63% of Dutch job seekers are more likely to apply when a salary range is shown. The Dutch pay transparency bill went to Parliament on 21 May 2026, targeting 1 Jan 2027, but is likely to slip to 1 Jul 2027 or 1 Jan 2028 | On OnlyAIJobs, in a sample of 89 Dutch jobs: 25% have a "Salary" field, another 20% mention pay in the description, but **0% have `baseSalary` in the schema**. This is the cheapest way to gain visibility on Google and a PR story at the same time |
| 5 | **The AI Act classifies AI-targeted job advertising as high-risk.** Annex III, point 4(a) explicitly names "to place targeted job advertisements". The application date for stand-alone systems has moved to **2 Dec 2027** (Digital Omnibus, Regulation (EU) 2026/1744) | Any "AI matching" feature or AI-ranked job alert needs a compliance analysis before it is built. It is also a valuable content topic for employers |
| 6 | **Job seekers already use AI to look for work.** OpenAI: about one third of users in a sample of 13,000 had used ChatGPT at least once for job searching; about 30% of those conversations were career exploration | GEO is no longer a side channel. A daily-updated `llms-full.txt` is a rare asset, but the brand entity (About, legal entity, `sameAs`) is still empty, so AI tools find it hard to trust and cite the site |
| 7 | **The niche AI job board market is shifting.** aijobs.net, one of the large international AI job boards, now 301-redirects to foorilla.com, a broader AI information platform (hiring, research, code, venture) | The biggest niche competitor is moving away from a "job board only" positioning. The gap for a **European, address-level, salary-transparent AI job board** is widening |

### 1.2 Ten priority recommendations

1. **Lock in a "Europe first" positioning** and build it into the product: default to a Europe filter for European users, set a KPI of "European jobs ≥ 70%", and clearly label non-European jobs (§6.1).
2. **Make salary transparency a proprietary advantage:** `baseSalary` in the schema, a "Salary shown" label and filter, a quarterly "Salary Index", and a pay transparency guide for employers (§7.1).
3. **Publish a monthly "AI Jobs Index" from the site's own data.** It is the cheapest source of backlinks, PR and AI citations (§7.2).
4. **A regional AI employer map** with regional organisations, true to the Brabant → Randstad story (§7.3).
5. **Product-led growth loops:** employers claim their company page and receive performance emails, a "Hiring on OnlyAIJobs" badge, job alerts (§7.4).
6. **Fix the four remaining SEO/GEO blockers** still present on 15 Dec:
   - blog post bodies are still inside an `iframe srcdoc`
   - about 16% of jobs lack `JobPosting`, including the newest ones
   - 0% of jobs have `baseSalary`
   - About has no legal entity and no `sameAs`

   Add the **Indexing API** for job pages, as Google recommends it for JobPosting (§8.1).
7. **Filter out competing job sources:** Jobgether (15 jobs) and Actcareers (15 jobs) appear as "employers". Jobs from other aggregators dilute quality and create duplicate content (§8.1).
8. **Systematic B2B sales** across three customer tiers (AI scale-ups, consultancies, agencies), with a value ladder from free job → 5-credit pack → featured job → annual plan (§8.8, §9).
9. **LinkedIn is the main social channel, with data-driven content.** A weekly "AI-vacatures deze week" post generated from the inventory, plus founder-written posts (§8.5).
10. **Measure first, spend later.** Track referrals from AI tools (chatgpt.com, perplexity.ai, gemini) in GA4. Keep the rule "do not increase budget while cost per paying employer exceeds €60" (§10).

### 1.3 Round 2 additions: six new findings on market and competitors

| # | Finding | Action |
|---|---|---|
| 8 | **AI is already a real job search channel in the NL.** The share of active job seekers using ChatGPT, Gemini or Claude to find vacancies rose from 5.6% to 15.7% in two years (Intelligence Group, Oct 2026). Indeed Career Scout is live in the NL | Promote GEO to a primary channel; optimise so AI assistants cite OnlyAIJobs (§3.9) |
| 9 | **There is a direct niche competitor: NLPPeople.** It has 243 Dutch jobs (OnlyAIJobs: 357) and sells postings at €249-499 | €20 is about 12 times cheaper, so a featured job priced at €49-99 can be tested (§4.5, §4.6) |
| 10 | **Employer coverage is low.** Only 4 of the top 50 Dutch AI startups (Dealroom) have jobs on the site; ASML, Adyen and Optiver have 0 jobs; 0 of the 11 newest Dutch employers on NLPPeople have jobs on the site | Build an "NL AI Employers 100" list; coverage KPI ≥ 40/100 by end of Q1 2027 (§4.7) |
| 11 | **A competitor already does salary transparency: EuroTopTech.** It estimates pay for every tech job in Europe; only 10% of Dutch software jobs show a salary range | Differentiate on **employer-published salaries** for AI jobs in the NL (§4.5) |
| 12 | **AI is spreading beyond tech, while entry-level jobs shrink.** 58% of Dutch job titles containing "AI" are outside the tech sector (Indeed); the share of entry-level vacancies fell from over 20% to 10.3% (Intelligence Group) | Add an "AI in business" category with clear criteria; content about landing a first AI job for persona A (§3.8) |
| 13 | **January is the peak job search month.** Job searches at the end of January 2026 were 27% higher than in early December, while new vacancies fell 3% (Indeed) | Concentrate job alerts and job-seeker ads in weeks 2-5 of January; pitch employers with "more candidates, fewer vacancies" (§3.9) |

---

## 2. Status on 15 Dec 2026: what has changed

### 2.1 Comparison with the 1 Dec 2026 review

| Metric | 1 Dec 2026 | 15 Dec 2026 | Comment |
|---|---|---|---|
| Open jobs (`llms-full.txt`) | 1,050 | **1,418** (+35%) | Strong growth in two weeks |
| US jobs | 105 (10%) | **511 (36%)** | Almost 5x; more than the Netherlands |
| Dutch jobs | 338 (32%) | 357 (25%) | Slight increase, falling share |
| European jobs (EU + UK + CH + NO) | - | 772 (**54%**) | Just over half |
| Companies with open jobs | 295 (145 in NL) | **444 (161 in NL)** | Bigger outreach list |
| Dutch cities with most jobs | Utrecht 62, Amsterdam 59 | Amsterdam 72, Utrecht 38, Rotterdam 33, Eindhoven 33, Voorburg 15, Zwolle 11 | Amsterdam has moved ahead |
| Job pages with `JobPosting` | ~86% | **38/45 sampled (84%)** | The newest job (ID 17079) still lacks schema |
| Job pages with `baseSalary` | 0/69 | **0/45** site-wide, **0/89** Dutch sample | Not fixed |
| Blog body in `iframe srcdoc` | Yes | **Still yes** | Not fixed |
| About: legal entity, founder, `sameAs`, social links | No | **No** | Not fixed |
| Pricing | First job free; 1 credit €20, 2 credits €35, 5 credits €85 (excl. VAT) | **Unchanged** | |
| `llms.txt` | "Employers post jobs from an employer account" | **Unchanged**, still contradicts the FAQ "no account needed" | Align them |

### 2.2 Mix of Dutch jobs (357 jobs)

| Title group | Jobs | Share |
|---|---|---|
| Contains "senior" | 51 | 14% |
| Contains "lead" | 14 | 4% |
| Contains "junior" | 11 | 3% |
| Contains "intern" or "stage" | 16 | 4.5% |
| Contains "trainee" or "graduate" | 0 | 0% |

**Consequence:** Persona A (students, recent graduates) and persona E (career switchers) are heavily targeted by the blog, but the Dutch inventory for them is very thin. Do not spend ad money on these two groups until there are at least about 60 junior, intern or stage jobs in the NL. Content and job alerts are enough to bring them in.

**Dutch employers with the most jobs:** Artefact 13, Starapple 11, Deloitte 9, ServiceNow 6, Microsoft AI 6, Zekerheyd 6, Zonneplan 6, Axians 6, Eraneos 6, Cisco 5, CLEVR 5, Prosus 4, Zscaler 4, Axelera AI 4, Bol.com 4. These are the first 15 accounts to nurture (§8.8).

### 2.3 Salary on Dutch jobs (sample of 89 jobs, 15 Dec 2026)

| Status | Jobs | Share |
|---|---|---|
| "Salary" field shown on the page (e.g. "Salary €3,500 - €4,150") | 22 | 25% |
| No Salary field, but the description mentions pay in euros | 18 | 20% |
| **Total with salary information** | **40** | **45%** |
| `baseSalary` in JSON-LD | 0 | 0% |

The 45% figure is close to Indeed's 48% for the whole Dutch market. The system **already has a structured salary field** but does not output it to the schema. Fixing this is a small technical change with a large impact: Google for Jobs displays pay from `baseSalary` (as shown in Google's JobPosting documentation). This proprietary number can also be used as a PR story (§7.1).

### 2.4 New data quality issues

| Issue | Evidence | Recommendation |
|---|---|---|
| Competing aggregators appear as "employers" | Jobgether 15 jobs, Actcareers 15 jobs | Remove or noindex jobs sourced from aggregators. Keep only jobs from the original employer or clearly identified agencies |
| Inconsistent country names | 345 "Netherlands" and 12 "The Netherlands" | Normalise. Otherwise country pages, filters and data reports are split in two |
| Odd territories | "Virgin Islands (British)" 5, "Bermuda" 3 | Usually the company's registered legal address, not the place of work. Review how location is extracted |
| No job has "remote" in the location field | 0/1,418 | Remote exists as a filter but not in the location data. Review the labelling |

---

## 3. Market research

### 3.1 AI hiring demand in the Netherlands: below Europe, but under pressure to catch up

**Data (Indeed, press release 10 Feb 2026):**
- Share of Dutch job postings with AI terms: **1.7% (2019) → 2.5% (end of 2025)**.
- Same period: Ireland 4.2% → 11.2%, Spain 3.1% → 10.7%, United Kingdom 2.2% → 6.1%.
- Indeed sees no "post-ChatGPT acceleration" in the Netherlands as in other countries.
- Indeed cites an earlier survey: **59% of Dutch workers already use AI at work**, but only **36% of organisations have an internal AI policy**.
- Indeed mentions the Nationaal AI Deltaplan (late 2025), which calls for more AI adoption and reskilling.

**Interpretation for OnlyAIJobs:**
- The number of pure AI jobs in the Netherlands is capped by how fast companies adopt AI. Competing on "more jobs than Indeed or LinkedIn" is impossible.
- The gap between "workers already use AI" and "companies are not yet hiring for AI" creates content demand from employers: how to write a JD for an AI role, which AI role to hire first, market salary levels.
- Policy pressure (the Deltaplan) makes the "keep AI talent in the region" story a good fit for regional organisations and government (persona D).

### 3.2 The Dutch ICT market: cooling, cost-conscious

**Data:**
- **CBS:** at the end of 2025 there were **15.1k open ICT vacancies**, versus a peak of **26.8k** in Q1 2022. Employment in the ICT sector reached 622k in 2024.
- **UWV:** the shortage of ICT workers is easing but still large. Reasons UWV gives:
  - restructuring in information and communication, often explained by investment in AI
  - bankruptcies
  - productivity gains
- **UWV:** the information and communication sector rarely lowers its hiring requirements and **takes on fewer career switchers (zij-instromers)** than other sectors. About 5,300 ICT workers were on unemployment benefit (WW) in April 2025, out of nearly 560,000 people working in ICT occupations.

**Interpretation:**
- Employers are price-sensitive. **€20 per job versus a sponsored-job budget on Indeed or LinkedIn** is a strong sales message and should lead the `/for-employers` page and the ads.
- Experienced ICT job seekers laid off in restructurings (aged 27-50 according to UWV) are **a new group not yet in the personas**. They need city-based job alerts and "from software engineer to ML engineer" content.
- Persona E (career switchers from outside ICT) suits educational and brand content. Do not measure this group on short-term conversion.

### 3.3 Salary transparency: the law is coming, the market is not ready

**Data:**
- **Indeed Hiring Lab (7 May 2026):** only 48% of Dutch job postings show a salary; Germany 12%, Spain 17%, France 43%, UK 56%. Progress has barely moved in two years. Hiring Lab stresses that the directive only requires employers to give candidates pay information **before the interview**, not necessarily in the job posting.
- **Indeed NL (7 May 2026):** **63%** of Dutch job seekers are more likely to apply when a posting shows a salary range; **70%** think a salary range should be standard. Postings for highly qualified roles more often lack pay because salary is negotiated. That is exactly the AI job segment.
- **Rijksoverheid (21 May 2026):** the bill "Wet implementatie Richtlijn loontransparantie mannen en vrouwen" was submitted to the Tweede Kamer, with an intended start date of 1 Jan 2027. The bill includes:
  - a ban on asking candidates about their most recent salary
  - a requirement for an objective job evaluation and classification system
  - reporting duties: companies with 150+ employees report for the first time by 7 Jun 2028 at the latest; companies with 100-150 employees report in 2031
- **Rendement (22 Sep 2026) and Dirkzwager (17 Sep 2026):** the Tweede Kamer has scheduled the plenary debate for week 2 of 2027, so **1 Jan 2027 is no longer feasible**. The two likely dates are 1 Jul 2027 or 1 Jan 2028.

**Interpretation:** over the next 6-12 months, every employer in the NL will be reading up on loontransparantie. OnlyAIJobs can be the place that:
- shows which AI jobs include pay (product),
- publishes actual AI pay levels by city and role (data),
- explains to employers how to prepare (content).

**Content caveat:** do not write that the law requires salary *in the job posting*. The directive requires pay information before the interview. The Dutch start date is not yet fixed, so always say "expected".

### 3.4 The EU AI Act and recruitment

**Data:**
- **AI Act Annex III, point 4(a):** AI systems used for recruitment or candidate selection are high-risk, "in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates".
- **European Parliament (Legislative Train):** the Digital Omnibus on AI was adopted by Parliament on 16 Jun 2026 and by the Council on 29 Jun 2026. It was published in the Official Journal on 24 Jul 2026 as Regulation (EU) 2026/1744. Application dates for the high-risk rules:
  - **2 Dec 2027** for stand-alone systems (Annex III)
  - 2 Aug 2028 for systems embedded in products

**Interpretation for product and marketing:**
- **Product:** if OnlyAIJobs uses AI to decide who sees which job (AI-ranked job alerts, profile-targeted job ads), that feature may fall under Annex III. Recommendations:
  - keep job alerts based on **criteria the user selects** (category, city, job type), because they are transparent and easy to explain;
  - get a legal analysis before building "AI matching".
- **Marketing:** "We don't rank candidates with AI; you choose, we show" is a trust message that fits the European market.
- **Content:** employers using AI tools to screen CVs need to know the 2 Dec 2027 deadline. An article "The AI Act for employers: which recruitment tools are high-risk" serves persona C. The blog already has an "EU AI Act Engineer" article for persona B.

### 3.5 Job seeker behaviour: search, AI and Google for Jobs

**Data:**
- **OpenAI Economic Research (The Prompt):** in a sample of more than 600,000 conversations from 13,000 adult US users (May 2024 → Jul 2025):
  - about 3.5% of conversations related to job searching;
  - about one third of users had used ChatGPT at least once for job searching;
  - of the job search conversations: about one third were for preparing CVs and cover letters, almost 30% for career exploration, 20% for communicating with recruiters.

  This is US data, used to show a trend, not as a figure for the Netherlands.
- **Google Search Central (JobPosting documentation):**
  - Google recommends using the **Indexing API instead of sitemaps** for job posting URLs, because the API prompts Googlebot to crawl sooner.
  - `baseSalary` is a documented property with examples.
  - `directApply` is a property whose use Google says it is "still developing".
- **Google Indexing API:** only usable for pages with `JobPosting` (or livestreams), suited to "websites with many short-lived pages, like job postings".

**Interpretation:**
- **Three "entry points" for AI job seekers**, in order of investment:
  1. Google Search and Google for Jobs (schema, Indexing API, category and city pages);
  2. AI tools (ChatGPT, Perplexity, Gemini) when users ask about careers, salaries, companies;
  3. LinkedIn and communities.
- "Career exploration" content makes up much of what people ask AI. The blog's career-path series (AI Agent Engineer, Inference Engineer...) is on the right track, but **it has to come out of the iframe** before AI tools can read it.

### 3.6 Hiring seasonality (for scheduling)

| Period | What happens | Action |
|---|---|---|
| Jan-Mar | Students look for graduation internships (afstudeerstage) and autumn internships; employers open new annual budgets. **Indeed: job searches at the end of Jan 2026 were 27% higher than early Dec, new vacancies fell 3%** (§3.9) | Employer campaign; "AI-stage zoeken" content; outreach to career services; **concentrate job alerts and job-seeker ads in weeks 2-5 of January** |
| Apr-Jun | Graduation season approaches; junior jobs increase | Job alerts for students; social media for persona A |
| Jul-Aug | Summer, slower hiring | Half-year data report; refresh old content |
| Sep-Nov | Hiring picks up again; year-end budgets | Second employer campaign; sell the 5-credit pack |
| Dec | Holidays, low hiring | Full-year AI Jobs Index, PR, plan for next year |

> The table is based on the academic calendar and budget cycles common in the Netherlands. Check it against GA4 data and the site's own monthly new-job volume after 12 months.

### 3.7 Market size and the Dutch AI ecosystem (round 2 addition)

**Digital talent supply:**
- **Eurostat (2025 data):** the EU has **10.45 million** ICT specialists, **5.0%** of total employment (1 in 20 people in work). Women account for 19.5%. The Netherlands is among the countries where the share of women in ICT grew fastest over the decade (+5.7 percentage points).
- **CBS (30 Mar 2026):** **84%** of Dutch people have at least basic digital skills, the highest in the EU (EU average 60%). **89%** of companies with 10-250 employees reach a basic level of digital intensity (provisional; EU 71%).
- **Interpretation:** the Netherlands has an excellent digital workforce, but as §3.1 shows, demand for specialist AI hiring is lower than in countries such as Ireland or Spain. This gap is why OnlyAIJobs should sell **the "talent is available, AI jobs are still scarce" story** to employers (AI jobs posted here face less competition) and to regional organisations (§7.3).

**The AI employer ecosystem:**
- **Techleap, State of Dutch Tech 2026 (TNO and DutchNews, 11 Feb 2026):**
  - 11,301 active tech companies;
  - **€2.64 billion** in venture capital in 2025 (+11%);
  - AI companies received **27%** of all venture capital in the NL, below the European average of 32%;
  - about **three quarters** of AI funding came from abroad, mainly from the US;
  - **most Dutch AI specialists choose secure jobs at large companies rather than startups**;
  - the number of new startups (raising more than €100,000) fell for the second year in a row, to 117.
- **Dealroom (list updated 1 Nov 2026):** the top 50 Dutch AI startups have raised a combined **US$4.7 billion** and include 5 unicorns. The three strongest hubs: **Amsterdam, Eindhoven, Utrecht**.
- **IO+ (6 Aug 2026), citing the European AI Economy report by Crunchbase and HumanX:**
  - European AI startups raised a record **US$23 billion** in the first half of 2026;
  - about **55%** of European venture capital went to AI (the year before it was just over a third);
  - two large rounds with Dutch roots: CuspAI (US$450 million, Series B) and General Intuition (US$320 million, Series A).
- **Stanford AI Index 2026 (HAI, 13 Apr 2026):** the number of AI scholars moving to the US has **fallen 89% since 2017**, and 80% in the last year alone.

**Implications:**
1. **The target account list already exists:** the 50 startups on the Dealroom list plus the large corporates. §4.7 shows OnlyAIJobs currently covers very few of them.
2. **The "stay in Europe" story:** the flow of AI talent to the US is slowing, while AI funding in Europe is rising sharply. The message "Build your AI career in Europe" is backed by data and fits the `.eu` positioning.
3. **Dutch AI startups struggle to hire:** talent prefers large companies. Startups need a place to tell their hiring story, and a branded company page (§9) fits this group.

### 3.8 Hiring demand: AI spreads beyond tech, entry-level jobs shrink (round 2 addition)

| Signal | Data (verified) | Source |
|---|---|---|
| Overall demand is cooling | On 22 May 2026, the number of postings on Indeed NL was **17%** above the Feb 2020 baseline but **8% lower than a year earlier**, and down 2.5% month on month. The NL is still above Germany (+10%), Belgium (0%), France (-3%) | Indeed NL, 2 Jun 2026 |
| AI spreads beyond tech | **58%** of Dutch job titles containing "AI" are **outside the technology sector** (sales, marketing, HR, legal, customer service). The number of AI job titles has **quadrupled since 2022**. US 63%, Germany 59%, France and UK 54%, Spain 36% | Indeed NL, 21 Jul 2026 |
| AI skills in job postings globally | Share of postings requiring AI skills: Singapore about 4.8%, Hong Kong 3.5%, Luxembourg 3.4%, Spain 3.3%, US 2.6%. In the US, **agentic AI** skills rose from 0.06% to 0.23% of postings in one year. Python is the most requested specialised skill | Lightcast, data for the Stanford AI Index 2026 |
| Entry-level jobs halved | The share of entry-level vacancies fell from over 20% to **10.3%** in three years. In IT alone, almost **70%** of positions for junior web and app developers disappeared in one year | Intelligence Group (via AD), Accountant.nl 19 Dec 2025 |
| Young people hit first | Employment of young people in occupations most exposed to GenAI **fell 13%**. The authors note it is too early to call this a structural change | ESB (Groenewegen, Van Limbergen, Vrieselaar), 22 Jan 2026 |
| Premium for GenAI skills | **37%** of IT hiring managers pay more for people with generative AI skills; 37% offer higher salaries than originally planned; **75%** are willing to negotiate base salary | Robert Half NL, "IT: salary and hiring trends for 2027" |

**Implications:**
1. **Widen the definition of "AI job", in a controlled way.** More than half of AI job titles are outside tech (AI Business Consultant, AI Sales Specialist, Projectleider AI-implementatie). Add an **"AI in business"** category (AI product, consulting, implementation, training) with a clear rule: AI must be a core part of the job, not just "knows how to use ChatGPT". This category grows the Dutch inventory without breaking the "only AI" positioning.
2. **Persona A (students, recent graduates) is genuinely struggling.** Entry-level jobs have halved. Do not run ads for this group (keep the decision in §2.2), but content such as **"Hoe kom je aan je eerste AI-baan in 2027"**, based on real data, has search demand and PR value.
3. **The market needs salary data.** 37% of IT employers pay a premium for GenAI skills, but nobody publishes that premium for the Dutch AI market specifically. This is a topic for the "Salary Index" (§7.1).
4. **Add "Agentic AI" and "LLM engineering" tags** to jobs and category pages, as these are the fastest-growing skill groups.

### 3.9 Channel behaviour: AI becomes a job search channel, big players build AI into their products (round 2 addition)

**AI is already a real job search channel in the Netherlands.** According to a survey by Intelligence Group and the Academie voor Arbeidsmarktcommunicatie (HR Praktijk, 13 Oct 2026):
- the share of **active job seekers** using ChatGPT, Gemini or Claude to find vacancies rose from **5.6% to 15.7%** in two years;
- across the **whole working population**, it rose from **3.1% (Q3 2024) to 10.3% (Q3 2026)**;
- among **people who actually changed jobs**, it is **16.1%** (4.9% two years earlier);
- Geert-Jan Waasdorp (Intelligence Group) expects AI to become **a top-3 job search channel for knowledge workers before the end of 2027**;
- the number of marketing vacancies asking for **GEO** knowledge rose from 382 (end of 2024) to **1,082 (Q3 2026)**; 8 in 10 of these come from direct employers.

**Employers are changing how they approach candidates.** According to the "Stand van Werven" survey (HR Praktijk, 16 Feb 2026):
- **61%** of organisations already state pay in their vacancies, another 6% will soon, and 14% have not prepared at all for the pay transparency law. This sample differs from Indeed's (48%), so the two figures should not be compared directly;
- the biggest recruitment challenges in 2026 are:
  - retaining talent (45%);
  - reaching talent (44%);
  - finding the right candidates (43%);
  - attracting talent with the employer brand (37%);
  - persuading candidates to apply (36%).
- **Legal note (Rendement, 19 May 2026):** stating pay in the vacancy "hoeft niet, mag wel", i.e. not required but allowed. This matches the caveat in §3.3.

**Indeed and LinkedIn have built AI assistants into job search:**
- **Indeed Career Scout** (launched 10 Sep 2025) already has a Dutch-language help page. Users can search for jobs in their own words, see pay and reviews before applying, write a CV and practise interviews. At the same time Indeed launched **Talent Scout** for employers.
- **LinkedIn** has opened AI-powered job search (describing a dream job in natural language) for Spanish, German, French and Portuguese (Social Media Today). **The article does not mention Dutch.** At the time of checking, no source confirmed the feature is available in Dutch.

**Seasonality with data:** according to Indeed (23 Feb 2026), at the end of January 2026 job searches were **27% higher than in the first half of December**, the strongest January rise in years. Meanwhile employers posted **3% fewer** new vacancies. Scientific research and development was the exception, with new vacancies **up 10%**.

**Implications:**
1. **GEO is a primary channel, not an experiment.** One in six people who changed jobs used AI to find work. The GEO tracking prompt set (§8.4) should include Dutch prompts such as "Welke bedrijven in Eindhoven zoeken een ML engineer?".
2. **There is a gap for Dutch-language AI job search.** Indeed already has Career Scout in the NL. For LinkedIn, no source confirms Dutch support. OnlyAIJobs should not build its own chatbot (AI Act risk, §3.4), but should make its data **the easiest for AI assistants to cite**: a bilingual `llms-full.txt`, city pages with short and accurate answers, complete schema.
3. **Weeks 2-5 of January are the peak of job-seeker demand.** Concentrate job alert emails, LinkedIn posts and job-seeker ad budget in this period. At the same time, tell employers: "January has more candidates and fewer vacancies, so post now".
4. **Sell to employers on their actual pain:** "reaching" and "finding the right people" (44% and 43%). The message should be "only AI professionals see your job", not just "cheap".
5. **GEO roles are a new job group worth watching.** GEO and "AI marketing" could be added to the "AI in business" category (see §3.8).

---

## 4. Competitors and competitive landscape

### 4.1 Competitor map

| Group | Competitor | Model (verified) | Strengths | Weaknesses OnlyAIJobs can exploit |
|---|---|---|---|---|
| Large general job board | **Indeed NL** | Free posting. Gesponsorde Vacatures (sponsored jobs): flexible budget, Indeed suggests a budget based on title, location and job content; Standard and Premium plans | Huge traffic; owns the top of Google for "machine learning vacatures", "data science vacatures", "ai engineer vacatures" | AI jobs are buried among millions of others; companies that pay more show first; no address-level view |
| Professional network | **LinkedIn** | Free posting with limited visibility, or paid promotion (Hiring Pro) | Professional network; title-based targeting | Job seekers complain about recruiter messages; promoting jobs is expensive for SMEs; not focused on AI |
| International AI job board | **aijobs.net** | As of 15 Dec 2026, **301-redirects to foorilla.com**, a broad AI platform (hiring, media, research, code, venture). Posting price: a third-party comparison site lists "from US$197/job", **unverified** | Long-standing brand, global reach | Turning into an "AI information hub"; no European or local angle; much higher price |
| Startups and tech jobs | **Wellfound** | Has a "machine learning engineer, Western Europe" page | Startups, funding, equity | Startup-only; no NL or address-level angle |
| Job aggregators | **Jooble**, **Jobgether** | Jooble NL has a "traineeship artificial intelligence" page. Jobgether currently has jobs on OnlyAIJobs itself | Broad coverage, programmatic SEO | Thin, duplicate pages; no editorial value |
| Recruitment agencies | E.g. **Starapple** (11 Dutch jobs on OnlyAIJobs) | Placement fees | Relationships, active sourcing | Both a competitor (for candidates) and a **potential customer** (posts many jobs) |

### 4.2 Positioning map

```
                     AI-SPECIALIST
                         ▲
     aijobs.net ●        │        ● OnlyAIJobs (target)
     (→ foorilla,        │          AI-only + address + salary + €20
      global)            │
  GLOBAL ◄───────────────┼─────────────► LOCAL / EUROPEAN
                         │
     LinkedIn ●          │        ● Indeed NL
     Wellfound ●         │        ● Jooble NL
                         │
                     GENERALIST
```

**The empty square:** "AI only" + "European and local at address level" + "salary transparency" + "SME pricing". No competitor holds all four. **The US share of 36% pulls OnlyAIJobs towards the left of the map**, exactly where aijobs.net and LinkedIn are stronger.

### 4.3 Competitors' search strength (observed 15 Dec 2026)

- For Dutch queries such as "machine learning vacatures", "data science vacatures", "ai engineer vacatures", "junior machine learning engineer vacatures", the reference search results are **almost entirely Indeed NL's programmatic search pages**, plus Jooble.
- **Consequence:** competing head-on with Indeed on generic keywords is expensive and slow. Focus on:
  1. **long-tail keywords combining AI + city + level** (e.g. "AI stage Eindhoven", "ML engineer Utrecht hybride"), where city and category pages benefit from specialisation;
  2. **informational keywords** (salary, career paths, companies), where Indeed is weak;
  3. **Google for Jobs**, where OnlyAIJobs jobs are shown next to Indeed jobs if the schema is correct and includes salary.

### 4.4 Extended competitor list (round 2 addition)

The table in §4.1 covers only six main groups. The table below adds **20 new competitors and substitutes** (Jobgether, Jooble and aijobs.net are already in §4.1). Most were checked directly on 15 Dec 2026; anything from a secondary source is marked.

| Group | Competitor | What was verified | Threat to OnlyAIJobs | Response |
|---|---|---|---|---|
| **Niche AI job boards (direct)** | **NLPPeople** (nlppeople.com) | 11,466 AI, ML and data jobs from 4,289 employers in 50 countries; **243 jobs in the NL**. Since 2013, legal entity NLPPeople OÜ (Tallinn, Estonia). Also sells AI consulting to SMEs. Pricing: see §4.6 | **High.** Same niche, similar number of Dutch jobs (OnlyAIJobs: 357), long-standing brand | Win on addresses, salary, price and Dutch-language content; see §4.5 |
| | **aijobs.net → foorilla.com** | Already in §4.1 | Medium, declining | Keep monitoring |
| | **DataTalent**, **Towards AI** | According to 365 Data Science (24 Apr 2026, secondary source): ranked among the top data and AI job boards. DataTalent focuses on the UK and Europe; Towards AI is a community with job listings | Low in the NL | Learn from Towards AI's "community and content plus jobs" model |
| **European tech job boards with salary data** | **EuroTopTech** (eurotoptech.com) | 1,056 ML engineer jobs in Europe; **1,315 software jobs in the NL**. Each job shows an **estimated total compensation** and **"kept per year"** (money left after living costs). Publishes the share of jobs with a pay range: 15% (ML, Europe), 10% (software, NL) | **High for Bet 1 (salary).** They already do "salary transparency through data" for European tech | Do not compete on Europe-wide total comp. Focus on **employer-published salaries** for AI jobs in the NL, by city (§7.1) |
| | **JustJoin.it**, **Djinni** | From search results (pages did not load when checked): JustJoin.it calls itself the "#1 job board for tech in Europe" (Polish origin); Djinni has an ML/AI category and many remote jobs for Eastern Europe | Low in the NL | No direct competition |
| **Academic and research job networks** | **ELLIS** (ellis.eu/jobs) | Pan-European AI network of excellence. The jobs page lists PhD, postdoc and scientist roles; has a **monthly jobs newsletter** and a **job submission form** | Low (different segment) | **Partner** rather than competitor: submit Dutch research jobs to ELLIS, ask for a link exchange |
| | **AcademicTransfer** | Academic and PhD jobs in the NL; offers CV Match and Research Match | Low to medium for PhD and research jobs | Do not repost their jobs; link out when users search for PhDs |
| **Career networks with AI matching (NL)** | **Magnet.me** | Rotterdam-based, since 2012; describes itself as an "AI-powered career network" with **450,000+ talents and 6,000+ companies** | **Medium** for persona A (students, recent graduates) | Do not compete for students; partner on content if needed |
| **All-in-one tech hiring platforms** | **Welcome to the Jungle** (merged with Otta) | "Welcome Hiring Suite" with employer brand, job matching, sourcing, ATS. Pricing by quote. Over 4,500 teams | Medium for scale-ups with budget | OnlyAIJobs is the cheap, fast, no-demo option |
| **English-language job aggregators in the NL** | **English Job Search NL** (englishjobsearch.nl), **Built In Amsterdam** | English Job Search: 785 English-language "engineer" jobs in Amsterdam. Built In has AI and tech job pages for Amsterdam | Medium for internationals in the NL | Add an "English-speaking" filter and an "AI jobs in English in Amsterdam" page |
| **Data and AI recruitment agencies** | **Harnham** | Treats the NL as a core market for data and AI recruitment; has an Amsterdam office | Medium (competes for candidates) | **Potential tier 1 customer** (§8.8), like Starapple |
| **Large general job sites in the NL** | werkzoeken.nl, Nationale Vacaturebank, Randstad, YoungCapital, Werken voor Nederland | See traffic in §4.8 | Low for specialist AI jobs, high for generic keywords | Do not compete on generic keywords |
| **AI job search assistants (substitutes)** | **Indeed Career Scout**, **LinkedIn AI job search**, ChatGPT/Gemini/Claude | See §3.9 | **High and rising.** Users may never visit a job board | GEO: get AI assistants to cite OnlyAIJobs (§8.4) |
| **Pay-per-click or pay-per-post aggregators** | **Jobgether**, **Jooble** | Jobgether's and Jooble's sites blocked automated access when checked. According to Betterteam and comparison sites: Jobgether about **US$199-200/job**, Jooble mainly **pay-per-click**. **Not verified on the original sites** | Medium | Filter aggregator jobs on the site (§1.2, recommendation 7) |

### 4.5 Profiles of the two closest competitors

**NLPPeople, the most direct competitor**

| Aspect | NLPPeople | OnlyAIJobs |
|---|---|---|
| Scope | Global, 50 countries; 243 Dutch jobs | Europe-focused (54% in practice); 357 Dutch jobs |
| Price | €249/job; €499 featured; €199/month for CV database access | First job free; €20/job; €17/job in a 5-pack |
| Moderation | A team reviews every job; jobs stay live for 1 month | No published moderation process |
| Additional revenue | CV database and AI consulting for SMEs | None yet |
| Retention channel | Daily or weekly job digest, "no tracking" | Job alerts (per the 1 Dec plan) |
| Weaknesses | No detailed addresses or map; English-only interface; many non-European jobs (US 4,505, India 1,526) | No brand yet; About has no legal entity |

**Lesson:** users in this niche already accept paying **€249 for one AI job**, so OnlyAIJobs' €20 is **about 12 times cheaper**. This cuts both ways. It is a strong reason to test **higher price points for featured jobs and jobs with extra services** (§4.6). But a price that is too low can also make large employers doubt the quality. NLPPeople also shows that a **CV database** and **consulting** are two additional revenue streams a niche job board can have. OnlyAIJobs should consider a CV database once it has enough users, and only once GDPR and the AI Act are handled.

**EuroTopTech, the competitor to Bet 1 (salary transparency)**

- They have shown that **salary data attracts tech job seekers**: every job has an estimated total comp and the amount kept per year.
- Their published figure, **only 10% of Dutch software jobs show a pay range**, is far below Indeed's 48% for the whole market. This suggests that **well-paid tech jobs are the least transparent group**, as noted in §3.3.
- **How to differentiate:** EuroTopTech uses its own **estimates**. OnlyAIJobs should use **employer-published salaries**, label them "Salary shown by employer", and publish the share every quarter in the AI Jobs Index. This is a metric employers can improve themselves (by posting pay), which makes it a good topic for PR and sales.

### 4.6 Posting price comparison

| Platform | Price per job (excl. VAT) | Verification status |
|---|---|---|
| **OnlyAIJobs** | First job free; €20; €17 in a 5-pack | Verified on the site |
| **NLPPeople** | €249 (Regular); €499 (Featured) | Verified on the pricing page |
| **EuroTechJobs** | Free (low visibility); €680 (Standard); €1,020 (High Visibility) | **Unverified**, per Betterteam |
| **aijobs.net** | From US$197 | **Unverified**, per Betterteam (§4.1) |
| **Jobgether** | About US$199-200 | **Unverified**, per Betterteam |
| **Indeed NL** | Free, or a flexible sponsored-job budget | Verified (§4.1) |
| **LinkedIn** | Free with limited visibility, or paid promotion | Verified (§4.1) |
| **Welcome to the Jungle** | By quote, packages by number of roles | Verified (no figures published) |

**Proposed changes to §9 (hypotheses to test):**
- **Keep €20 as the entry point.** It is still the strongest message for SMEs.
- **Test a higher featured job price**, moving from "+€30" to **two price points, €49 and €99** (A/B by month). Even €99 is cheaper than NLPPeople's Regular job.
- **Add a "Featured + LinkedIn boost" package** (about €149): a featured job plus a dedicated LinkedIn post on the OnlyAIJobs page and one slot in the job alert. Sell it to tier 2 (AI scale-ups).
- Once view and click data exist (§7.4), **publish the median number of Apply clicks** per job to prove value, rather than competing on price alone.

### 4.7 Employer coverage analysis (original data, 15 Dec 2026)

The company list in `llms-full.txt` (1,418 jobs) was compared with three external lists:

| Comparison list | Result | Note |
|---|---|---|
| **Top 50 Dutch AI startups (Dealroom)** | Only **4 of 50** have at least one job on OnlyAIJobs: Axelera AI (4), Vitestro (1), AnywhereNow (1), Hadrian (1) | Not yet checked whether the other 46 are hiring for AI roles. This is the list to check and contact |
| **Largest tech employers in the NL on EuroTopTech** (Tesla 145, ASML 120, Booking.com 100, Adyen 72, JD.com 71, Mistral AI 42, Databricks 37, Google 31, Amazon 28, Optiver 27) | **ASML, Adyen, Optiver: 0 jobs** on OnlyAIJobs. Booking.com and Tesla 1 job each; Mistral AI 3; Databricks 4 | EuroTopTech's counts are software jobs in general, not only AI |
| **The 11 employers behind NLPPeople's 12 newest Dutch jobs** (Rabobank, Signify, Rijk Zwaan, TreeHouse, Data Tribes, Mozaik, Humanoids, Dorst & Lesser, Prijsvrij.nl, Forexx Group, LearnEd) | **0 of 11** have jobs on OnlyAIJobs | The two inventories barely overlap |

**Make-up of OnlyAIJobs' Dutch inventory:**
- 357 jobs from 220 companies.
- The biggest posters are consultancies and agencies: Artefact 13, Starapple 11, Deloitte 9.
- Cities: Amsterdam 72, Utrecht 38, Rotterdam 33, Eindhoven 33, Voorburg 15, Zwolle 11.

**Conclusions:**
1. **Coverage is the biggest weakness on the supply side.** AI candidates in the NL look for names like ASML, Adyen, Rabobank, Signify, Optiver. If they don't find them, they go back to Indeed or LinkedIn.
2. **30-day action:** build an **"NL AI Employers 100"** list made up of the 50 Dealroom companies, the corporates above, and banks and insurers with AI teams. For each company, record the careers page and ATS (Greenhouse, Lever, Workday...). Then:
   - for companies with a public feed, **collect AI jobs from the official careers page** (if the site owner agrees, see question 3 in §12.2);
   - for companies without jobs on the site, **reach out** using the B2B process (§8.8), opening with "Your AI roles are missing from Europe's AI-only job board. First post free".
3. **New KPI:** cover at least 40 of the 100 companies on the "NL AI Employers 100" list by end of Q1 2027 and 70/100 by end of Q2 2027.
4. **Turn coverage into content:** "De 100 bedrijven die in Nederland AI-talent zoeken" is a pillar article that can be updated quarterly, with value for SEO, GEO and PR.

### 4.8 Traffic of Dutch job sites (Semrush estimates, Nov 2026)

Semrush's "Recruitment & Staffing" category (excludes Indeed and LinkedIn):

| # | Site | Visits/month | Main channel |
|---|---|---|---|
| 1 | werkzoeken.nl | 1.45 million | Direct |
| 2 | nationalevacaturebank.nl | 853,000 | Search |
| 3 | randstad.nl | 788,000 | Search |
| 4 | youngcapital.nl | 683,000 | Search |
| 5 | werkenvoornederland.nl | 559,000 | Direct |
| 9 | glassdoor.nl | 375,000 | Search |

- Semrush notes that of the top 100 sites in this category, **56 are mainly driven by direct traffic**, 33 mainly by search, and only 3 rely on social.
- **Implication:** job sites win in the NL through **return habits** (direct traffic: job alerts, bookmarks, apps), not just SEO. For OnlyAIJobs, **job alerts and email** (§8.6) matter as much as SEO. The metric to track is **the share of direct and email traffic** in GA4.
- These are third-party estimates, to be used only for comparing rankings, not as absolute numbers.

### 4.9 Updated positioning map

```
                         AI-SPECIALIST
                             ▲
   NLPPeople ●               │            ● OnlyAIJobs (target)
   (global, €249)            │              AI-only + address + salary + €20
   aijobs.net/foorilla ●     │            ● ELLIS / AcademicTransfer
                             │              (research, partners)
  GLOBAL ◄───────────────────┼─────────────────► EUROPEAN / LOCAL
                             │            ● EuroTopTech (tech, estimated pay)
   LinkedIn (+AI search) ●   │            ● Magnet.me (Dutch students)
   Wellfound ●               │            ● Indeed NL (+Career Scout)
   Welcome to the Jungle ●   │            ● werkzoeken.nl, NVB
                             │
                         GENERALIST
```

**Competitive conclusions after round 2:**
1. The square "AI-specialist + European and local + employer-published salaries + SME pricing" **is still empty**. The closest competitor on each dimension is:
   - NLPPeople on AI specialisation, but global and expensive;
   - EuroTopTech on salary, but general tech and using estimates;
   - Indeed on locality, but a general site.
2. **The biggest threat is not another job board but AI assistants** (Indeed Career Scout, ChatGPT). The defence is to become **the source of European AI job data that AI assistants trust and cite**.
3. **The weakness to fix before spending on marketing is employer coverage** (§4.7). Good marketing with an inventory missing ASML, Adyen and Rabobank will not bring users back.

---

## 5. SWOT

| Strengths (S) | Weaknesses (W) |
|---|---|
| AI, ML and Data only; 1,418 jobs, 444 companies | European jobs only 54%; positioning diluted |
| Address-level job display, on a map | Blog in an iframe; AI tools cannot read it |
| Cheap and simple (first job free, €17-20/job) | 0% `baseSalary`; about 16% of jobs lack `JobPosting` |
| `llms.txt` and `llms-full.txt` updated daily | No legal entity, founder or social media on the site |
| 4 languages (NL, EN, DE, FR) | Login wall before Apply |
| Origin story Brabant → Randstad | Very few junior and intern jobs in the NL (about 7%) |
| Bank of 1,000+ unpublished articles | Competing aggregators have jobs on the site; country data not normalised |
| Larger Dutch inventory than NLPPeople (357 vs 243) | Low employer coverage: 4 of the top 50 AI startups (Dealroom); 0 jobs from ASML, Adyen, Optiver (§4.7) |

| Opportunities (O) | Threats (T) |
|---|---|
| Dutch pay transparency law 2027-2028; only 48% of Dutch jobs show pay | The NL is a slow AI adopter; total supply of AI jobs is limited |
| aijobs.net is pivoting to a broader platform; the "European AI job board" niche is opening up | Indeed owns the top of Google for generic keywords |
| Job seekers ask AI about careers; few competitors invest in GEO | ICT market cooling; employers cutting budgets |
| The AI Act creates content demand from employers | AI Act: AI matching features may be high-risk |
| Nationaal AI Deltaplan and regional organisations care about AI talent | Employers objecting to crawler-collected jobs (if any) |
| Agencies and consultancies post many jobs (Artefact, Starapple, Deloitte) | Name easily confused with aijobs.net, ai-jobs.net, aijobs.ai |
| AI as a job search channel (15.7% of active job seekers); European AI funding rising sharply; AI talent flow to the US slowing | AI assistants (Indeed Career Scout, ChatGPT) may replace job boards |
| Niche competitors charge €249-499 per job, so there is room to raise prices | NLPPeople (AI-specialist) and EuroTopTech (salary data) occupy part of the positioning square |

---

## 6. Strategic choices

### 6.1 Positioning: lock in "Europe first", in the product and not just in the words

The 1 Dec plan chose "European product, spend in the Netherlands". Since then, US jobs have grown almost fivefold. **Three options are proposed**; pick one:

| Option | Description | Pros | Cons | Recommendation |
|---|---|---|---|---|
| A. Keep US jobs, but prioritise Europe in the product | European users see European jobs first by default (or a pre-set "Europe" filter). Non-European jobs get a clear country label. Homepage and meta quote European figures only | Keeps the English long-tail SEO from US jobs; stays true to the `.eu` positioning | Needs dev work (geo-based filtering) | ✅ **Recommended** |
| B. Cap the share of non-European jobs | Set a ceiling, e.g. ≤ 30% of the inventory | Clear positioning | Loses potential traffic; requires deciding which jobs to drop | Use if A cannot be done in Q1 |
| C. Become a global AI job board | Change meta, schema and messaging | Larger inventory | Head-on with aijobs.net/foorilla and LinkedIn; loses the local story; the `.eu` domain no longer fits | ❌ Not recommended |

**New positioning KPIs:**
- European jobs ≥ 70% on the default listing page for European users;
- Dutch jobs ≥ 30% of the inventory by end of Q2 2027.

### 6.2 Brand platform

| Element | Proposed content |
|---|---|
| **Brand promise** | "Every AI job in Europe, at the right address, with salary when possible, without the noise." |
| **Three pillars** | 1. **Only AI** (no wading through thousands of IT jobs) · 2. **Close to you** (map by address, by region) · 3. **Transparent** (salaries, public posting prices, no AI ranking of candidates) |
| **Proof points** | 1,418 jobs, 444 companies (update with European figures); real company names (Booking.com, Mistral AI, Axelera AI, Bol.com, Prosus...); 45% of Dutch jobs include pay information; €20 per job |
| **Personality** | Practical, specific, data-driven; no exaggeration |
| **Test taglines (in addition to the 4 taglines in the 1 Dec plan)** | 🇳🇱 *AI-vacatures. Met adres. Met salaris.* · 🇬🇧 *Europe's AI jobs, mapped and priced.* · 🇬🇧 *Only AI jobs. Real addresses. Real salaries.* |
| **Name architecture** | Use "OnlyAIJobs.eu" consistently in content, schema and social media to avoid confusion with aijobs.net, ai-jobs.net, aijobs.ai |

### 6.3 Personas (updated)

Keep the five personas A-E from the 1 Dec plan, **add persona F** and change the order of priority:

| Persona | Change |
|---|---|
| **F. ICT professionals recently laid off in restructurings** (aged 27-50, per UWV) | New. They have software and data skills, want to move into ML or MLOps, and need work close to home. Channels: Google, LinkedIn, job alerts. Content: "Van software engineer naar ML engineer", "Bedrijven in <regio> die AI-engineers zoeken" |
| C. Hiring manager / recruiter | Still priority 1 (revenue). Split into 3 tiers (§8.8) |
| B. Experienced AI engineer | Priority 2 |
| D. Regional organisations | Higher priority: partners for the "Regional AI map" (§7.3) |
| A, E | Content and job alerts only, until there are at least about 60 junior, intern or stage jobs in the NL |

---

## 7. Four differentiating "bets"

The 1 Dec plan describes *what to do on each channel*. This section describes **four initiatives** that make OnlyAIJobs different from Indeed and LinkedIn. Each one feeds several channels at once.

### 7.1 Bet 1: The most salary-transparent AI job board in the Netherlands

**Rationale:** only 48% of Dutch jobs show pay (Indeed); 63% of job seekers are more likely to apply when a salary range is shown; the law is coming; the site already has a salary field but does not output it to the schema.

| Area | Specific task | Owner | When |
|---|---|---|---|
| Product | Output `baseSalary` (MonetaryAmount, minValue/maxValue, unitText MONTH or YEAR) for every job with a Salary field | Dev | Dec 2026 |
| Product | "Salary shown" label on job cards; "Alleen vacatures met salaris" filter; sort by salary | Dev | Jan 2027 |
| Product | Job posting form: prominent salary field, with the hint "63% of Dutch job seekers prefer jobs with a salary range (Indeed, 2026)" | Dev + marketing | Jan 2027 |
| Data | Quarterly **"AI Salary Index NL"**: median salary ranges by role and city, publishing only groups with at least 10 jobs with pay | Marketing + data | First edition Feb 2027 |
| Content | Guide "Loontransparantie voor AI-werkgevers: wat verandert er en wanneer" (NL + EN), always describing the start date as "expected" | Content | Jan 2027, update when the law passes |
| PR | Story: "45% AI-vacatures op OnlyAIJobs noemt salaris; markt gemiddeld 48%" → track progress each quarter | PR | Feb 2027 |
| Sales | Incentive: jobs with pay are boosted to the top of the weekly job alert (if this model is chosen, the ranking rule must be public) | Product | Q2 2027 |

**KPIs:**
- share of Dutch jobs with structured salary: 25% → 50% (Q2) → 65% (Q4);
- 100% of jobs with pay have `baseSalary`.

### 7.2 Bet 2: "AI Jobs Index" - a data engine for PR, SEO and GEO

**Rationale:** OnlyAIJobs owns data nobody else has in this form: AI jobs by address, company, category, level and salary, updated daily. Journalists, AI tools and regional organisations all need sourced figures.

**Formats:**

| Product | Cadence | Content | Distribution |
|---|---|---|---|
| "AI-vacatures deze week" | Weekly | 10 notable new jobs, top cities, companies newly hiring | LinkedIn, newsletter, job alert |
| **AI Jobs Index NL / Europe** | Monthly | Jobs by country and city, top categories, top companies, junior share, share with salary; month-on-month comparison | `/en/ai-jobs-index` page (HTML, no iframe), PDF, LinkedIn, press |
| AI Salary Index | Quarterly | §7.1 | Press, blog, LinkedIn |
| Annual report | December | Year in review, role trends | PR, regional partners |

**Methodology rules (mandatory):**
- State the source as "open jobs on OnlyAIJobs.eu on date X" and the scope (not the whole market).
- Do not call it "the Dutch AI market". Call it "AI jobs on OnlyAIJobs".
- Remove aggregator jobs and duplicates before counting.
- Publish a separate methodology page. This helps journalists and AI tools trust the source.

**GEO impact:**
- Each index has an HTML page with a question-style title ("Hoeveel AI-vacatures zijn er in Nederland?"), data in tables and an update date. This is a format AI tools cite easily.
- Add the index links to `llms.txt`.

### 7.3 Bet 3: A regional AI employer map

**Rationale:** the origin story (Brabant → Randstad) is the one asset that cannot be copied, but today it only lives on the About page. Regional organisations want to retain young talent, and the Deltaplan is pushing AI adoption.

**What to do:**
1. **Regional pages** (e.g. "AI-werkgevers in Noord-Brabant", "AI-werkgevers in Utrecht"), each with:
   - a map of companies with open jobs;
   - the number of open jobs;
   - a list of companies;
   - a hand-written introduction;
   - links to the city pages.

   Index a region only when it has 15 or more jobs.
2. **A partnership package for regional organisations** (Brainport, provincie, gemeente, science parks, hogescholen):
   - embed a widget with the region's AI job map on their site, with a backlink;
   - a quarterly regional report;
   - co-host an annual "AI Careers Night".
3. **Regional PR story:** "X AI-bedrijven in Brabant zoeken nu talent", with figures from the index, sent to local media.

**Note:** organisation names are examples only. Identify the person responsible for workforce or talent at each organisation before reaching out.

**KPIs:**
- 3 regional pages above threshold in Q1 2027;
- 1 regional partner embedding the widget in Q2 2027;
- 5 backlinks from `.nl` domains of public or educational organisations by Q4 2027.

### 7.4 Bet 4: Product-led growth loops

| Loop | Mechanism | Technical requirement |
|---|---|---|
| **Claim your company page** | A company with jobs on the site receives the email "Your AI job is live on OnlyAIJobs. Claim your company page" → creates an account → posts the next job free → buys credits | Claim flow; email domain verification |
| **Performance email** | 7 days after posting: views, Apply clicks, compared with the category median → offer of a 5-credit pack | Per-job metrics storage (`data-track-job-id` suggests this is feasible) |
| **"Hiring on OnlyAIJobs" badge** | Employers place the badge on their careers page, linking to their OnlyAIJobs company page → backlinks and awareness | SVG badge set and embed snippet |
| **Job alert → share** | Every alert email has a "Stuur door naar een collega" (forward to a colleague) button | UTM-tagged link |
| **Index → backlinks** | Press and blogs cite the index → backlinks → SEO → more job seekers → more employers | §7.2 |

---

## 8. In-depth digital marketing by channel

> Each section only lists what is **new or different** from the 1 Dec plan. Anything not mentioned stays as in that plan.

### 8.1 Technical SEO and Google for Jobs (status on 15 Dec)

| # | Task | Priority | Status 15 Dec | Notes |
|---|---|---|---|---|
| T1 | Render blog post bodies directly in `<article>`, remove `iframe srcdoc` | 🔴 | Not done | Blocks all SEO and GEO value of the blog. Must be done before publishing more posts |
| T2 | `JobPosting` on 100% of open jobs | 🔴 | 84% in sample; newest job ID 17079 missing | Check the render condition; add an automated test that flags open jobs without JSON-LD |
| T3 | `baseSalary` when a Salary field exists | 🔴 | 0% | §7.1 |
| T4 | **Indexing API** for new, updated and closed jobs | 🟡 | Unknown | Google recommends the Indexing API for job postings, with sitemaps for the rest |
| T5 | Remove or `noindex` aggregator jobs (Jobgether, Actcareers...) | 🟡 | Newly found | Avoid duplicate content and avoid "advertising" competitors |
| T6 | Normalise countries ("The Netherlands" → "Netherlands") and odd legal locations (Bermuda, BVI) | 🟡 | Newly found | Affects country pages, filters and data reports |
| T7 | About page: legal entity, KvK number, founding year, founder, `sameAs` | 🟡 | Not done | E-E-A-T and avoiding brand confusion |
| T8 | `llms.txt`: fix the "employer account" sentence to match the FAQ; add links to the AI Jobs Index and regional pages | ⚪ | Not done | AI tools quote sentences from `llms.txt` |
| T9 | City pages with fewer than 3 jobs: `noindex, follow` | 🟡 | Per the 1 Dec plan | Keep |
| T10 | Default to European jobs for European users | 🟡 | New | §6.1 |

### 8.2 Programmatic SEO: page matrix

| Page type | URL pattern (example) | Index threshold | Expected pages | Priority |
|---|---|---|---|---|
| Category × country | `/en/jobs/category/machine-learning?country=nl` → should get a clean URL `/en/netherlands/machine-learning-jobs` | ≥ 10 jobs | ~20-30 | Q1 |
| City | Already exists | ≥ 3 jobs (index), ≥ 5 jobs (with hand-written intro) | ~40 in Europe | Q1 |
| Region / province | New (§7.3) | ≥ 15 jobs | 5-8 in the NL | Q1-Q2 |
| City × job type (stage, internship) | `/en/eindhoven/ai-internships` | ≥ 5 jobs | Few, seasonal | Q1 (internship season) |
| Company | Already exists | Has open jobs or a hand-written description | ~444 | Live |
| Salary by role | `/en/salaries/machine-learning-engineer-netherlands` | ≥ 10 jobs with pay | 5-10 | Q2, after §7.1 |

**Thin-page rules:**
- Every programmatic page has at least one paragraph with real data (job count, top companies, share with salary), updated automatically.
- Pages below threshold: `noindex, follow` and excluded from the sitemap.

### 8.3 Content and blog

**Current state:**
- The on-site blog (about 41 EN posts) is written by someone else and is mostly about career paths.
- The local bank has 1,000+ unpublished articles in EN and NL across several clusters: decision, local, localEU, random.

**Recommendations:**

1. **One editorial board, one calendar.** Merge the two streams. On-site posts are the pillars, local posts are satellites. Check for topic overlap before publishing.
2. **Four content clusters along the funnel:**

| Cluster | Persona | Examples | Links to |
|---|---|---|---|
| Career paths (existing) | B, E, F | AI Agent Engineer, Inference Engineer, "Van software engineer naar ML engineer" | Category pages |
| Salary and market | B, C | AI Salary Index, "ML engineer salaris Utrecht" | Salary pages, index |
| Local | A, B, F | "AI-werkgevers in Eindhoven", "AI-stage in Brabant" | City pages, regional pages |
| Employers | C | Loontransparantie, the AI Act for employers, how to write a JD for an AI role, "Which AI role to hire first" | `/for-employers`, `/add-a-vacancy` |

3. **Publishing cadence after T1 is fixed:**
   - first 2 weeks: 1 post/day, then check the index rate in GSC;
   - if ≥ 60% are indexed: increase to 40-50 posts/month as in the 1 Dec plan;
   - if < 50%: stop increasing and fix quality.
4. **Update the article bank before publishing:**
   - old CTAs (the `info@` email) become a link to `/add-a-vacancy`;
   - posts saying "there are no job alerts" must be corrected;
   - posts mentioning the pay transparency start date must say "expected".
5. **Refresh:** posts with market data are reviewed every 6 months; set `dateModified`.

### 8.4 GEO: getting mentioned and cited by AI tools

| Area | Specific task |
|---|---|
| Readability | T1 (removing the iframe) is a prerequisite. Check monthly with `curl` using the GPTBot, ClaudeBot and PerplexityBot user agents (commands in the appendix of the 1 Dec plan) |
| Entity | About with legal entity; `Organization` with `sameAs` to LinkedIn; consistent brand description across the site, LinkedIn and directories (e.g. a Crunchbase company page if available) |
| Citable content | Index and salary pages have a short answer at the top, data tables, an update date and the methodology |
| `llms.txt` | Fix the contradiction; add the index, regional pages, salary pages |
| **Tracking prompt set** | Every month, test 20 prompts on ChatGPT, Perplexity, Gemini and Google AI Overviews and record whether OnlyAIJobs is mentioned or cited. Examples: "Best job boards for AI jobs in the Netherlands", "Waar vind ik AI-vacatures in Eindhoven?", "Machine learning engineer salary Netherlands 2027", "AI internships Brabant", "Which companies hire AI engineers in Utrecht?" |
| Measurement | In GA4, create an "AI assistants" channel group for the referrers chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com |

### 8.5 Social media

**LinkedIn is the main channel** (personas B, C, D, F). Three formats per week:

| Day | Format | Source |
|---|---|---|
| Monday | Carousel "AI-vacatures deze week in Nederland": 8-10 jobs, top cities, new companies | Generated from `llms-full.txt` |
| Wednesday | One number from the index (e.g. "Amsterdam heeft nu 72 open AI-vacatures op OnlyAIJobs") | AI Jobs Index |
| Friday | An employer post (salary, AI Act, writing JDs) or a career-path post | Blog |

**Other channels:**
- **Founder-led:** 2 posts/week from the founder's personal account (the Brabant story, data, lessons from building a marketplace). On LinkedIn, personal accounts usually reach further than company pages.
- **Employee and partner advocacy:** tag companies in the "deze week" post. Many will reshare because the post is about their jobs.
- **Communities (Reddit, Discord, Dutch data Slack groups):** answer questions only. Share the index when people ask about the market. No disguised advertising.
- **Instagram and TikTok:** keep as in the 1 Dec plan (seasonal tests for persona A only), once there are enough junior and internship jobs in the NL.

### 8.6 Email and CRM

Keep the flows from the 1 Dec plan. **Additions:**

| Flow | New / changed |
|---|---|
| Job alert | Add "Jobs with salary" and "New companies in your region" blocks; forward-to-a-colleague button |
| Job seeker newsletter (monthly) | New: condensed AI Jobs Index + 1 career-path post + 1 regional story |
| Employers: day-7 performance email | Comparison with the category median (needs data) |
| Employers: loontransparantie | New: 3-email series on the pay law (timing, what to prepare, how to show pay on OnlyAIJobs) |
| Segmentation | By role (seeker/employer), country, category, city, level |

### 8.7 Paid advertising

Keep the campaign structure and budget scaling rules from the 1 Dec plan, but **reallocate** based on the research:

| Change | Reason |
|---|---|
| Google Ads copy for employers leads with price: "AI-vacature plaatsen: eerste gratis, daarna €20" | The ICT market is cost-conscious (§3.2); price is the clearest difference from Indeed and LinkedIn |
| Add an employer keyword group about the pay law ("loontransparantie vacature", "salaris in vacature verplicht") leading to the guide | Research demand rises before the start date; cheaper than "vacature plaatsen" keywords |
| **Do not** run ads for personas A and E until there are at least about 60 junior, intern or stage jobs in the NL | Their inventory is too thin (§2.2) |
| LinkedIn Matched Audiences: upload the 161 Dutch companies with open jobs, the 15 key accounts in §2.2, and the consultancy and agency list | ABM |
| Meta: keep complying with the Special Ad Category (Employment) | As in the 1 Dec plan |
| **Do not** target job ads with a self-built AI model based on personal profiles | AI Act Annex III 4(a) (§3.4) |
| Do not bid on competitor brands (Indeed, LinkedIn, aijobs) | Brand and legal risk; high cost |

### 8.8 B2B sales to employers

**Three ideal customer profile (ICP) tiers:**

| Tier | Examples on the site | Need | Main offer | Channel |
|---|---|---|---|---|
| **1. AI/data consultancies and agencies** (post many jobs) | Artefact (13), Starapple (11), Deloitte (9), Eraneos (6), Axians (6), CLEVR (5) | Regular high-volume posting | Volume packs (10/25 credits), annual plan | Personal email + phone + LinkedIn |
| **2. Scale-ups and AI companies** | Axelera AI, Mistral AI, Prosus, Bol.com, Zonneplan | Finding the right AI people, employer branding | Featured jobs, branded company page | LinkedIn ABM + email |
| **3. SMEs hiring 1-3 AI roles per year** | Most of the 161 Dutch companies | Cheap, simple | First job free → €20/job | Google Ads + automated email |

**Outreach sequence for tiers 1-2 (4 steps over 14 days):**
1. **Day 0 (email):** "Je AI-vacature staat op OnlyAIJobs" + job link + views (if available) + invitation to claim the company page.
2. **Day 3 (LinkedIn):** connect with the Talent Acquisition Lead or Engineering Manager, with one personalised sentence.
3. **Day 7 (email):** index data (e.g. the number of ML jobs in their city) + package offer.
4. **Day 14 (final email):** "Your next free job is still available" + link to book a 15-minute call.

**Compliance:** only send to work addresses related to recruitment; rely on legitimate interest, with an opt-out; do not buy lists (as in the 1 Dec plan).

**Targets:**
- 15 tier 1-2 accounts contacted personally in Jan 2027;
- 50 emails/week for tier 3;
- tier 1-2 reply rate ≥ 15%.

### 8.9 Partnerships, communities and events

| Partner | New proposal | Timing |
|---|---|---|
| Regional organisations | "Regional AI map" package (§7.3) | Q1-Q2 |
| University and hogeschool career services | "AI-stages in <regio>" page with widget; send seasonal internship lists | Jan-Mar, Sep |
| AI/data study associations | Small sponsorship in exchange for a link on the partner page and an "AI careers" session | Q1-Q3 |
| AI/ML meetups | Show "AI-vacatures deze maand" at events; sponsor drinks | Q2-Q4 |
| Job aggregators (Jooble, Adzuna...) | Submit an XML feed to drive traffic to job pages (**terms unverified**, check each partner page) | Q2 |
| Dutch tech media (Emerce, Computable...) and local media | Receive the monthly index and quarterly Salary Index | From Feb 2027 |

### 8.10 Conversion rate optimisation (CRO) - test hypotheses

| # | Hypothesis | Test | Metric |
|---|---|---|---|
| 1 | The login wall before Apply reduces clicks to the company site | 50% of users can Apply without logging in, with a job alert prompt after the click | Outbound Apply clicks / job page session; new accounts |
| 2 | A "Salary shown" label increases clicks on jobs | Label vs no label on job cards | Job card → job page CTR |
| 3 | A job alert sign-up box on the listing page increases sign-ups | Floating box after 50% scroll | Sign-ups / session |
| 4 | Stating the price in the CTA increases job postings | "Post your AI job" vs "Post your first AI job free, then €20" | Form start → form submit |
| 5 | European users who see European jobs by default stay longer | Default filter on vs off | Bounce rate, job pages / session |

---

## 9. Employer pricing and packages

**Current:** first job free; 1 credit €20; 2 credits €35; 5 credits €85 (excl. VAT). The pricing page mentions "custom hiring plans, enterprise packages".

**Versus the market:**
- Far cheaper than the "from US$197/job" a third-party comparison site lists for aijobs.net (unverified).
- About 12 times cheaper than NLPPeople (€249/job, verified). The full comparison and the proposal to price featured jobs at €49-99 are in §4.6. **Where §4.6 and the table below differ, §4.6 applies.**
- Simpler than Indeed's and LinkedIn's sponsored-job budgets, which depend on the market and are only known after posting.

Low prices help market entry, but €20 per job hardly covers advertising costs. **Proposed tests (hypotheses, data needed to decide):**

| Package / add-on | Proposal | For | Purpose |
|---|---|---|---|
| 10- and 25-credit packs | E.g. €160 and €375 | Tier 1 | Retain consultancies and agencies |
| **Featured job** | E.g. +€30: pinned at the top of the category or city for 14 days, a dedicated block in the job alert | Tier 2 | Higher revenue per job. **Note:** must be clearly labelled "Featured" to keep the "level playing field" promise |
| Branded company page | E.g. €49/month: photos, video, company values, all jobs | Tier 2 | Recurring revenue |
| SME annual plan | E.g. €299/year for up to 10 jobs | Tier 3 | Predictable cash flow |
| Regional partner package | By agreement | Persona D | §7.3 |

**Principles:**
- Publish all prices.
- No hidden placements: every paid placement is labelled.
- Keep "first job free" as the entry point.

---

## 10. Measurement, KPIs and budget

### 10.1 Metric tree

```
North Star: paying employers per month
├── Supply: new jobs posted by employers themselves / month
│   ├── employers claiming their company page
│   └── free job → credit purchase conversion
├── Demand: Apply clicks to company sites / month
│   ├── organic sessions (Google, Google for Jobs)
│   ├── sessions from AI tools ("AI assistants" channel group)
│   └── job alert subscribers
└── Quality: % European jobs · % jobs with JobPosting · % jobs with baseSalary · % job URLs indexed
```

### 10.2 Updated KPIs (replacing table §3.2 of the 1 Dec plan, new baseline 15 Dec)

| Metric | Baseline 15 Dec 2026 | Q1 2027 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|
| Open jobs | 1,418 | 1,600 | 1,800 | 2,000 | 2,200 |
| Share of European jobs (whole inventory) | 54% | 60% | 65% | 70% | 70% |
| Dutch jobs | 357 | 450 | 600 | 750 | 900 |
| Junior, intern, stage jobs in the NL | about 27 | 40 | 60 | 70 | 80 |
| "NL AI Employers 100" coverage (companies with ≥ 1 job) | measure in Jan (Dealroom top 50: 4/50) | 40/100 | 70/100 | 75/100 | 80/100 |
| Share of direct + email traffic (GA4) | measure in Jan | baseline | +5 pp | +8 pp | +10 pp |
| % open jobs with `JobPosting` | ~84% | ≥ 99% | ≥ 99% | ≥ 99% | ≥ 99% |
| % Dutch jobs with structured salary | 25% | 35% | 50% | 60% | 65% |
| % jobs with pay carrying `baseSalary` | 0% | 100% | 100% | 100% | 100% |
| Paying employers (cumulative) | ? | 25 | 60 | 100 | 150 |
| Revenue/month (credits + add-ons) | ? | €500 | €1,400 | €2,500 | €3,800 |
| Job alert subscribers (cumulative) | ? | 400 | 1,200 | 2,000 | 3,000 |
| Backlinks from press and organisations (cumulative) | ? | 3 | 10 | 18 | 25 |
| Mentions in the 20-prompt GEO set | measure in Jan | baseline | +3 | +6 | +10 |
| Sessions from AI tools / month | measure in Jan | baseline | ×1.5 | ×2 | ×3 |

### 10.3 Budget: keep the Standard total, reallocate

The 1 Dec plan recommended the Standard level of about €2,250/month. The research shows that data, PR and partnerships deliver more per euro than job-seeker ads while the junior inventory is thin. Proposal:

| Line item / month (from Apr 2027) | Standard 1 Dec | **Proposal 15 Dec** | Change |
|---|---|---|---|
| Google Ads (employers + brand + job seekers B/F) | €600 | €550 | Less job-seeker budget |
| LinkedIn (employer ABM) | €400 | €400 | Keep |
| Meta (job seekers) | €400 | €200 | Reduce until junior and internship jobs are sufficient |
| Experiments | €100 | €100 | Keep |
| **Total ads** | **€1,500** | **€1,250** | -€250 |
| Tools | €200 | €200 | |
| Index design and distribution, PR | - | €200 | New (§7.2) |
| Partnerships, sponsorship, events | €150 | €200 | +€50 (§7.3, §8.9) |
| Content editing | €400 | €400 | |
| **Total / month** | **~€2,250** | **~€2,250** | Unchanged |

The spending schedule Dec 2026 → Mar 2027 stays as in the 1 Dec plan (no ads in December, employer ads only in January).

---

## 11. 90-day and 12-month roadmap

### 11.1 90 days (16 Dec 2026 → 15 Mar 2027)

| Week | Work | Owner |
|---|---|---|
| **16-31 Dec** | Decide on positioning (§6.1) and the 11 questions in §12.2. Build the "NL AI Employers 100" list (§4.7). Dev: T1 (remove iframe), T2, T3 (`baseSalary`), T5 (aggregator jobs), T6 (country normalisation). Capture GA4/GSC baselines. Create the LinkedIn page, add `sameAs` | Owner, dev, marketing |
| **Jan 2027, weeks 1-2** | About with legal entity; fix `llms.txt`. Set up the "AI assistants" channel group in GA4. First measurement of the 20-prompt GEO set. Personal outreach to 15 tier 1-2 accounts. Launch Google Ads and LinkedIn ABM for employers. **Weeks 2-5 of January: concentrate job alerts and job-seeker ads** (job search peak, §3.9) | Marketing, sales |
| **Jan 2027, weeks 3-4** | Publish the loontransparantie guide (NL + EN). "Salary shown" label and filter. Start publishing from the local article bank (1 post/day). Weekly LinkedIn carousel | Content, dev |
| **Feb 2027** | **AI Jobs Index NL #1** (HTML page + PR). First regional page (Noord-Brabant or a region with ≥ 15 jobs). Outreach to career services and regional organisations. Indexing API (T4) | Marketing, dev |
| **Mar 2027** | **AI Salary Index Q1** (including the share of "employer-published salaries", compared with EuroTopTech's 10%, §4.5). Pillar article "De 100 bedrijven die in Nederland AI-talent zoeken". Review cost per paying employer. A/B test of the login wall (CRO #1). Decide on Featured and the 10/25-credit packs | Whole team |

### 11.2 12 months (summary by quarter)

| Quarter | Focus | Required outcomes |
|---|---|---|
| Q1 2027 | Foundations + employers + salary transparency | SEO/GEO issues fixed; 25 paying employers; first monthly index; salary guide |
| Q2 2027 | Job seekers + data + regions | 1,200 job alert subscribers; 1 regional partner; Salary Index Q2; salary pages by role |
| Q3 2027 | Expansion + new packages | Featured jobs and branded company pages live; graduation season; pay law update once passed |
| Q4 2027 | Optimisation + annual report | 150 paying employers; AI Jobs annual report 2027; 2028 plan. Prepare AI Act content ahead of the 2 Dec 2027 deadline |

---

## 12. Risks, compliance and open questions

### 12.1 New risks (in addition to the risk table in the 1 Dec plan)

| Risk | Level | Mitigation |
|---|---|---|
| Non-European jobs keep growing, blurring the `.eu` positioning | 🔴 | §6.1; European share KPI |
| Competing aggregator jobs on the site (Jobgether, Actcareers) | 🟡 | T5; job source rules |
| The data index is misread as "the whole market" | 🟡 | State scope and methodology in every report |
| AI matching or job targeting features fall under AI Act Annex III | 🟡 | Legal analysis before building; keep job alerts based on user-selected criteria |
| Pay law content gets the date or the obligations wrong | 🟡 | Always say "expected"; never write "salary in the posting is mandatory"; update when the law passes |
| Paid featured jobs conflict with the "level playing field" promise | ⚪ | Clear labels; public rules; cap featured jobs per page |
| Brand confusion with aijobs.net, ai-jobs.net, aijobs.ai | ⚪ | Use "OnlyAIJobs.eu" consistently; About; `sameAs` |

### 12.2 Open questions (in addition to §14 of the 1 Dec plan)

| # | Question | Blocks |
|---|---|---|
| 1 | **Was the jump in US jobs from 105 to 511 in two weeks intended (crawler expansion) or an incident?** | §6.1, the whole positioning |
| 2 | Which positioning option, A, B or C (§6.1)? | Dev T10, messaging |
| 3 | Are aggregator jobs (Jobgether, Actcareers) allowed? | T5 |
| 4 | May aggregated figures from site data be published (AI Jobs Index, Salary Index)? | §7.1, §7.2 |
| 5 | Should featured jobs and the new packages (§9) be tested? | Q2-Q3 revenue |
| 6 | Who is the founder and what is the legal entity for the About page? Does the founder want to post on LinkedIn personally? | T7, §8.5 |
| 7 | Does the system store views and clicks per job? | Performance email (§7.4) |
| 8 | Is an AI matching feature planned? | AI Act analysis (§3.4) |
| 9 | Budget: keep Standard with the new allocation (§10.3)? | Ads in Jan 2027 |
| 10 | May AI jobs be collected directly from the official careers pages of companies on the "NL AI Employers 100" list? Or only contact them so they post themselves? | §4.7, coverage KPI |
| 11 | Should an "AI in business" category (non-technical AI roles) be opened? Who decides the filtering criteria? | §3.8, Dutch job supply |

---

## 13. Sources

The sources below were checked as loading (HTTP 200) on 15 Dec 2026, unless stated otherwise.

**The site's own data (checked directly on 15 Dec 2026):**
- https://onlyaijobs.eu/llms-full.txt (1,418 jobs, 444 companies)
- https://onlyaijobs.eu/llms.txt
- https://onlyaijobs.eu/en/for-employers
- https://onlyaijobs.eu/en/about-us
- https://onlyaijobs.eu/en/blog
- A sample of 45 job pages site-wide and 89 Dutch job pages

**Labour market and AI:**
- Indeed NL (10 Feb 2026), "Nederland blijft structureel achter in AI-adoptie op arbeidsmarkt": https://nl.indeed.com/inspiration/nederland-achter-in-ai-adoptie-arbeidsmarkt
- CBS, "Digitalisering en kenniseconomie 2025, 2. ICT en economie": https://www.cbs.nl/nl-nl/longread/rapportages/2026/digitalisering-en-kenniseconomie-2025/2-ict-en-economie
- UWV, "Arbeidskrapte ICT'ers neemt af, maar is nog altijd groot": https://www.uwv.nl/nl/arbeidsmarktinformatie/sector/ict/arbeidskrapte-icters-neemt-af-maar-altijd-groot
- OpenAI Global Affairs, "Finding work with AI": https://openaiglobalaffairs.substack.com/p/finding-work-with-ai
- PwC 2026 AI Jobs Barometer (Netherlands): **unverified** (the page returned 403 when checked), so its figures are not used in this document

**Salary transparency:**
- Indeed Hiring Lab (7 May 2026), "Full Salary Transparency in Europe is Still a Distant Prospect": https://www.hiringlab.org/uk/blog/2026/05/07/full-salary-transparency-in-europe-is-still-a-distant-prospect/
- Indeed NL (7 May 2026), "Nederland nog niet klaar voor Europese regels rond loontransparantie": https://nl.indeed.com/inspiration/nederland-niet-klaar-voor-europese-regels-rond-loontransparantie
- Rijksoverheid (21 May 2026), "Meer openheid over loonkloof tussen mannen en vrouwen": https://www.rijksoverheid.nl/ministeries/ministerie-van-sociale-zaken-en-werkgelegenheid/nieuws/2026/05/21/meer-openheid-over-loonkloof-tussen-mannen-en-vrouwen/
- Rendement (22 Sep 2026), "Gaat Wet loontransparantie toch niet in per 1 januari 2027?": https://www.rendement.nl/loontransparantie/nieuws/gaat-wet-loontransparantie-toch-niet-in-per-1-januari-2027.html
- Dirkzwager (17 Sep 2026), "Dreigt verder uitstel voor wet loontransparantie?": https://www.dirkzwager.nl/kennis/artikelen/dreigt-uitstel-wet-loontransparantie

**AI Act:**
- European Parliament Legislative Train, "Digital Omnibus on AI": https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai
- AI Act, Annex III (reading version on artificialintelligenceact.eu): https://artificialintelligenceact.eu/annex/3/

**Search and Google for Jobs:**
- Google Search Central, "Job posting (JobPosting) structured data": https://developers.google.com/search/docs/appearance/structured-data/job-posting
- Google Indexing API quickstart: https://developers.google.com/search/apis/indexing-api/v3/quickstart

**Competitors:**
- Indeed NL, "Prijzen voor Gesponsorde Vacatures": https://nl.indeed.com/personeel/kosten
- LinkedIn, "Hiring Pro pricing overview": https://business.linkedin.com/talent-solutions/jobs-101/pricing
- Wellfound, "Machine learning engineer jobs, Western Europe": https://wellfound.com/role/l/machine-learning-engineer/western-europe
- aijobs.net: `curl -I https://aijobs.net/` returns `301` to `https://foorilla.com/` (checked 15 Dec 2026)
- The "from US$197/job" figure for aijobs.net comes from a Betterteam comparison page: **not verified** on the original site

**Round 2 additions (checked on 15 Dec 2026):**

*Market and ecosystem:*
- Eurostat, "ICT specialists in employment" (2025 data): https://ec.europa.eu/eurostat/statistics-explained/index.php/ICT_specialists_in_employment
- CBS (30 Mar 2026), "Dutch firms in top three in EU for digitalisation, Dutch population has best digital skills in the EU": https://www.cbs.nl/en-gb/news/2026/14/dutch-firms-in-top-three-in-eu-for-digitalisation-dutch-population-has-best-digital-skills-in-the-eu
- TNO (11 Feb 2026), "State of Dutch Tech 2026": https://www.tno.nl/en/newsroom/2026/02/state-dutch-tech-2026/
- DutchNews (11 Feb 2026), "Fewer Dutch start-ups launched in 2025 but strong focus on AI": https://www.dutchnews.nl/2026/02/fewer-dutch-start-ups-launched-in-2025-but-strong-focus-on-ai/
- Dealroom, "AI startups in Netherlands" (updated 1 Nov 2026): https://dealroom.co/lists/ai-startups-netherlands/
- IO+ (6 Aug 2026), "The Netherlands benefits from a surge in European AI investment": https://ioplus.nl/en/posts/the-netherlands-benefits-from-a-surge-in-european-ai-investment
- Stanford HAI (13 Apr 2026), "Inside the AI Index: 12 Takeaways from the 2026 Report": https://hai.stanford.edu/news/inside-the-ai-index-12-takeaways-from-the-2026-report
- Lightcast (13 Apr 2026), "Four Takeaways from the 2026 Stanford AI Index": https://lightcast.io/resources/blog/stanford-ai-2026

*Hiring demand and behaviour:*
- Indeed NL (2 Jun 2026), "Arbeidsmarkt koelt verder af, maar verschillen tussen sectoren nemen sterk toe": https://nl.indeed.com/inspiration/arbeidsmarkt-koelt-af-verschillen-tussen-sectoren-nemen-toe
- Indeed NL (21 Jul 2026), "AI steeds vaker onderdeel van functietitels in meest uiteenlopende beroepen": https://nl.indeed.com/inspiration/ai-vaker-onderdeel-van-functietitels-in-meest-uiteenlopende-beroepen
- Indeed NL (23 Feb 2026), "Januari op de arbeidsmarkt: meer sollicitanten, minder vacatures": https://nl.indeed.com/inspiration/januari-arbeidsmarkt-meer-sollicitanten-minder-vacatures
- Accountant.nl (19 Dec 2025), "Kaalslag startersvacatures in Nederland door AI en economie" (citing Intelligence Group via AD): https://www.accountant.nl/nieuws/2025/12/kaalslag-startersvacatures-in-nederland-door-ai-en-economie/
- ESB (22 Jan 2026), "Dalende werkgelegenheid onder Nederlandse jongeren die concurreren met GenAI": https://esb.nu/dalende-werkgelegenheid-onder-nederlandse-jongeren-die-concurreren-met-genai/
- Robert Half NL, "IT: salary and hiring trends for 2027": https://www.roberthalf.com/nl/en/insights/research/it-trends
- HR Praktijk (13 Oct 2026), "AI-baanzoeker rukt op, vraag naar GEO-specialisten bijna verdrievoudigd" (Intelligence Group, Academie voor Arbeidsmarktcommunicatie): https://www.hrpraktijk.nl/werving-selectie/recruitment/ai-baanzoeker-rukt-op-vraag-naar-geo-specialisten-bijna-verdrievoudigd/
- HR Praktijk (16 Feb 2026), "Wet Loontransparantie komt eraan: 61% zet salaris al standaard in vacatures" (Stand van Werven): https://www.hrpraktijk.nl/juridisch/wet-en-regelgeving/wet-loontransparantie-komt-eraan-61-zet-salaris-nu-al-standaard-in-vacatures/
- Rendement (19 May 2026), "Salaris in vacaturetekst vermelden? Hoeft niet, mag wel": https://www.rendement.nl/werving-en-selectie/nieuws/salaris-in-vacaturetekst-vermelden-hoeft-niet-mag-wel.html
- Indeed NL Help Center, "Wat is Indeed Career Scout?": https://nl.indeed.com/help/job-seekers/articles/33940519874317-what-is-indeed-career-scout
- Indeed (10 Sep 2025), "Indeed Introduces New Suite of Hiring Products: Career Scout, Talent Scout...": https://www.indeed.com/news/releases/indeed-introduces-new-suite-of-hiring-products-career-scout-talent-scout-premium-sponsored-jobs-and-indeed-connect
- Social Media Today, "LinkedIn expands AI job discovery to more languages": https://www.socialmediatoday.com/news/linkedin-expands-ai-job-discovery-to-more-languages/809019
- Semrush, "Most visited recruitment & staffing websites in the Netherlands" (Nov 2026, estimates): https://www.semrush.com/trending-websites/nl/recruitment-and-staffing

*Competitors:*
- NLPPeople, homepage, posting plans, CV database, About, Dutch jobs: https://nlppeople.com/ · https://nlppeople.com/post-job · https://nlppeople.com/cv-database · https://nlppeople.com/about-us · https://nlppeople.com/jobs?geocountry=Netherlands
- EuroTopTech, "Machine Learning Engineer Jobs in Europe" and "Software Engineering Jobs in Netherlands": https://www.eurotoptech.com/jobs/role/machine-learning · https://www.eurotoptech.com/jobs/country/netherlands
- ELLIS, "Jobs in the ELLIS Network": https://ellis.eu/jobs
- AcademicTransfer: https://www.academictransfer.com/en/
- Magnet.me, company page: https://magnet.me/en/company/magnet.me
- Welcome to the Jungle, pricing page and "From Otta, to Welcome to the Jungle": https://employers.welcometothejungle.com/us/pricing · https://solutions.welcometothejungle.com/en/otta-is-now-welcome-to-the-jungle
- English Job Search NL: https://englishjobsearch.nl/in/amsterdam/engineer
- Built In Amsterdam: https://builtin.com/jobs/eu/netherlands/amsterdam
- Harnham, "Netherlands Data & AI Recruitment": https://www.harnham.com/netherlands-data-ai-recruitment-and-jobs/
- 365 Data Science (24 Apr 2026), "Top 10 Data and AI Job Boards": https://365datascience.com/career-advice/data-and-ai-job-boards/

*Not verified on the original site (not used as primary figures):*
- Jobgether pricing (about US$199-200/job) and Jooble's pay-per-click model: per Betterteam and comparison sites; the original sites blocked automated access when checked. https://betterteam.com/jobgether
- EuroTechJobs pricing (€680/€1,020): per Betterteam. https://www.betterteam.com/uk/eurotechjobs
- Intelligence Group's 2026 job board ranking (Emerce, "Indeed en LinkedIn domineren nog altijd de markt van jobboards, niche en regionale sites winnen terrein"): the page blocks automated access, so the full text could not be read. According to the search result snippet, niche and regional sites are gaining ground. https://www.emerce.nl/nieuws/indeed-linkedin-domineren-nog-altijd-markt-jobboards-overmacht-niche-regionale-sites-winnen-terrein

*The site's original data for §4.7:* `https://onlyaijobs.eu/llms-full.txt` (generated on 15 Dec 2026), compared with the Dealroom, EuroTopTech and NLPPeople lists above.

---

*OnlyAIJobs.eu · Marketing research and recommendations, 15 Dec 2026. Supplements the digital marketing plan of 1 Dec 2026. Targets, proposed prices and budgets are hypotheses, to be recalibrated once GA4, GSC and admin data are available.*
