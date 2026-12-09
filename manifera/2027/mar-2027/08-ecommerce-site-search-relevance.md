---
title: "E-commerce Site Search Relevance: Synonyms, Facets and Ranking That Turn Searches Into Orders"
keywords: "ecommerce site search relevance, webshop search optimization, product search engine development, faceted search ecommerce, b2b product search"
buyer_stage: "Consideration"
target_persona: "Head of E-commerce / Product Owner"
---

# E-commerce Site Search Relevance: Synonyms, Facets and Ranking That Turn Searches Into Orders

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "E-commerce Site Search Relevance: Synonyms, Facets and Ranking That Turn Searches Into Orders",
  "description": "A practical guide to improving product search in webshops and B2B portals: why search matters, measuring search quality, product data for search, text analysis and language handling, synonyms and part numbers, typo tolerance, faceted navigation, ranking with business signals, semantic and vector search, personalisation, zero-result handling, merchandising tools, search engine choices, performance, accessibility, testing, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-04",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/ecommerce-site-search-relevance"},
  "about": [{"@type": "Thing", "name": "Site search"}, {"@type": "Thing", "name": "Search relevance"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OpenSearch documentation", "url": "https://docs.opensearch.org/latest/"},
    {"@type": "CreativeWork", "name": "Elastic: Search solutions", "url": "https://www.elastic.co/docs/solutions/search"},
    {"@type": "CreativeWork", "name": "Algolia documentation", "url": "https://www.algolia.com/doc/"},
    {"@type": "CreativeWork", "name": "Typesense documentation", "url": "https://typesense.org/docs/"},
    {"@type": "CreativeWork", "name": "web.dev: Web Vitals", "url": "https://web.dev/articles/vitals"},
    {"@type": "CreativeWork", "name": "W3C: WCAG 2.2", "url": "https://www.w3.org/TR/WCAG22/"}
  ]
}
</script>

A customer types "rvs schroef 4x30" into a wholesaler's webshop. The search returns zero results, because the products are described as "stainless steel screw" with dimensions in separate attributes. Another customer searches "drill" and sees a list of drill bits, a drill bit case and finally, on page three, the actual drills. A purchasing manager pastes a manufacturer part number from an order sheet and gets nothing, because the shop stores only its own article numbers. Each of these searches was a customer ready to buy, and each ended in frustration or a phone call.

Search is often the most important navigation tool in a webshop, especially in B2B, where buyers know what they want and arrive with part numbers, specifications or industry jargon. Yet search frequently runs on default settings, with little attention to language, synonyms, data or ranking. Improving search relevance is one of the most effective ways to increase conversion and reduce support effort. This guide explains how.

## Key Takeaways

- **Measure search before tuning it**: search conversion, zero-result rate, refinements and exits.
- **Product data is the foundation**: titles, attributes, identifiers and categories must be complete and structured.
- **Handle language properly**: stemming, compound words, plurals and multiple languages.
- **Synonyms, part numbers and abbreviations** bridge the gap between how customers search and how products are described.
- **Ranking should combine textual relevance with business signals**, such as popularity, availability and margin, carefully.
- **Facets must reflect how customers filter**, with values that are clean and consistent.
- **Zero results are an opportunity**, not a dead end.
- **Test changes against real queries** before deploying them.

## Why Search Matters

- **High-intent visitors**: customers who search usually know what they want.
- **B2B precision**: buyers search for part numbers, dimensions, standards and brands.
- **Large catalogues**: navigation menus cannot expose tens of thousands of products.
- **Mobile users** rely on search more than on menus.
- **Search data** reveals demand, missing products and language customers use.

## Measuring Search Quality

Start with analytics:

| Metric | What it reveals |
| --- | --- |
| Search usage rate | Share of sessions using search |
| Search conversion rate | Orders from sessions with search |
| Zero-result rate | Queries returning nothing |
| Refinement rate | Users rephrasing or filtering after a search |
| Search exit rate | Users leaving after seeing results |
| Click position | How far down users click |
| Top queries and top failing queries | Where to focus |

Review the most frequent queries and the most frequent failing queries every week. A small number of queries usually accounts for a large share of searches, so fixing the top failures has a big effect.

## Product Data for Search

Search can only find what is in the data:

- **Descriptive titles** with product type, brand and key attributes.
- **Structured attributes**: dimensions, material, colour, standards, compatibility.
- **All identifiers**: own article numbers, manufacturer part numbers, EAN codes, supplier codes and old numbers.
- **Categories** that match customer mental models.
- **Synonyms and alternative names** stored as data where possible.
- **Consistent units and formats**, such as "4x30" and "4 x 30 mm".

A PIM, if available, is the natural place to maintain search-relevant data.

## Text Analysis and Language Handling

Search engines analyse text into tokens. Configuration matters:

- **Language-specific analysers** for stemming and stop words in Dutch, German, French and English.
- **Compound word handling**, important in Dutch and German, where "boormachine" should match "boor machine" and "accuboormachine".
- **Case and accent normalisation.**
- **Tokenisation of codes**: part numbers with hyphens, dots and slashes should match with and without separators.
- **Numeric and dimension handling**: "4x30", "4 x 30" and "M4x30" should be treated consistently.
- **Multiple languages**: separate fields or indexes per language, with the user's language prioritised.

Search engines such as OpenSearch and Elasticsearch, described in their documentation, provide configurable analysers for these tasks.

## Synonyms, Abbreviations and Jargon

Customers and catalogues often use different words:

- **True synonyms**: "rvs" and "stainless steel", "cordless" and "battery".
- **Abbreviations**: "pvc", "led", "ip65".
- **Brand and generic names**: customers searching a brand name for a generic product type.
- **Industry jargon and regional variants.**
- **Misspellings** that occur frequently.

Maintain synonyms in a managed list, review them with product experts and test their effect, because overly broad synonyms reduce precision. Distinguish two-way synonyms from one-way expansions, so a search for a general term can include specific variants without the reverse.

## Typo Tolerance and Autocomplete

- **Fuzzy matching** handles small typing mistakes, but should be limited for short terms and part numbers, where a single character changes the meaning.
- **Autocomplete** suggests queries, categories and products as users type, guiding them to well-performing searches.
- **Did-you-mean suggestions** for queries with few results, based on terms that actually exist in the catalogue.

## Faceted Navigation

Facets let users narrow results:

- **Choose facets per category**: dimensions and materials for screws, wattage and voltage for power tools.
- **Clean facet values**: consistent spelling and units, no duplicates like "Black" and "black".
- **Range facets** for numeric attributes.
- **Counts** that update as filters are applied.
- **Avoid too many facets**, showing the most relevant first.

Facet quality depends directly on attribute data quality. Analyse which facets users actually apply, per category, and promote those to the top; remove facets that are rarely used or have only one value in most result sets. For numeric attributes such as length, diameter or power, consider sliders or predefined ranges based on how customers think, rather than listing every distinct value. Show selected filters clearly with an easy way to remove them, and make sure sorting options such as price, availability and relevance work correctly in combination with facets. Facets also feed search engine optimisation decisions: frequently combined filters may deserve their own indexable landing pages.

## Ranking

Textual relevance alone is rarely enough. Common ranking signals:

- **Text relevance**: matches in title, identifiers and attributes weighted appropriately.
- **Exact identifier matches** ranked first.
- **Popularity**: sales, clicks or add-to-cart rates.
- **Availability**: in-stock products before out-of-stock ones.
- **Freshness** for new products where relevant.
- **Business rules**: promotions, preferred brands, margin, applied carefully so relevance is not sacrificed.
- **Customer context** in B2B: contract assortment, previously ordered items.

Balance signals through testing. Pushing high-margin products too hard harms conversion and trust. Be transparent where regulation or customer expectations require it: if sponsored or promoted products appear in results, label them clearly, and document the main ranking parameters so customer service and, where applicable, regulators can understand why products appear in a given order. Ranking explanations in an internal debug view, showing how each signal contributed to a result's score, make tuning far faster for developers and merchandisers alike.

## Semantic and Vector Search

Semantic search uses embeddings to match meaning rather than exact words, helping with natural language queries such as "waterproof light for garden". Hybrid search combines keyword and vector search, keeping precision for part numbers while improving recall for descriptive queries. Many search engines now support vector search alongside traditional indexes. Evaluate semantic search on your own queries; for B2B catalogues with precise identifiers, keyword search remains essential.

## Personalisation

- **B2B**: show contract assortments, customer-specific prices and frequently ordered items first.
- **B2C**: consider browsing history and preferences, within consent and privacy rules.

Personalisation should improve relevance, not hide products users are looking for.

## Zero-Result Handling

Zero results lose customers. Instead:

- **Relax the query** automatically, for example dropping less important terms.
- **Suggest alternatives**: related categories, popular products, spelling corrections.
- **Offer contact options**, especially in B2B, such as a request-for-quote form.
- **Log zero-result queries** and review them to add synonyms, products or data.

## Merchandising Tools

Business users need control:

- **Synonym management.**
- **Pinning or boosting** products for specific queries.
- **Redirects** for queries that should go to a landing page or service page.
- **Rules** for campaigns.
- **Preview** of the effect before publishing.

Hosted search services such as Algolia and open-source engines such as Typesense offer merchandising features; with OpenSearch or Elasticsearch, these tools are often built custom.

## Indexing Pipeline and Freshness

Search quality depends on how and when data reaches the index. A typical pipeline collects product data from the PIM or commerce platform, prices and stock from the ERP, popularity signals from analytics and content such as buying guides from the CMS, transforms them into search documents and indexes them. Decide freshness per data type: product descriptions can be indexed on change, stock and prices may need near-instant updates for popular items and popularity scores can be recalculated daily. Partial updates avoid reindexing complete documents for every stock change. Plan full reindexing for configuration changes such as new analysers, using an alias switch so a new index can be built and tested while the old one serves traffic. Monitor indexing lag and failures, because a stale index shows products that are out of stock or prices that are wrong, which is worse than a slow search.

## Search in B2B Portals: Assortments, Prices and Permissions

B2B search adds requirements that consumer shops rarely face. Customers may only be allowed to see their contract assortment, prices differ per customer, some products are restricted to certain customer groups and buyers expect to find products by their own internal article numbers. Implement these as filters and fields in the index rather than as post-processing after the search, so result counts, facets and pagination remain correct. For customer-specific prices, either index price lists per customer group or fetch prices for the displayed results from a pricing service, depending on volume. Customer-specific identifiers, such as the buyer's own part numbers mapped to your products, are a strong convenience feature that keeps purchasing managers loyal.

## Category Pages and Search Results Working Together

Many visitors land on category pages from external search engines, then refine with on-site search or facets. Category pages and search results should share the same facet logic, sorting options and product data, so the experience is consistent. Some high-volume queries deserve curated landing pages with editorial content, buying advice and a hand-picked product selection, with the search redirect sending users there. Search logs help decide which landing pages to create, and category structure can be refined based on how users filter and search within categories.

## Mobile Search Experience

On mobile screens, search is often the primary navigation. Make the search field prominent, show recent and popular searches when the field is focused, keep autocomplete suggestions short and tappable, present facets in a full-screen filter panel with clear apply and reset actions and use infinite scroll or clear pagination with care for performance. Barcode scanning in B2B apps lets field staff search by scanning a product, which is far faster than typing part numbers on a phone.

## A Weekly Search Review Routine

Search improvement is continuous. A practical routine: every week, a merchandiser or e-commerce specialist reviews the top queries, the top zero-result queries and queries with high exit rates, adds synonyms or redirects where appropriate, reports data problems to product data owners and flags ranking issues to the development team. Every quarter, the team reviews key metrics, analyser and ranking settings and the judgement set of important queries. This small, regular effort keeps search aligned with changing assortments, seasons and customer language.

## Choosing a Search Engine

| Option | Strengths | Considerations |
| --- | --- | --- |
| Platform built-in search | No extra system | Limited tuning |
| OpenSearch or Elasticsearch | Very flexible, self-hosted or managed | Requires expertise to tune and operate |
| Hosted search services | Fast setup, merchandising tools, analytics | Usage-based costs, data hosting location |
| Lightweight open-source engines | Simple setup, typo tolerance | Fewer advanced features |

Consider catalogue size, languages, B2B requirements, team skills, hosting location and budget.

## Performance and Accessibility

- **Fast responses**, ideally within a fraction of a second, including autocomplete.
- **Efficient frontend rendering**, keeping Core Web Vitals healthy as described on web.dev.
- **Accessible search interfaces** following WCAG 2.2: labelled inputs, keyboard navigation of autocomplete and facets, announced result counts.

## Testing Search Changes

- **Build a judgement set** of important queries with expected top results.
- **Offline evaluation** with relevance metrics before deploying changes.
- **A/B testing** of ranking changes on live traffic where volume allows.
- **Regression checks** so fixing one query does not break others.

## A Worked Example: The Fastener Wholesaler

Return to the wholesaler from the introduction. An analysis of a month of search logs shows that a large share of failing queries involve part numbers, Dutch abbreviations and dimension formats. The team adds manufacturer and supplier part numbers to the index, configures tokenisation so codes match with and without separators, normalises dimension notations and creates a synonym list with product managers covering common abbreviations such as "rvs" and "verz." Compound word handling is configured for Dutch. Ranking boosts exact part number matches and in-stock items and, for logged-in customers, products in their contract assortment. Facets per category are cleaned up, with consistent units. Zero-result queries now show suggestions and a quick quote request. Over the following weeks, the zero-result rate falls and search conversion rises, and the weekly review of failing queries becomes a routine task for the e-commerce team.

## Common Mistakes

- Running search on default settings without language configuration.
- Indexing only own article numbers, not manufacturer codes.
- Overly broad synonyms that reduce precision.
- Fuzzy matching on part numbers.
- Facets with dirty values.
- Boosting margin at the expense of relevance.
- Never reviewing zero-result queries.
- Letting the index lag behind stock and price changes.
- Filtering B2B assortments after the search instead of in the index, breaking counts and facets.
- Treating search as a one-time project instead of a weekly routine.

Good search feels effortless to customers because a lot of careful work sits behind it: clean data, language-aware analysis, thoughtful ranking and a team that listens to what customers type. Invest in that work, and search becomes one of the strongest drivers of conversion in your shop.

## Costs and Return on Investment

Search improvements are among the more measurable e-commerce investments. Costs include engineering time for configuration, data improvements and integration, licence or hosting fees for the search engine and ongoing time for merchandising and reviews. Returns show up as higher search conversion, lower zero-result rates, fewer support contacts asking where to find products and higher average order values when related products are surfaced well. Measure a baseline before changes and track the same metrics afterwards, separating the effect of search changes from seasonal patterns. Hosted search services charge by usage, so model costs at expected query volumes, including autocomplete requests, which can multiply the number of queries per visitor considerably.

## Visual and Voice Search

Some catalogues benefit from searching by image, such as identifying a spare part from a photo, or by voice for hands-free use in workshops and warehouses. These capabilities are increasingly accessible through AI services and vector search, but they should complement, not replace, strong text search. Start with a narrow use case, measure accuracy on real images or recordings and offer a fallback to text search when confidence is low.

## How Manifera Improves Search

Manifera improves product search for webshops and B2B portals: search analytics, data improvements, language and code analysis, synonym management, ranking with business signals, hybrid semantic search, merchandising tools and performance tuning on OpenSearch, Elasticsearch and hosted search services. Our engineers in Ho Chi Minh City implement and tune search, while our Amsterdam office at Herengracht 420 works with your e-commerce and product teams. Since 2014 we have delivered more than 160 projects for over 120 clients. See our [webshop development services](https://www.manifera.com/services/webshop-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Head of e-commerce) Where should we start improving search?

With analytics: top queries, zero-result queries and search conversion. Fix the most frequent failures first through data, synonyms and language settings.

### (Scenario: B2B product manager) How do we make part number search work?

Index all relevant identifiers, configure tokenisation so separators do not matter, boost exact matches and avoid fuzzy matching on codes.

### (Scenario: CTO) Should we add semantic or vector search?

Consider hybrid search to improve descriptive queries, but keep strong keyword matching for identifiers. Evaluate on your own queries.

### (Scenario: Merchandiser) How can we influence search results without developers?

With merchandising tools for synonyms, boosts, pinned products and redirects, with previews before publishing.

### (Scenario: SEO manager) Does site search affect our SEO?

Indirectly: search logs reveal language customers use, which should inform category pages and product content. CEO Herre Roelevink notes that the same structured product data that improves site search also helps external search engines and AI shopping assistants understand your catalogue.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of e-commerce) Where should we start improving search?", "acceptedAnswer": {"@type": "Answer", "text": "With analytics on top and failing queries, then fix data, synonyms and language settings."}},
    {"@type": "Question", "name": "(Scenario: B2B product manager) How do we make part number search work?", "acceptedAnswer": {"@type": "Answer", "text": "Index all identifiers, normalise separators, boost exact matches, avoid fuzzy matching on codes."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we add semantic or vector search?", "acceptedAnswer": {"@type": "Answer", "text": "Consider hybrid search while keeping keyword matching for identifiers."}},
    {"@type": "Question", "name": "(Scenario: Merchandiser) How can we influence search results without developers?", "acceptedAnswer": {"@type": "Answer", "text": "Use merchandising tools for synonyms, boosts, pins and redirects."}},
    {"@type": "Question", "name": "(Scenario: SEO manager) Does site search affect our SEO?", "acceptedAnswer": {"@type": "Answer", "text": "Indirectly, by revealing customer language for category and product content."}}
  ]
}
</script>
