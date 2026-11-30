---
title: "Natural Language to SQL: Building AI Reporting That Business Users Can Trust"
keywords: "natural language to sql, text to sql ai, ai business intelligence assistant, llm analytics on company data, conversational analytics development"
buyer_stage: "Consideration"
target_persona: "Head of Data / CTO"
---

# Natural Language to SQL: Building AI Reporting That Business Users Can Trust

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Natural Language to SQL: Building AI Reporting That Business Users Can Trust",
  "description": "A practical guide to building natural language to SQL (text-to-SQL) assistants on company data: why direct schema access fails, the role of a semantic layer, architecture, prompt and context design, query validation and safety, permissions and row-level security, handling ambiguity, evaluation with benchmarks and company test sets, presenting results, monitoring, governance and a rollout plan.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-21",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/natural-language-to-sql"},
  "about": [{"@type": "Thing", "name": "Text-to-SQL"}, {"@type": "Thing", "name": "Business intelligence"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Spider text-to-SQL benchmark", "url": "https://yale-lily.github.io/spider"},
    {"@type": "CreativeWork", "name": "BIRD text-to-SQL benchmark", "url": "https://bird-bench.github.io/"},
    {"@type": "CreativeWork", "name": "Zhong et al.: Seq2SQL", "url": "https://arxiv.org/abs/1709.00103"},
    {"@type": "CreativeWork", "name": "Cube semantic layer documentation", "url": "https://cube.dev/docs"},
    {"@type": "CreativeWork", "name": "dbt documentation", "url": "https://docs.getdbt.com/docs/introduction"},
    {"@type": "CreativeWork", "name": "OWASP Top 10 for LLM Applications", "url": "https://genai.owasp.org/llm-top-10/"}
  ]
}
</script>

"What was our revenue from returning customers in the Benelux last quarter, compared with the same quarter last year?" A sales director asks this question in a meeting. Getting the answer means emailing the data team, waiting for a slot in their backlog and receiving a spreadsheet three days later, by which time the meeting has long passed. Dashboards help for standard questions, but business questions are endlessly varied.

Language models promise a shortcut: type the question, get the answer. Text-to-SQL, translating natural language questions into database queries, has been a research topic for years, from early neural approaches such as Seq2SQL to modern benchmarks such as Spider and BIRD that test models on realistic, complex databases. Today's models generate SQL impressively well. But in a company setting, a fluent query that silently uses the wrong revenue definition, joins tables incorrectly or ignores returns is worse than no answer at all. This guide explains how to build natural language analytics that business users can actually trust.

## Key Takeaways

- **Generating SQL is the easy part; generating the right SQL for your business definitions is the hard part.**
- **A semantic layer** with governed metrics and dimensions dramatically improves correctness and consistency.
- **Never let the model run arbitrary SQL with broad permissions.** Validate queries, enforce read-only access and apply the user's data permissions.
- **Handle ambiguity explicitly** by asking clarifying questions or stating assumptions.
- **Evaluate on your own question set**, not only on public benchmarks.
- **Show how answers were produced**: the query, the definitions used and the data freshness.
- **Start with a well-defined domain**, such as sales or finance, and expand.

## Why Direct Schema Access Fails

Pointing a language model at a production database schema and asking it to write queries leads to predictable problems:

- **Cryptic schemas**: table names like ORD_HDR and columns like AMT_2 mean nothing without documentation.
- **Business definitions live outside the schema**: what counts as revenue, an active customer or a returning customer is defined in reports, spreadsheets and people's heads.
- **Many possible joins**, some of which double-count rows.
- **Data quality quirks**: test orders, cancelled records, currency conversions, soft deletes.
- **Performance**: an innocent-looking question can produce a query that scans billions of rows.
- **Security**: users may see data they are not authorised to see.

Public benchmarks such as BIRD were designed partly to capture these realistic challenges, including dirty data and external knowledge, and they show that even strong models make significant errors on complex databases.

## The Semantic Layer: Teaching the Model Your Business

A semantic layer defines business concepts on top of the data warehouse: metrics such as revenue, margin and order count, dimensions such as customer segment, region and product category, and the joins and filters that implement them. Tools such as Cube and the semantic layer capabilities around transformation tools such as dbt let teams define these concepts in code, version them and expose them through APIs.

With a semantic layer, the AI does not need to generate raw SQL against base tables. Instead it translates the question into a request against governed metrics and dimensions, such as revenue by region for last quarter filtered to returning customers, and the semantic layer generates correct SQL. Benefits:

- **Consistent definitions** across dashboards, reports and AI answers.
- **Fewer join errors**, because relationships are predefined.
- **Built-in filters** for test data, cancellations and currency.
- **Easier permissions**, enforced at the semantic layer.
- **Smaller, clearer context** for the model.

Where a semantic layer is not available, curated views with clear names and documentation are a pragmatic alternative.

## Architecture

A trustworthy natural language analytics system typically includes:

1. **User interface**: chat in a BI tool, a portal or a collaboration tool.
2. **Question understanding**: the model interprets the question, identifies metrics, dimensions, filters and time ranges and detects ambiguity.
3. **Context retrieval**: relevant metric definitions, dimension values, documentation and example questions are retrieved and provided to the model.
4. **Query generation**: a semantic layer request or SQL against curated views.
5. **Validation**: syntax checks, allowed objects, read-only enforcement, cost estimates and row limits.
6. **Execution** with the user's permissions, on a read replica or warehouse.
7. **Result presentation**: table, chart and a short narrative, with the query and definitions visible.
8. **Logging and feedback** for evaluation and improvement.

## Prompt and Context Design

Context makes the difference:

- **Provide metric and dimension definitions** in business language, with synonyms used by employees.
- **Include example questions with correct queries** for the domain, retrieved by similarity to the user's question.
- **Provide valid values** for important dimensions, such as region names and product categories, so filters match the data.
- **State conventions**: fiscal year, time zone, currency, how to treat returns.
- **Instruct the model to ask** when a question is ambiguous rather than guess.

Keep context focused: provide definitions relevant to the question, not the whole data catalogue.

## Query Validation and Safety

Model-generated queries must be treated as untrusted:

- **Read-only database users**, with no ability to modify data.
- **Allow-lists** of schemas, views or semantic layer objects.
- **Parsing and static checks** to reject statements other than SELECT, dangerous functions or access to system tables.
- **Cost and row limits**, with query timeouts.
- **Execution on replicas or warehouses**, not the transactional production database.
- **Prompt injection awareness**: data values and documents can contain instructions; the validation layer, not the model, enforces rules. The OWASP Top 10 for LLM Applications describes such risks.

## Permissions and Row-Level Security

Users should only see data they are entitled to see:

- **Execute queries with the user's identity**, or apply the user's permissions in the semantic layer.
- **Row-level security** for regions, customers or business units.
- **Column restrictions** for sensitive fields such as salaries or personal data.
- **Aggregation thresholds** to prevent identifying individuals through small groups where relevant.

Permissions must be enforced by the data layer, never by instructions to the model.

## Handling Ambiguity

Business questions are often ambiguous: "sales last month" may mean gross or net, ordered or invoiced, calendar or fiscal month. Strategies:

- **Clarifying questions** when multiple interpretations are plausible.
- **Explicit assumptions** in the answer: "Revenue here means net invoiced revenue excluding VAT."
- **Defaults** agreed with business owners for common terms.
- **Glossary links** so users can read definitions.

Transparent assumptions build trust even when the user wanted something slightly different.

## Evaluation

Public benchmarks such as Spider and BIRD are useful for comparing models, but company-specific evaluation is essential:

- **Build a question set** from real questions asked by business users, with correct answers validated by analysts.
- **Cover difficulty levels**: simple aggregations, comparisons over time, segmentations, ratios, multi-step questions.
- **Include ambiguous and unanswerable questions**, where the right behaviour is to ask or decline.
- **Include permission tests**, verifying that restricted users receive restricted results.
- **Measure execution accuracy**: does the result match the expected result, rather than whether the SQL text matches?
- **Track clarification quality**: are clarifying questions appropriate and not excessive?

Run the evaluation on every change to models, prompts, context or the semantic layer.

## Presenting Results

How answers are presented affects trust:

- **Show the result** as a table or chart appropriate to the question.
- **Provide a short narrative**, with numbers taken directly from the result, not generated freely.
- **Show the query or semantic request** for those who want to verify.
- **Show definitions and filters applied.**
- **Show data freshness**, such as the time of the last data load.
- **Offer follow-ups**, such as breaking down by another dimension.

Avoid letting the model invent explanations for trends. Distinguish clearly between what the data shows and possible interpretations.

## A Worked Example: The Sales Director's Question

Return to the question from the introduction: revenue from returning customers in the Benelux last quarter, compared with the same quarter last year. In a well-designed system, the assistant first maps the terms to governed concepts. "Revenue" maps to the net invoiced revenue metric in the semantic layer, which excludes VAT, cancelled invoices and internal test customers. "Returning customers" maps to a customer segment defined as customers with at least one invoiced order before the period, a definition owned by the commercial analytics team. "Benelux" maps to the region dimension with values Netherlands, Belgium and Luxembourg. "Last quarter" is resolved against the fiscal calendar, which in this company equals the calendar quarter.

The assistant generates a semantic layer request for net revenue by quarter, filtered on the returning customer segment and the Benelux region, for the two relevant quarters. The validation layer checks that only allowed metrics and dimensions are used, the request is executed with the sales director's permissions, which cover all regions, and the result comes back as a small table with both quarters and the percentage change. The answer states the definitions used, shows the data freshness and offers follow-ups by country or product category. When a regional manager with access only to Belgium asks the same question, the same request returns Belgian figures only, and the answer says so explicitly. No SQL was improvised against raw tables, and the figures match the official quarterly report exactly, because they come from the same definitions.

## Multi-Step and Analytical Questions

Some questions require more than one query: "Which product categories grew fastest among returning customers, and did their average order value change?" Agent-style approaches break such questions into steps, run several governed queries and combine the results. This works well when each step is validated and the final answer only uses numbers from the query results. Show the steps to the user, so the reasoning can be checked. For statistical claims, such as whether a change is significant or caused by a campaign, be cautious: the assistant should present data, not invent causal explanations, and complex analyses should be routed to analysts.

## Performance and Cost

Natural language interfaces invite exploratory questions, and some will be expensive. Protect the warehouse with query cost estimates, row limits, timeouts and caching of frequent results. Pre-aggregated tables for common metrics and dimensions, often managed by the semantic layer, keep answers fast. Monitor which questions drive the highest costs and consider adding dedicated aggregates for them. Users expect answers in seconds; slow responses quickly undermine adoption, however accurate the results. Stream progress messages for longer queries, so users know the system is working rather than stuck.

## Monitoring and Improvement

In production:

- **Log questions, generated queries, results metadata and feedback**, with privacy safeguards.
- **Review failed and low-rated answers** regularly.
- **Identify missing metrics or dimensions** that users ask for, and add them to the semantic layer.
- **Track latency and query costs.**
- **Expand the example library** with validated question-query pairs.

Natural language analytics also reveals what the business wants to know, which is valuable input for the data team's roadmap.

## Data Preparation: The Unglamorous Foundation

Most of the effort in reliable natural language analytics goes into data modelling, not into prompts. Before the assistant can answer sales questions, the warehouse needs clean, documented tables or views for orders, invoices, customers, products and dates, with consistent keys, deduplicated customers, clear currency handling and a calendar table that encodes fiscal periods and holidays. Transformation tools such as dbt help build and test these models, with documentation and tests for uniqueness, completeness and referential integrity. Every hour invested here improves dashboards, reports and the assistant at the same time. Teams that skip this step usually end up adding ever longer prompt instructions to compensate for messy data, which is fragile and hard to maintain.

## Multilingual and Domain Vocabulary

In European companies, users ask questions in several languages and with internal jargon: "omzet", "chiffre d'affaires" and "revenue" may all mean the same metric, while product category names differ between countries. Maintain a vocabulary of synonyms and translations for metrics, dimensions and common values, and include it in the retrieval context. Test the evaluation set in each supported language. Abbreviations and internal codes, such as customer segment codes or warehouse identifiers, deserve explicit mappings, because models will otherwise guess.

## When to Route to Analysts

Not every question should be answered automatically. Questions that require new data sources, complex statistical analysis, causal conclusions or sensitive combinations of data are better handled by analysts. Design the assistant to recognise these cases and offer to create a request for the data team, prefilled with the question and context. This keeps trust high and turns the assistant into a front door to the data team rather than a competitor. Over time, the routed questions show which new metrics and data sources would have the most value, so the data team can prioritise its roadmap based on real demand rather than guesswork.

## Training Users to Ask Good Questions

Adoption improves when users know what the assistant can do. Offer example questions per domain, show which metrics and dimensions are available, explain how to refine a question and point out the definitions panel. A short session with each department at launch, plus tips inside the interface, often doubles the share of questions that get useful answers. Encourage users to rate answers and to flag anything that looks wrong; those signals feed directly into the evaluation set and the semantic layer.

## Governance

Treat the assistant as part of your data governance:

- **Metric owners** responsible for definitions.
- **Change management** for semantic layer updates.
- **Access reviews** for data permissions.
- **Clear scope**: which domains and data sources are covered.
- **User guidance** on how to interpret answers and when to consult analysts.

## A Rollout Plan

1. **Choose a domain** with clear definitions and high demand, such as sales or order analytics.
2. **Build or curate the semantic layer** for that domain.
3. **Collect real questions** and build an evaluation set.
4. **Develop the assistant** with validation, permissions and transparent results.
5. **Pilot with analysts first**, who can judge correctness and help improve definitions.
6. **Expand to business users** in the domain.
7. **Add domains** one at a time.

## Common Mistakes

- Connecting a model directly to production schemas with broad permissions.
- No governed definitions, so answers differ from official reports.
- Trusting generated SQL without validation and cost limits.
- Enforcing permissions through prompts instead of the data layer.
- Evaluating with SQL text similarity instead of result accuracy.
- Hiding the query and assumptions from users.
- Compensating for messy data with ever longer prompts instead of fixing the data models.
- Letting the assistant generate narrative explanations that go beyond what the numbers show.
- Ignoring query costs until the warehouse bill arrives.

Natural language analytics can make data genuinely accessible to everyone who needs it. The organisations that succeed treat it as an extension of their data platform, built on governed definitions and strict controls, rather than as a chatbot bolted onto a database.

## How Manifera Builds Natural Language Analytics

Manifera builds natural language analytics assistants on top of data warehouses and semantic layers, with governed definitions, query validation, permission enforcement, transparent results and evaluation sets built from your users' real questions. We also help create or improve the semantic layer and data models that make reliable answers possible. Our data and AI engineers in Ho Chi Minh City build and operate the solutions, and our Amsterdam office at Herengracht 420 works with your data owners and business stakeholders. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Head of data evaluating feasibility) Can we connect an LLM directly to our database?

Technically yes, but answers will often be wrong or inconsistent with official definitions, and security risks are high. Use a semantic layer or curated views, validation and permission enforcement.

### (Scenario: CTO concerned about security) How do we prevent the assistant from exposing restricted data?

Execute queries with the user's permissions, apply row-level and column-level security in the data layer, use read-only access and validate every query before execution.

### (Scenario: Finance controller) Will AI answers match our official reports?

Only if they use the same governed definitions. A semantic layer shared by dashboards and the assistant ensures consistency.

### (Scenario: Analyst) How do we measure whether the assistant is correct?

Build a set of real questions with validated results and measure execution accuracy, clarification behaviour and permission compliance on every change.

### (Scenario: Marketing director wanting campaign insights) Can marketing ask questions about campaign performance?

Yes, once campaign and conversion data are modelled with clear definitions. CEO Herre Roelevink notes that well-defined marketing metrics also make it easier to publish consistent, credible figures externally, which search engines and AI assistants increasingly reward.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of data evaluating feasibility) Can we connect an LLM directly to our database?", "acceptedAnswer": {"@type": "Answer", "text": "Technically yes, but use a semantic layer, validation and permissions for reliable, safe answers."}},
    {"@type": "Question", "name": "(Scenario: CTO concerned about security) How do we prevent the assistant from exposing restricted data?", "acceptedAnswer": {"@type": "Answer", "text": "Enforce user permissions in the data layer, use read-only access and validate queries."}},
    {"@type": "Question", "name": "(Scenario: Finance controller) Will AI answers match our official reports?", "acceptedAnswer": {"@type": "Answer", "text": "Only with shared governed definitions in a semantic layer."}},
    {"@type": "Question", "name": "(Scenario: Analyst) How do we measure whether the assistant is correct?", "acceptedAnswer": {"@type": "Answer", "text": "Use a validated question set and measure execution accuracy."}},
    {"@type": "Question", "name": "(Scenario: Marketing director wanting campaign insights) Can marketing ask questions about campaign performance?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, once campaign data is modelled with clear definitions."}}
  ]
}
</script>
