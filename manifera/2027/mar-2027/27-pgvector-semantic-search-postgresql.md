---
title: "Semantic Search with pgvector: Adding Vector Search to PostgreSQL Without a Separate Database"
keywords: "pgvector semantic search, postgresql vector search, pgvector hnsw index, hybrid search postgresql, vector database vs pgvector"
buyer_stage: "Consideration"
target_persona: "Software Architect / Lead Developer"
---

# Semantic Search with pgvector: Adding Vector Search to PostgreSQL Without a Separate Database

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Semantic Search with pgvector: Adding Vector Search to PostgreSQL Without a Separate Database",
  "description": "A practical guide to semantic search in PostgreSQL with pgvector: what embeddings and vector search are, when pgvector is a good fit versus a dedicated vector database, choosing embedding models, schema design, distance metrics, HNSW and IVFFlat indexes and their tuning, filtering and multi-tenancy, hybrid search with PostgreSQL full-text search, chunking documents, keeping embeddings up to date, evaluation of relevance, performance and scaling, security, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-21",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/pgvector-semantic-search-postgresql"},
  "about": [{"@type": "SoftwareApplication", "name": "pgvector"}, {"@type": "SoftwareApplication", "name": "PostgreSQL"}],
  "citation": [
    {"@type": "CreativeWork", "name": "pgvector on GitHub", "url": "https://github.com/pgvector/pgvector"},
    {"@type": "CreativeWork", "name": "Malkov and Yashunin: Efficient and robust approximate nearest neighbor search using HNSW graphs", "url": "https://arxiv.org/abs/1603.09320"},
    {"@type": "CreativeWork", "name": "PostgreSQL documentation: Full Text Search", "url": "https://www.postgresql.org/docs/current/textsearch.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL documentation: Indexes", "url": "https://www.postgresql.org/docs/current/indexes.html"},
    {"@type": "CreativeWork", "name": "PostgreSQL documentation: Using EXPLAIN", "url": "https://www.postgresql.org/docs/current/using-explain.html"},
    {"@type": "CreativeWork", "name": "pgvectorscale on GitHub", "url": "https://github.com/timescale/pgvectorscale"},
    {"@type": "CreativeWork", "name": "Sentence Transformers documentation", "url": "https://www.sbert.net/"}
  ]
}
</script>

A software company's support portal has a search box that matches keywords. A customer types "invoice shows wrong VAT" and gets nothing, because the relevant help article is titled "Correcting tax rates on billing documents". Another customer searches for "can't log in after changing phone" and the article about two-factor authentication recovery does not appear. The content exists; the search simply does not understand meaning.

Semantic search addresses this by comparing meaning rather than exact words. Text is converted into numerical vectors, called embeddings, and search finds items whose vectors are close to the query's vector. Many teams assume they need a dedicated vector database for this. For a large share of business applications, the database they already run is enough: pgvector is an open source extension that adds vector types, distance operators and approximate nearest neighbour indexes to PostgreSQL. This guide explains how to build semantic and hybrid search with pgvector, when it is the right choice and how to make it perform well.

## Key Takeaways

- **pgvector adds vector storage and similarity search to PostgreSQL**, keeping vectors next to your relational data, transactions and access control.
- **It fits most business applications** with up to many millions of vectors; dedicated vector databases make sense at very large scale or with specialised needs.
- **Choose embedding models deliberately**, considering language support (including Dutch), dimensions, cost and hosting.
- **Use HNSW indexes** for most workloads and tune them for your recall and latency targets.
- **Combine vector search with full-text search** in hybrid search for the best relevance.
- **Evaluate relevance** with real queries and judgements, not intuition.

## Embeddings and Vector Search in Brief

An embedding model turns a piece of content, such as a sentence, paragraph, product description or image, into a vector of numbers. Models are trained so that content with similar meaning produces vectors that are close together. A search query is embedded with the same model, and the database finds the nearest vectors using a distance measure such as cosine distance.

Exact nearest neighbour search compares the query with every vector, which is accurate but becomes slow as data grows. Approximate nearest neighbour indexes trade a small amount of recall for large speed gains. HNSW, short for Hierarchical Navigable Small World graphs, described by Malkov and Yashunin, is one of the most widely used approaches and is supported by pgvector.

Semantic search powers more than search boxes: it is the retrieval step in retrieval-augmented generation for AI assistants, and it enables recommendations of similar items, duplicate detection and clustering.

## When pgvector Is a Good Fit

| Situation | pgvector | Dedicated vector database |
| --- | --- | --- |
| Already running PostgreSQL | Strong fit, no new infrastructure | Extra system to operate and synchronise |
| Need joins with relational data and filters | Native SQL joins and WHERE clauses | Metadata filtering, but data duplication |
| Transactions and consistency | Vectors updated in the same transaction as data | Eventual consistency between systems |
| Access control and multi-tenancy | Reuse row-level security and existing patterns | Separate access model |
| Up to many millions of vectors | Performs well with proper indexing and resources | Also fine |
| Billions of vectors, extreme query rates | Possible with effort, but stretched | Designed for this |
| Specialised features such as advanced quantisation or distributed indexing | Limited, extensions help | Often richer |

The main advantage of pgvector is simplicity: one database, one backup strategy, one security model and SQL for everything. Extensions such as pgvectorscale add further index types and performance features for larger workloads.

## Choosing an Embedding Model

Considerations when selecting an embedding model:

- **Language support.** For Dutch and mixed Dutch-English content, choose multilingual models and test them on your own data.
- **Domain fit.** General models work well for common language; specialised domains may benefit from domain-adapted models.
- **Dimensions.** More dimensions can capture more nuance but cost more storage and memory and slow down searches.
- **Hosting.** API-based embedding services are easy to use; self-hosted open source models, many of which are available through the Sentence Transformers library, keep data in your environment.
- **Cost and throughput** for embedding all existing content and new content over time.
- **Stability.** Changing the model means re-embedding all content, because vectors from different models are not comparable.

Store the model name and version with each embedding so that migrations are manageable.

## Schema Design

A typical schema keeps embeddings close to the content they represent:

- **A content table** with the source data, such as articles, products or tickets.
- **A chunks table** for long documents, with chunk text, position, a reference to the parent document and the embedding column.
- **Metadata columns** used for filtering, such as tenant, language, category, status and publication date.
- **A full-text search column** using PostgreSQL's text search types for hybrid search.
- **Model and version columns** for the embedding.

pgvector provides a vector column type with a fixed number of dimensions, plus types for half-precision vectors, binary vectors and sparse vectors, which can reduce storage or support different retrieval approaches. Its documentation describes the supported types and operators.

## Distance Metrics

pgvector supports several distance operators, including Euclidean distance, negative inner product and cosine distance. Use the metric the embedding model was designed for, usually cosine similarity for text embeddings. If vectors are normalised to unit length, inner product and cosine produce the same ranking, and inner product can be slightly faster. Make sure the index is built with the operator class that matches the distance operator used in queries; otherwise the index will not be used.

## Indexes: HNSW and IVFFlat

Without an index, pgvector performs exact search, scanning all rows. This is fine for small tables and gives perfect recall. For larger tables, pgvector offers two approximate index types:

| Index | How it works | Strengths | Considerations |
| --- | --- | --- | --- |
| HNSW | Multi-layer graph of vectors | Strong speed and recall trade-off, no training step, handles inserts well | Slower to build, more memory |
| IVFFlat | Vectors grouped into lists around centroids | Faster to build, less memory | Needs data present before building, recall depends on lists and probes |

For most applications, HNSW is the default choice. Its build parameters control graph connectivity and construction quality, and a query-time parameter controls how many candidates are examined, trading latency for recall. IVFFlat has a parameter for the number of lists at build time and a parameter for the number of lists probed at query time. Tune these against a test set: measure recall compared with exact search and latency at realistic load.

Index builds can be memory intensive; give the build enough maintenance memory, and consider building indexes concurrently on production systems. Check query plans with EXPLAIN, as described in the PostgreSQL documentation, to confirm that the index is used.

## Filtering and Multi-Tenancy

Real queries almost always include filters: only this tenant's documents, only published articles, only products in stock, only Dutch content. Filtering interacts with approximate indexes. If the index returns the nearest candidates first and filters are applied afterwards, a selective filter can leave few or no results. Approaches:

- **Partial indexes** per frequent filter value, such as language, when the number of values is small.
- **Partitioning** by tenant or category, so each partition has its own index.
- **Iterative index scans**, supported in recent pgvector versions, which continue scanning the index until enough rows pass the filter.
- **Exact search on filtered subsets** when the filter is highly selective and the remaining set is small, using a regular B-tree index on the filter column.
- **Row-level security** to enforce tenant isolation, which also applies to vector queries.

Test filtered queries explicitly; they behave differently from unfiltered benchmarks.

## Hybrid Search

Semantic search is excellent at meaning but can miss exact matches, such as product codes, error numbers, names and rare terms. Keyword search handles those well. Hybrid search combines both:

1. Run a full-text search query using PostgreSQL's text search, with language-specific configuration such as Dutch stemming.
2. Run a vector similarity query.
3. Merge the results, for example with reciprocal rank fusion, which combines rankings without needing comparable scores.
4. Optionally re-rank the top results with a more precise model.

Hybrid search can be expressed in a single SQL query with common table expressions, keeping everything inside PostgreSQL.

## Chunking Documents

Long documents should be split into chunks before embedding, because a single vector for a long document blurs its meaning. Good chunking follows the structure of the content: sections, paragraphs or question and answer pairs, with modest overlap and the document title or section heading included as context. Store the chunk's position and parent so that results can link back to the right place in the document and be grouped by document in the results.

## Keeping Embeddings Up to Date

Embeddings must follow content changes:

- **On insert or update**, enqueue an embedding job rather than calling the embedding model inside the transaction, then update the vector when the job completes.
- **Track content hashes** to avoid re-embedding unchanged text.
- **Delete vectors** when content is deleted, including chunks.
- **Plan model migrations** by adding a new embedding column or table, backfilling in batches, switching queries and dropping the old embeddings.

## Evaluating Relevance

Search quality must be measured. Build a test set of real queries from search logs or support tickets, with judgements of which results are relevant. Measure metrics such as recall at k, mean reciprocal rank or normalised discounted cumulative gain for keyword, vector and hybrid variants, and for different chunking strategies and models. Monitor production signals such as click-through, zero-result queries and reformulations. Small changes in chunking or hybrid weighting often matter more than the choice of index parameters.

## Performance and Scaling

- **Memory** is the main resource: HNSW indexes perform best when they fit in memory.
- **Dimensions and types**: fewer dimensions or half-precision vectors reduce memory and speed up queries, with some loss in accuracy; binary quantisation with re-ranking is another option for large datasets.
- **Read replicas** can serve search queries separately from transactional load.
- **Connection pooling** keeps many concurrent search requests efficient.
- **Batch inserts** and index builds outside peak hours for large loads.
- **Monitor** query latency percentiles, index size and cache hit rates.

## Security

Vectors are derived from content and can leak information about it, so protect embedding columns like the source data. Apply tenant isolation consistently, ideally with row-level security. If you use an external embedding API, review what data is sent, where it is processed and under which agreement, and consider self-hosted models for sensitive content.

## A Worked Example: Semantic Search for a Support Portal

Return to the support portal. The team installs pgvector in the existing PostgreSQL database. Help articles are split into chunks by section, each chunk embedded with a multilingual model hosted in their own environment, because articles exist in Dutch and English. Chunks are stored with language, product and publication status. A hybrid query combines Dutch or English full-text search with HNSW vector search, merged with reciprocal rank fusion and grouped by article. A test set of several hundred real queries from search logs and tickets is used to compare keyword, vector and hybrid search; hybrid wins clearly, especially for questions phrased in customers' own words. "Invoice shows wrong VAT" now returns the article on correcting tax rates, and error codes still find exact matches. The same retrieval layer later serves as the foundation for an AI assistant that answers questions with links to the source articles.

## Beyond Text: Other Uses of Vectors in PostgreSQL

Once vector search is available in the database, other features become easy to add.

**Similar items.** Product detail pages can show similar products by finding the nearest vectors to the current product's embedding, filtered by availability and category. Because the query runs in the same database as stock and pricing, results never show items that cannot be sold.

**Duplicate detection.** Support tickets, leads or supplier records that are semantically close can be flagged as possible duplicates during entry, helping agents merge them before they multiply.

**Classification and routing.** New tickets or emails can be compared with labelled examples, and the labels of the nearest neighbours suggest a category or team. This simple approach works surprisingly well before investing in dedicated classifiers.

**Clustering and insight.** Grouping feedback, reviews or search queries by similarity reveals themes that keyword reports miss, such as a cluster of complaints about a confusing checkout step expressed in many different ways.

**Images and multimodal content.** Models that embed images and text into the same space enable searching product photos with text queries or finding visually similar items. The storage and indexing approach in pgvector is the same.

## Operating pgvector in Production

pgvector behaves like any other PostgreSQL feature, which is part of its appeal, but a few operational aspects deserve attention:

- **Extension availability.** Managed PostgreSQL services from major cloud providers generally support pgvector, but versions vary. Check which version your provider offers, because newer versions add features such as iterative index scans and additional vector types.
- **Upgrades.** Plan extension upgrades like any database change, test them in staging and rebuild indexes if release notes recommend it.
- **Vacuum and bloat.** Frequent updates to embedding columns create dead tuples, like any update in PostgreSQL. Make sure autovacuum keeps up on large chunk tables.
- **Backups and restores.** Vectors are part of normal backups. Test restore times, because large indexes take time to rebuild if they are not included.
- **Resource isolation.** Heavy embedding backfills and index builds compete with production traffic. Schedule them carefully or run them on a replica that is promoted afterwards.

## A Step-by-Step Implementation Plan

1. **Collect real queries** from search logs, tickets or interviews and create a first relevance test set.
2. **Pick two or three candidate embedding models** and compare them on that set with exact search, before worrying about indexes.
3. **Design chunking** based on your content structure and test variations.
4. **Add hybrid search** with PostgreSQL full-text search and measure the improvement.
5. **Add an HNSW index** and tune it until recall stays close to exact search at acceptable latency.
6. **Build the embedding pipeline** with queues, content hashes and deletion handling.
7. **Launch, monitor and iterate** on relevance using production signals.

## Common Mistakes

- Introducing a separate vector database when PostgreSQL would suffice.
- Mixing embeddings from different models in the same column.
- Index operator class that does not match the query's distance operator.
- Ignoring filters in benchmarks, then getting empty results in production.
- Embedding whole documents instead of meaningful chunks.
- No relevance evaluation, so changes are judged by impressions.
- Calling the embedding API inside database transactions, slowing writes and failing on timeouts.
- Running large backfills and index builds during peak hours on the primary database.
- Forgetting to delete chunk embeddings when the source content is removed.

Semantic search with pgvector is one of the rare cases where a powerful new capability can be added with less infrastructure, not more. Start with real queries, measure relevance and let the results guide model, chunking and index choices.

## How Manifera Builds Semantic Search

Manifera builds semantic and hybrid search into business applications: embedding model selection, pgvector schema and index design, hybrid search with PostgreSQL full-text search, chunking pipelines, relevance evaluation and retrieval for AI assistants. Our engineers in Ho Chi Minh City design and operate these systems, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Software architect) Do we need a dedicated vector database?

Often not. If you run PostgreSQL and have up to many millions of vectors, pgvector usually suffices and keeps your architecture simpler.

### (Scenario: Lead developer) Should we use HNSW or IVFFlat?

HNSW for most workloads because of its strong speed and recall trade-off; IVFFlat when build time and memory are tight.

### (Scenario: Product manager) Will semantic search replace keyword search?

Not entirely. Hybrid search, combining both, usually gives the best results, especially for codes and names.

### (Scenario: CTO) Does semantic search work for Dutch content?

Yes, with multilingual embedding models and Dutch full-text configuration for the keyword part. Test on your own content.

### (Scenario: Marketing manager) Can semantic search help our website visitors?

Yes, by matching questions to content even when wording differs. CEO Herre Roelevink notes that clearly structured content, which semantic search rewards, also helps search engines and AI assistants find and cite your expertise.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Software architect) Do we need a dedicated vector database?", "acceptedAnswer": {"@type": "Answer", "text": "Often not; pgvector suffices for most applications on PostgreSQL."}},
    {"@type": "Question", "name": "(Scenario: Lead developer) Should we use HNSW or IVFFlat?", "acceptedAnswer": {"@type": "Answer", "text": "HNSW for most workloads, IVFFlat when build time and memory are tight."}},
    {"@type": "Question", "name": "(Scenario: Product manager) Will semantic search replace keyword search?", "acceptedAnswer": {"@type": "Answer", "text": "Not entirely; hybrid search usually works best."}},
    {"@type": "Question", "name": "(Scenario: CTO) Does semantic search work for Dutch content?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with multilingual models and Dutch full-text configuration."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Can semantic search help our website visitors?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, by matching questions to content despite different wording."}}
  ]
}
</script>
