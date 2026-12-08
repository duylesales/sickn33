---
title: "Recommendation Engine Development: Personalised Product and Content Suggestions That Respect Privacy"
keywords: "recommendation engine development, product recommendation system, personalised recommendations ecommerce, collaborative filtering development, recommender system b2b"
buyer_stage: "Consideration"
target_persona: "Head of E-commerce / Head of Data"
---

# Recommendation Engine Development: Personalised Product and Content Suggestions That Respect Privacy

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Recommendation Engine Development: Personalised Product and Content Suggestions That Respect Privacy",
  "description": "A practical guide to building recommendation engines for webshops, B2B portals, media and SaaS: use cases and placements, data requirements, approaches from rules and popularity to collaborative filtering, content-based and hybrid models, embeddings, the cold start problem, B2B specifics, business rules and diversity, evaluation offline and online, real-time serving architecture, privacy, consent and transparency obligations, build versus buy, a worked example, rollout and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-07",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/recommendation-engine-development"},
  "about": [{"@type": "Thing", "name": "Recommender system"}, {"@type": "Thing", "name": "Personalisation"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Google for Developers: Recommendation systems course", "url": "https://developers.google.com/machine-learning/recommendation"},
    {"@type": "CreativeWork", "name": "Microsoft Recommenders", "url": "https://github.com/recommenders-team/recommenders"},
    {"@type": "CreativeWork", "name": "scikit-learn", "url": "https://scikit-learn.org/stable/"},
    {"@type": "CreativeWork", "name": "pgvector", "url": "https://github.com/pgvector/pgvector"},
    {"@type": "CreativeWork", "name": "European Commission: Digital Services Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/digital-services-act"},
    {"@type": "CreativeWork", "name": "EDPB: Guidelines on consent", "url": "https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en"}
  ]
}
</script>

"Customers who bought this also bought" is one of the oldest ideas in e-commerce, and still one of the most effective. A well-placed recommendation helps a customer find the matching accessory, the spare part that fits, the article they did not know they needed or the next lesson in a training programme. A poorly built one shows the same bestsellers to everyone, recommends the product the customer just bought or suggests items that are out of stock, and quickly becomes noise that users learn to ignore.

Recommendation engines range from simple rules to sophisticated machine learning models. For many mid-sized webshops, B2B portals, content platforms and SaaS products, the biggest gains come not from the most advanced algorithm but from good data, sensible placements, business rules and honest evaluation. This guide explains how to design and build recommendations that improve conversion and engagement, and how to do so within European privacy and transparency rules.

## Key Takeaways

- **Start from placements and goals**: where recommendations appear and what they should achieve.
- **Data quality matters more than algorithm sophistication**: interactions, product attributes and context.
- **Begin simple**: popularity, co-purchase and rules often deliver most of the value.
- **Hybrid models** combine behaviour and content to handle new products and sparse data.
- **Business rules** for availability, margins, compatibility and diversity are essential.
- **Evaluate offline and online**, with A/B tests measuring real business outcomes.
- **Respect privacy and transparency**: consent, data minimisation and explanations where required.

## Use Cases and Placements

| Placement | Purpose | Typical approach |
| --- | --- | --- |
| Product page "related" | Alternatives and comparison | Similar items by attributes and behaviour |
| Product page "accessories" | Cross-sell compatible items | Compatibility rules plus co-purchase |
| Cart | Add-ons and completion | Frequently bought together, consumables |
| Homepage | Personalised discovery | User history, popular in segment |
| Search results | Re-ranking for relevance | Personal and contextual signals |
| Email | Re-engagement | Personal recommendations, replenishment |
| B2B reorder | Recurring needs | Purchase history and cycles |
| Content and training | Next item to read or learn | Sequence models, topic similarity |
| SaaS features | Feature discovery, templates | Usage patterns |

Each placement has different goals and needs different logic. A single generic recommendation widget everywhere rarely works well.

## Data Requirements

- **Interactions**: views, clicks, add-to-cart, purchases, ratings, searches, with timestamps.
- **Product or content attributes**: categories, brands, specifications, prices, compatibility, descriptions.
- **Context**: device, channel, time, location, current session.
- **Customer attributes**: segment, industry, company size in B2B, where permitted.
- **Business data**: stock, margin, promotions, lifecycle status.

Interaction data must be collected consistently and linked to stable product identifiers. Data from tracking scripts depends on consent; server-side events such as orders are often more reliable.

## Approaches

### Rules and Popularity

- **Bestsellers per category or segment.**
- **Trending items** based on recent activity.
- **Manual curation** for key products.
- **Compatibility rules**: accessories that fit a specific model.

Simple, transparent and a strong baseline.

### Co-Occurrence and Association

"Frequently bought together" based on items appearing in the same orders or sessions. Easy to compute, effective for cross-selling, but limited for long-tail items.

### Collaborative Filtering

Learns from patterns across users: customers with similar behaviour like similar items. Techniques range from neighbourhood methods to matrix factorisation and neural approaches. Google's recommendation systems course explains the core ideas, including candidate generation, scoring and re-ranking.

### Content-Based Filtering

Recommends items similar to those a user liked, based on attributes or text. Works for new items without interaction history.

### Hybrid and Embedding-Based Models

Combine behaviour and content. Embeddings represent items and users as vectors, so similarity can be computed efficiently; vector search in databases or search engines, for example with pgvector in PostgreSQL, makes retrieval of similar items fast. Open-source libraries such as Microsoft Recommenders provide implementations and evaluation tools for many algorithms.

## The Cold Start Problem

- **New products** have no interactions: use content-based similarity, category popularity and manual boosts.
- **New users** have no history: use context, popular items, onboarding questions or segment-level preferences.
- **New platforms** have little data overall: start with rules and popularity, collect data and introduce models as data grows.

## B2B Specifics

B2B recommendations differ from consumer ones:

- **Repeat purchasing**: replenishment of consumables based on purchase cycles.
- **Compatibility**: parts that fit installed equipment or previous purchases.
- **Contract assortments and prices**: recommend only what the customer may buy, at their price.
- **Account-level behaviour**: several buyers in one company share patterns.
- **Project-based buying**: complete sets for a type of job.

Often the most valuable B2B recommendation is "you usually order this around now" or "this part fits the machine you bought". Installed base data, meaning which machines or systems a customer owns, is therefore one of the most valuable inputs for B2B recommendations. Sources include previous equipment purchases, service records, warranty registrations and data provided by customers in their portal profile. Linking this installed base to spare parts and consumables through compatibility tables turns recommendations into a genuine service: customers see exactly what fits their equipment, and the supplier captures aftermarket revenue that would otherwise go to competitors or generic alternatives.

## Business Rules, Diversity and Quality

Raw model output needs post-processing:

- **Filter** out-of-stock, discontinued or restricted items.
- **Exclude** items the user just bought, unless consumables.
- **Respect compatibility** constraints.
- **Ensure diversity**, avoiding ten nearly identical items in one block.
- **Balance** relevance with business goals such as margin or clearance, carefully.
- **Avoid sensitive inferences**, for example recommendations that reveal health-related purchases on shared screens or in emails.

## Evaluation

Offline metrics estimate quality before deployment:

- **Precision and recall at k**, hit rate, ranking metrics.
- **Coverage**: share of catalogue recommended.
- **Diversity and novelty.**

Online evaluation measures real impact:

- **A/B tests** comparing recommendation strategies.
- **Click-through, add-to-cart, conversion and revenue per session.**
- **Long-term effects**, such as repeat purchases and returns.

Offline improvements do not always translate into business gains, so A/B tests are essential.

## Architecture for Serving

A typical setup:

- **Event collection** from web, app and backend.
- **Batch pipeline** to train models and compute candidate lists, for example nightly.
- **Real-time layer** for session-based signals and filtering by stock and permissions.
- **Serving API** returning recommendations per placement within tight latency limits.
- **Caching** of popular results.
- **Monitoring** of latency, errors and recommendation quality.

Start with batch-computed recommendations refreshed daily, adding real-time elements where they add measurable value.

Latency budgets matter: recommendations on product and cart pages must not slow them down, so the serving API should respond within tens of milliseconds, with timeouts and fallbacks to cached or popularity-based lists if it does not. Render recommendation blocks asynchronously where possible, so the main content loads first, and reserve space in the layout to avoid shifts when they appear. In headless architectures, the backend-for-frontend can fetch recommendations in parallel with other data. Treat the recommendation service as a production dependency with the same monitoring, on-call and capacity planning as other customer-facing services, because a slow or failing recommendation API can degrade the entire shopping experience.

## Privacy, Consent and Transparency

Personalised recommendations process personal data, so European rules apply:

- **Lawful basis and consent**: tracking-based personalisation often relies on consent, which must meet the conditions described in the EDPB's guidelines on consent.
- **Data minimisation**: use only data needed for recommendations, with retention limits.
- **Transparency**: explain that recommendations are personalised; the Digital Services Act requires online platforms to set out the main parameters of their recommender systems in their terms and, in certain cases, to offer options to modify them.
- **Avoid sensitive categories** unless there is a clear legal basis and user benefit.
- **User control**: allow users to opt out of personalisation.

Non-personalised recommendations, such as "frequently bought together" for a product, can deliver much value without profiling individuals. Where personalisation is used, document it in the records of processing and assess whether a data protection impact assessment is needed, particularly for large-scale profiling.

## Feature Engineering and Signals That Matter

Behind every recommendation model are signals, and choosing them well matters more than choosing the algorithm. Purchases are strong signals of intent but sparse; views and clicks are plentiful but noisy; add-to-cart and wishlist events sit in between. Weight signals by strength and recency, so last week's purchases count more than a view two years ago. Normalise for popularity, otherwise bestsellers dominate every list. In B2B, account-level aggregation helps, because several buyers in one company share needs, while role matters too: a maintenance technician and a purchasing manager in the same company look for different things. Product signals such as price band, brand, category depth and technical attributes support content-based similarity. Contextual signals, such as the current session's category or the page being viewed, often outperform long-term history for in-the-moment recommendations. Document each signal, its source and its freshness, so models remain understandable as they evolve.

## Explainability and Trust

Users trust recommendations more when they understand them. Simple explanations such as "frequently bought with this item", "fits your machine model X" or "because you ordered Y last month" increase click-through and reduce the feeling of being watched. For B2B buyers, explanations also speed decisions, because compatibility and purchase history are exactly what they need to verify. Internally, explainability helps merchandisers and product managers trust and tune the system: a debug view showing why a product was recommended and which rules filtered others is invaluable when a stakeholder asks why a strange item appeared.

## Merchandising Control

Commercial teams need some control without breaking the algorithm. Typical controls include pinning specific products to placements during campaigns, excluding categories or brands from certain placements, boosting new or strategic products within limits, setting minimum stock levels for recommended items and defining seasonal rules. Provide these through an admin interface with previews and expiry dates, so manual interventions do not accumulate indefinitely. Track the effect of manual rules in A/B tests too, because well-intended boosts sometimes reduce overall conversion.

## Monitoring Recommendation Quality in Production

After launch, quality can drift silently. Monitor click-through and conversion per placement, the share of recommendations filtered out by stock or rules, catalogue coverage, latency and error rates of the serving API and freshness of the models. Alert when a placement suddenly shows the same items to everyone, which often indicates a failed pipeline falling back to defaults. Review samples of recommendations for important products regularly with product experts, who quickly spot nonsensical combinations that metrics miss.

## Costs and Team

A first recommendation project with rules, co-purchase data and A/B testing is a modest investment, typically within reach of a small team combining a data engineer, a developer and a product owner. Machine learning models add data science effort, model training infrastructure and monitoring. Ongoing costs include compute for training and serving, maintenance of pipelines and models and the time of merchandisers who manage rules. Calculate the business case from realistic uplift estimates validated in tests, not from vendor promises, and grow the investment as results justify it.

## Recommendations Beyond Products

The same techniques power other experiences: suggesting knowledge base articles to support agents, proposing templates or features in SaaS products, recommending training modules to employees, matching job seekers to vacancies or suggesting next best actions to sales teams in CRM. Each has its own data, goals and ethical considerations, particularly when recommendations affect people's opportunities, as in recruitment, where fairness and transparency requirements are stricter.

## Build or Buy?

| Option | Fits when |
| --- | --- |
| Platform built-in recommendations | Standard webshop, limited data |
| Recommendation SaaS | Fast results, standard e-commerce use cases |
| Custom recommendation engine | B2B logic, compatibility rules, integration with own data, data ownership |
| Hybrid | SaaS or library for models, custom rules and serving |

Custom development is particularly worthwhile in B2B, where compatibility, contract assortments and repeat purchasing are hard to express in generic tools.

## A Worked Example: Spare Parts and Consumables

A distributor of cleaning machines and consumables sells to facility companies through a B2B portal. The recommendation project focuses on three placements. On machine product pages, compatible accessories and consumables are recommended based on a compatibility table maintained by product management, ranked by co-purchase data. In the cart, frequently bought together items are added from order history, filtered by the customer's contract assortment and stock. On the portal homepage, a "time to reorder" block predicts consumables based on each customer's purchase intervals. The models run nightly, while stock and assortment filters apply in real time. An A/B test over two months compares the new recommendations with the previous static "related products" block; the recommendations increase add-to-cart rates for accessories and reorder frequency for consumables. Because the recommendations rely on order data and compatibility rather than browsing tracking, they work for all logged-in customers without additional consent.

## Rollout

1. **Define placements and goals.**
2. **Audit and prepare data.**
3. **Implement baselines** with rules and popularity.
4. **A/B test** against current experience.
5. **Introduce models** where data supports them.
6. **Monitor and iterate.**

## Common Mistakes

- One generic widget for all placements.
- Recommending out-of-stock or incompatible items.
- Optimising offline metrics without A/B tests.
- Ignoring cold start for new products.
- Personalising without consent or transparency.
- Recommending what the customer just bought.
- No monitoring of recommendation quality after launch.
- Letting manual boosts and pins accumulate without expiry or measurement.
- Treating all interaction signals as equally strong.
- Never reviewing which recommendations customers actually click and buy.
- Hiding why items are recommended, which reduces trust and makes tuning harder.

Recommendations work when they feel like helpful advice from someone who knows the catalogue and the customer. That comes from good data, sensible rules, honest testing and respect for the customer's privacy, far more than from the latest algorithm.

## Testing Recommendations Responsibly

A/B tests for recommendations need care. Run tests long enough to capture weekly patterns and, in B2B, purchasing cycles, which can be monthly. Measure primary metrics such as conversion or revenue per session and guardrail metrics such as return rates, page speed and customer complaints. Watch for novelty effects, where any change attracts clicks at first. Segment results, because a model that helps new visitors may annoy loyal customers or the other way around. Keep a control group that sees non-personalised recommendations for a while after launch, so the long-term value of personalisation remains visible. Document each test with its hypothesis, setup and outcome, building institutional knowledge about what works for your customers.

## Data Pipelines and Feedback Loops

Recommendation systems influence the data they learn from: items that are recommended get more clicks, which makes them more likely to be recommended again. Without countermeasures, this feedback loop narrows the catalogue and buries good long-tail products. Mitigate it with exploration, showing a small share of less-exposed items, with diversity constraints and by measuring catalogue coverage over time. Build data pipelines that record which items were shown, not only which were clicked, so models can learn from impressions and avoid confusing lack of exposure with lack of interest. Version datasets and models, and keep training reproducible, so changes in behaviour can be traced to their cause.

## How Manifera Builds Recommendation Engines

Manifera develops recommendation systems for webshops, B2B portals, content platforms and SaaS products: data pipelines, rule-based and machine learning models, compatibility logic, serving APIs with real-time filtering, A/B testing and privacy-aware design. Our data engineers and scientists in Ho Chi Minh City build and operate the systems, while our Amsterdam office at Herengracht 420 works with your e-commerce and data teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [webshop development services](https://www.manifera.com/services/webshop-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Head of e-commerce) Do we need machine learning for good recommendations?

Not necessarily at first. Popularity, co-purchase data and compatibility rules often deliver much of the value. Introduce machine learning when data volume and A/B tests show it adds more.

### (Scenario: Head of data) How do we handle new products without data?

Use content-based similarity from attributes and descriptions, category popularity and manual boosts until interaction data accumulates.

### (Scenario: Data protection officer) Do personalised recommendations need consent?

Tracking-based personalisation often relies on consent, and transparency obligations may apply. Recommendations based on product context or order data for logged-in customers may have other legal bases; assess with your DPO.

### (Scenario: B2B sales manager) What recommendations work best in B2B?

Compatible parts and accessories, frequently bought together items within contract assortments and reorder reminders based on purchase cycles.

### (Scenario: Marketing manager) Can recommendations improve email campaigns?

Yes, personalised product blocks in emails often perform better than generic ones. CEO Herre Roelevink advises using the same product data and rules across site and email, so customers, and the AI assistants that increasingly summarise offers, see consistent, relevant suggestions.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of e-commerce) Do we need machine learning for good recommendations?", "acceptedAnswer": {"@type": "Answer", "text": "Not at first; rules, popularity and co-purchase data deliver much value."}},
    {"@type": "Question", "name": "(Scenario: Head of data) How do we handle new products without data?", "acceptedAnswer": {"@type": "Answer", "text": "Use content-based similarity, category popularity and manual boosts."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) Do personalised recommendations need consent?", "acceptedAnswer": {"@type": "Answer", "text": "Tracking-based personalisation often does; assess other bases with your DPO."}},
    {"@type": "Question", "name": "(Scenario: B2B sales manager) What recommendations work best in B2B?", "acceptedAnswer": {"@type": "Answer", "text": "Compatible parts, frequently bought together within assortments and reorder reminders."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Can recommendations improve email campaigns?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, personalised product blocks often outperform generic ones."}}
  ]
}
</script>
