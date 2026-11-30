---
title: "Data Quality Before AI Projects: Profiling, Cleaning and Ownership"
keywords: "data quality before ai, data quality for machine learning, data profiling, data cleaning for ai, data ownership"
buyer_stage: "Awareness"
target_persona: "CIO / Head of Data"
---

# Data Quality Before AI Projects: Profiling, Cleaning and Ownership

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Data Quality Before AI Projects: Profiling, Cleaning and Ownership",
  "description": "Why data quality determines the success of AI projects and how to address it: the dimensions of data quality, profiling existing data, common problems in ERP, CRM and operational data, fixing issues at the source, automated data tests, ownership and stewardship, master data, documentation, data quality for language model knowledge bases, the AI Act's data governance requirements and a practical roadmap.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-16",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/data-quality-before-ai"},
  "citation": [
    {"@type": "CreativeWork", "name": "DAMA International: Data Management Body of Knowledge", "url": "https://www.dama.org/cpages/body-of-knowledge"},
    {"@type": "CreativeWork", "name": "Great Expectations", "url": "https://greatexpectations.io/"},
    {"@type": "CreativeWork", "name": "dbt Docs: Data tests", "url": "https://docs.getdbt.com/docs/build/data-tests"},
    {"@type": "CreativeWork", "name": "European Commission: AI Act regulatory framework", "url": "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"}
  ]
}
</script>

Every AI project eventually meets the same obstacle: the data is not what everyone thought it was. Customer records exist three times with different spellings. Product categories were redefined two years ago, and historical data still uses the old ones. A field that should contain the reason for a return is empty in most rows, or filled with "other". Sensor readings have gaps whenever a connection dropped. Models trained on such data learn the noise as faithfully as the signal.

Data quality before AI is not a preliminary chore to rush through. It is often the largest part of the work and the main determinant of results. This guide explains how to assess and improve data quality in a structured way, and how to organise ownership so improvements last.

## Key Takeaways

- **Data quality determines AI results** more than algorithm choice.
- **Profile data systematically** before committing to AI outcomes.
- **Measure quality on defined dimensions**: completeness, validity, accuracy, consistency, timeliness and uniqueness.
- **Fix problems at the source** where possible, rather than only cleaning copies.
- **Automate data tests** in pipelines, so quality issues are caught continuously.
- **Assign data owners and stewards**, because quality is an organisational responsibility.
- **Document definitions and lineage**, which also supports AI Act and GDPR obligations.

## Why Data Quality Matters More for AI

Traditional reports often tolerate imperfect data: a human reading a dashboard notices that a value looks odd. Machine learning models do not. They learn patterns from whatever they are given, including errors, gaps and biases, and apply those patterns at scale. Problems compound:

- **Wrong labels** teach the model wrong answers.
- **Missing values** that are not random, for example fields left empty mostly for one customer type, introduce bias.
- **Inconsistent definitions** across systems or periods make patterns appear or disappear artificially.
- **Data that exists in training but not at prediction time** creates models that cannot work in production.

For language model applications, the same applies to knowledge bases: outdated, duplicated or contradictory documents lead to wrong or inconsistent answers.

## The Dimensions of Data Quality

The data management community, including DAMA International's Data Management Body of Knowledge, describes data quality through dimensions. A practical set:

| Dimension | Question | Example problem |
| --- | --- | --- |
| Completeness | Are required values present? | Missing return reasons, empty industry codes |
| Validity | Do values match allowed formats and ranges? | Negative quantities, invalid postcodes |
| Accuracy | Do values reflect reality? | Wrong delivery addresses, outdated contact persons |
| Consistency | Do values agree across systems and time? | Different customer names in ERP and CRM |
| Timeliness | Is data available and current when needed? | Stock levels updated once per day |
| Uniqueness | Are entities recorded once? | Duplicate customers and products |

Defining which dimensions matter for a specific AI use case keeps the effort focused. A churn model needs complete and consistent activity history; a demand forecast needs timely and accurate sales and stock data.

## Profiling Existing Data

Data profiling is the systematic analysis of datasets to understand their structure and quality. For each relevant table or source, examine:

- **Row counts and growth** over time, revealing gaps or migrations.
- **Null and empty rates** per column.
- **Distinct values and frequencies**, showing free-text chaos in fields that should be categories.
- **Value ranges and outliers** for numeric and date fields.
- **Pattern analysis** for codes, emails, phone numbers and identifiers.
- **Relationships**: foreign keys without matches, orphan records.
- **Changes over time**: when definitions, categories or behaviour changed.

Profiling tools and simple SQL or Python scripts can produce these statistics quickly. The real value comes from reviewing results with people who know the business: an unusual pattern may be an error, a migration artefact or a genuine business event.

## Common Problems in Business Data

Certain issues appear in almost every organisation:

- **Duplicate customers and suppliers** created by different departments or channels.
- **Free text in category fields**, such as "Other", "misc" or creative spellings.
- **Default values** used as placeholders, such as 1 January 1900 as a date or 0 as a quantity.
- **Overloaded fields** used for purposes other than intended, such as notes containing order codes.
- **Historical changes** in product hierarchies, cost centres or sales regions without mapping tables.
- **Manual overrides** in ERP that bypass validation.
- **Time zone and date format inconsistencies** across systems.
- **Unlinked data**: web analytics, support tickets and orders without shared identifiers.

Recognising these patterns speeds up profiling and planning.

## Labels: The Special Case for Supervised Learning

Supervised learning needs labelled outcomes: whether a customer churned, whether a transaction was fraudulent, which category a document belongs to. Labels are often the weakest part of business data. Outcomes may be recorded inconsistently, delayed or not at all. Before modelling:

- **Define the label precisely**, for example "no order in 180 days after contract end" rather than "churned".
- **Check how reliably the outcome is recorded** and whether definitions changed.
- **Consider manual labelling** of a sample by domain experts to measure label quality.
- **Watch for leakage**: fields that are filled in only after the outcome is known.

Investing in label quality often improves models more than any modelling technique.

## Cleaning Versus Fixing at the Source

There are two ways to improve data:

- **Cleaning copies**: correcting data in the analytics or AI pipeline, such as deduplicating or standardising values. This is fast but must be repeated and can diverge from operational systems.
- **Fixing at the source**: changing validation rules, forms, integrations and processes so data is entered correctly. This takes longer but improves all downstream uses.

A balanced approach does both: clean historical data in pipelines to enable the AI project, and in parallel fix sources so future data is better. Track which issues are fixed where.

## Automated Data Tests

Quality must be monitored continuously, because new data keeps arriving and source systems change. Add automated tests to data pipelines:

- **Schema tests**: expected columns and types.
- **Not-null and uniqueness tests** for key fields.
- **Accepted values** for categories.
- **Range and freshness tests**: values within limits and data updated on time.
- **Referential tests**: relationships between tables are valid.
- **Distribution tests**: alerts when value distributions shift suddenly.

Tools such as dbt data tests and Great Expectations make these checks part of the pipeline, failing builds or raising alerts when quality drops. For AI systems in production, these tests also detect input drift before it degrades model performance.

## Ownership and Stewardship

Data quality problems persist when nobody is responsible. Define roles:

- **Data owner**: a business leader accountable for a data domain, such as customer, product or finance data, who decides on definitions and quality targets.
- **Data steward**: a person who maintains definitions, monitors quality and coordinates fixes.
- **Technical owner**: the team responsible for systems and pipelines.

Owners should see quality metrics for their domain regularly. When the sales director sees that a significant share of opportunities lack a loss reason, and understands that this blocks a forecasting model, the field tends to get filled.

## Master Data and Shared Identifiers

Many AI use cases combine data from several systems. Without shared identifiers, combining them requires fuzzy matching, which introduces errors. Master data management, whether through a dedicated platform or disciplined processes, ensures that customers, products, suppliers and locations have consistent identifiers and attributes across systems. Even a lightweight approach helps: a designated system of record per entity, synchronisation through integrations and periodic deduplication.

## Documentation and Lineage

Document what data means and where it comes from:

- **A data dictionary** with definitions, allowed values and owners per field.
- **Lineage** showing how data flows from source systems through transformations to models and reports.
- **Known issues** and their status.
- **Change history** for definitions and categories.

This documentation speeds up AI projects, supports audits and helps new team members, including external partners, become productive quickly.

## Data Quality for Language Model Knowledge Bases

Retrieval-augmented generation systems answer questions from document collections. Quality issues here include outdated policies, duplicate versions with different content, documents without owners or dates and access rights that do not reflect sensitivity. Before building, inventory the documents, remove or archive outdated versions, assign owners, add metadata such as validity dates and departments and map access rights. Without this, an assistant may confidently quote a policy that was replaced years ago.

## GDPR and the AI Act

Data quality is also a legal topic. GDPR's principles include accuracy and data minimisation: personal data must be accurate and kept up to date, and limited to what is necessary. For high-risk AI systems, the AI Act requires data governance practices, including examination of training, validation and testing data for relevance, representativeness, errors and possible biases; these obligations now generally apply from December 2027 after the Digital Omnibus. The profiling, documentation and ownership practices described here provide much of the evidence these rules expect.

## A Practical Roadmap

1. **Select the AI use case** and identify the data it needs.
2. **Profile the relevant sources** and review results with domain experts.
3. **Assess feasibility**: can the use case work with current data, or what must improve first?
4. **Clean historical data** in pipelines for the first model.
5. **Fix critical issues at the source**, with owners and deadlines.
6. **Add automated data tests** to pipelines.
7. **Document definitions and lineage** for the data used.
8. **Monitor quality metrics** and report them to data owners.

This roadmap can run in parallel with the first model development, so data work and AI work reinforce each other.

## Quality Metrics and Scorecards

What gets measured gets attention. Translate the quality dimensions into a small set of metrics per data domain, for example the share of customer records with a valid industry code, the number of duplicate supplier records, the share of orders with a delivery date in the past but no delivery confirmation or the delay between a sales event and its arrival in the data warehouse. Present them in a scorecard that data owners review monthly, with targets and trends rather than single snapshots. Link each metric to the AI or reporting use cases that depend on it, so the business impact of poor quality is visible. A metric that moves from 60 to 90 percent completeness and enables a forecasting model is a tangible result that justifies continued investment.

Avoid creating dozens of metrics nobody looks at. Five to ten metrics per domain, chosen for their impact on decisions and models, are usually enough to start. Add more when a new use case requires them.

## Preventing Problems in New Systems

When building or replacing software, data quality can be designed in from the start. Use structured fields instead of free text where categories are known, validate inputs at entry with helpful error messages, provide search before create to prevent duplicates, record timestamps and sources for important changes and expose clean APIs so integrations do not need to copy data manually. Involve future data consumers, such as analysts and AI teams, in the design of data models. These measures cost little during development and save much effort later, because preventing an error is far cheaper than finding and correcting it in millions of records.

## When to Stop Cleaning

Perfect data does not exist, and chasing it can delay value indefinitely. Define "good enough" per use case: the quality level at which the model meets its success criteria and further improvement has diminishing returns. Use model experiments to test this, for example by comparing performance on cleaned versus raw subsets. If cleaning a field barely changes results, move on to issues that matter more.

## Common Mistakes

- Promising AI results before profiling the data.
- Treating data cleaning as a one-off task.
- Assigning data quality to IT alone, without business owners.
- Ignoring label quality in supervised learning.
- Building knowledge base assistants on unmanaged document collections.

## How Manifera Helps Improve Data Quality Before AI

Manifera has worked with business data in custom software, integrations and analytics since 2014, across more than 160 projects for over 120 clients. Before AI work, we profile your data, review findings with your domain experts, build cleaning pipelines and automated data tests and help fix issues at the source in your applications and integrations. Our teams work from Herengracht 420 in Amsterdam and our development centre in Ho Chi Minh City. Learn more about our [technologies](https://www.manifera.com/about-us/manifera-technologies/).

## Frequently Asked Questions (FAQ)

### (Scenario: CIO planning an AI roadmap) How long does data preparation take?

It varies by use case and data state, but data preparation is often a large share of the total effort. A profiling phase of a few weeks gives a realistic estimate.

### (Scenario: Head of data with limited resources) Should we fix all data before starting AI?

No. Focus on the data that the first use case needs, clean historical data for it and fix the most important sources in parallel.

### (Scenario: Sales director asked to own data) What does a data owner actually do?

Agrees on definitions and quality targets for a domain, reviews quality metrics and ensures processes and teams record data correctly.

### (Scenario: Compliance officer reviewing AI) How does data quality relate to the AI Act?

For high-risk systems, the AI Act requires data governance, including examination of data for errors and biases. Profiling and documentation provide evidence.

### (Scenario: Marketing manager thinking about AI visibility) Does data quality affect how AI search engines see us?

Yes. Consistent product and company data across your website and listings helps AI answer engines describe you correctly. CEO Herre Roelevink considers accurate public data as important as internal data quality.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CIO planning an AI roadmap) How long does data preparation take?", "acceptedAnswer": {"@type": "Answer", "text": "Often a large share of the effort; profiling gives a realistic estimate."}},
    {"@type": "Question", "name": "(Scenario: Head of data with limited resources) Should we fix all data before starting AI?", "acceptedAnswer": {"@type": "Answer", "text": "No; focus on the data the first use case needs."}},
    {"@type": "Question", "name": "(Scenario: Sales director asked to own data) What does a data owner actually do?", "acceptedAnswer": {"@type": "Answer", "text": "Sets definitions and targets, reviews metrics and ensures correct recording."}},
    {"@type": "Question", "name": "(Scenario: Compliance officer reviewing AI) How does data quality relate to the AI Act?", "acceptedAnswer": {"@type": "Answer", "text": "High-risk systems require data governance; profiling and documentation provide evidence."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager thinking about AI visibility) Does data quality affect how AI search engines see us?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, consistent public data helps AI answer engines describe you correctly."}}
  ]
}
</script>
