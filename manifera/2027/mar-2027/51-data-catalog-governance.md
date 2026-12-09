---
title: "Data Catalog and Data Governance: Helping People Find, Trust and Use Company Data"
keywords: "data catalog, data governance program, metadata management, data lineage tool, data ownership"
buyer_stage: "Awareness"
target_persona: "Chief Data Officer / Head of Data / IT Director"
---

# Data Catalog and Data Governance: Helping People Find, Trust and Use Company Data

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Data Catalog and Data Governance: Helping People Find, Trust and Use Company Data",
  "description": "A practical guide to data catalogs and data governance for mid-sized organisations: why people cannot find or trust data, what a data catalog does, metadata types, lineage, business glossaries, ownership and stewardship, data quality, access and privacy, catalog tools including open-source and cloud options, integrating catalogs with dbt, warehouses and BI, supporting GDPR records and AI initiatives, rollout and adoption, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-26",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/data-catalog-governance"},
  "about": [{"@type": "Thing", "name": "Data catalog"}, {"@type": "Thing", "name": "Data governance"}, {"@type": "Thing", "name": "Metadata management"}],
  "citation": [
    {"@type": "CreativeWork", "name": "DAMA Data Management Body of Knowledge", "url": "https://dama.org/learning-resources/dama-data-management-body-of-knowledge-dmbok/"},
    {"@type": "CreativeWork", "name": "DataHub", "url": "https://datahubproject.io/"},
    {"@type": "CreativeWork", "name": "OpenLineage", "url": "https://openlineage.io/"},
    {"@type": "CreativeWork", "name": "Apache Atlas", "url": "https://atlas.apache.org/"},
    {"@type": "CreativeWork", "name": "Microsoft Purview", "url": "https://learn.microsoft.com/en-us/purview/purview"},
    {"@type": "CreativeWork", "name": "dbt documentation: Documentation", "url": "https://docs.getdbt.com/docs/build/documentation"},
    {"@type": "CreativeWork", "name": "Apache Airflow: Lineage", "url": "https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/lineage.html"},
    {"@type": "CreativeWork", "name": "GDPR Article 5: Principles relating to processing of personal data", "url": "https://gdpr-info.eu/art-5-gdpr/"},
    {"@type": "CreativeWork", "name": "GDPR Article 30: Records of processing activities", "url": "https://gdpr-info.eu/art-30-gdpr/"},
    {"@type": "CreativeWork", "name": "GDPR Article 15: Right of access by the data subject", "url": "https://gdpr-info.eu/art-15-gdpr/"}
  ]
}
</script>

A Dutch housing corporation with fifteen hundred employees has invested in a modern data platform: a cloud warehouse, automated pipelines from its property management, finance and customer systems, and dozens of Power BI reports. Yet analysts still spend much of their time asking colleagues where data lives, what a column means and whether a dataset can be trusted. Two departments report different numbers of vacant homes, because one counts units under renovation and the other does not. When the data protection officer asks which datasets contain tenants' income information, nobody can answer without a week of investigation. The new head of data realises that the platform has solved storage and processing, but not understanding.

A data catalog, combined with lightweight data governance, addresses exactly this problem. This guide explains what a catalog does, which governance practices make it useful, how to choose tools and how to introduce both in a mid-sized organisation without creating bureaucracy.

## Key Takeaways

- **A data catalog is an inventory of data assets with their meaning, ownership, quality and lineage**, searchable by everyone who works with data.
- **Data governance defines who decides about data**, with owners and stewards responsible for definitions, quality and access.
- **A business glossary** aligns definitions such as "vacant home" or "active customer" across departments.
- **Lineage shows where data comes from and where it goes**, supporting impact analysis, trust and compliance.
- **Catalogs support GDPR compliance** by showing where personal data lives and who uses it.
- **Automated metadata collection** keeps catalogs current; manual documentation alone quickly goes stale.
- **Start with high-value domains and real questions**, not with cataloguing everything.

## Why People Cannot Find or Trust Data

In most organisations, data knowledge is tribal. A few experienced analysts know which tables to use, which columns are unreliable and which reports are official. Everyone else asks them, guesses or builds their own version. The consequences are familiar: duplicated work, conflicting numbers, slow onboarding of new analysts, decisions based on the wrong dataset and compliance questions that take weeks to answer.

The DAMA Data Management Body of Knowledge, a widely used reference framework, treats metadata management and data governance as core disciplines of data management, alongside data quality, security and architecture. A catalog is the practical tool that makes metadata visible; governance is the organisational agreement that keeps it meaningful.

## What a Data Catalog Does

A data catalog collects metadata about data assets, such as databases, tables, files, dashboards, pipelines and machine learning models, and makes it searchable. Typical capabilities include:

- **Search and discovery**: find datasets by name, description, tags, owner or column.
- **Descriptions and documentation**: what each dataset and field means, how it is calculated and how it should be used.
- **Ownership**: who is responsible for a dataset and whom to ask.
- **Lineage**: which sources and transformations feed a dataset and which reports depend on it.
- **Quality indicators**: test results, freshness and known issues.
- **Classification**: sensitivity labels such as personal data, confidential or public.
- **Usage**: how often datasets are queried and by whom, highlighting trusted, popular assets.
- **Business glossary**: definitions of business terms linked to the datasets that implement them.

## Types of Metadata

| Metadata type | Examples | Typical source |
| --- | --- | --- |
| Technical | Tables, columns, data types, schemas, file locations | Databases, warehouses, data lakes |
| Operational | Pipeline runs, freshness, row counts, test results | Orchestrators, dbt, data quality tools |
| Lineage | Source-to-target flows across pipelines and reports | dbt, orchestrators, BI tools, lineage standards |
| Business | Definitions, glossary terms, owners, usage guidance | Data owners and stewards |
| Governance | Sensitivity, retention, legal basis, access policies | Privacy, security and compliance teams |
| Usage | Query frequency, popular dashboards, active users | Warehouse logs, BI platforms |

Technical, operational and lineage metadata should be collected automatically. Business and governance metadata require people, but tools can make their work easier by suggesting descriptions, detecting personal data and prompting owners when something changes.

## Lineage

Lineage traces how data flows from sources through transformations to reports and applications. It answers questions such as: if this column in the finance system changes, which dashboards break? Where does the number in this board report come from? Which downstream datasets contain personal data copied from the CRM?

Lineage can be collected from several places. dbt generates lineage between models as part of its documentation. Orchestrators such as Airflow can emit lineage information, and OpenLineage provides an open standard for lineage events that many tools support. BI tools expose which datasets their reports use. Combining these gives end-to-end lineage from source to dashboard. Column-level lineage, showing how individual fields are derived, is more detailed and particularly useful for sensitive data and complex metrics.

## The Business Glossary

Many data problems are not technical but semantic. The housing corporation's two vacancy numbers both came from correct data; they used different definitions. A business glossary records agreed definitions of key terms, with an owner for each term, examples and links to the datasets and metrics that implement them.

Building a glossary is a conversation, not a documentation exercise. Bringing together people from different departments to agree on definitions often surfaces long-standing misunderstandings. Where departments legitimately need different definitions, the glossary records both with distinct names, such as "vacant, available for letting" and "vacant, including renovation".

## Ownership and Stewardship

Governance assigns responsibility. Common roles include:

- **Data owner**: a business leader accountable for a data domain, deciding on definitions, quality requirements and access. For example, the head of letting owns rental and vacancy data.
- **Data steward**: a subject matter expert who maintains documentation, resolves questions and monitors quality day to day.
- **Data custodian or platform team**: the technical team that operates the systems where data is stored and processed.
- **Data governance council or forum**: a small group that resolves cross-domain issues and sets standards.

In mid-sized organisations, these roles are usually part-time responsibilities of existing staff. What matters is that every important dataset has a named owner and steward, visible in the catalog.

## Data Quality

Trust depends on quality. A catalog should show quality information alongside datasets: results of automated tests, freshness, completeness and known issues. When analysts see that a dataset passed its tests this morning and is maintained by a named steward, they are far more likely to use it than a similar table of unknown origin.

Quality rules belong close to the data: tests in dbt models, checks in pipelines and monitoring on key metrics. The catalog aggregates and presents the results. Defining quality requirements is a governance task: the data owner decides what level of completeness and accuracy is needed for which use.

## Access and Privacy

A catalog should make data discoverable without making it accessible to everyone. Showing that a dataset exists, what it contains and whom to ask for access is useful even when access itself is restricted. Integrating the catalog with access request workflows lets users request access with a justification, approved by the data owner.

For privacy, catalogs offer substantial value. Classifying datasets and columns that contain personal data, and recording purpose, legal basis and retention, supports the records of processing activities required by Article 30 of the GDPR. When a data subject exercises the right of access under Article 15, or when the data protection officer needs to know where tenants' income data is stored, the catalog and its lineage provide the answer. Automated scanning can detect likely personal data, such as email addresses or national identification numbers, and suggest classifications for stewards to confirm.

## Catalog Tools

| Option | Characteristics | Consider when |
| --- | --- | --- |
| Open-source catalogs such as DataHub | Rich metadata model, many connectors, lineage, self-hosted or managed offerings | Teams with engineering capacity wanting flexibility |
| Apache Atlas | Metadata and governance framework from the Hadoop ecosystem | Existing Hadoop-based platforms |
| Cloud provider governance services such as Microsoft Purview | Integrated with the provider's data and security services, scanning and classification | Organisations standardised on that cloud |
| Commercial catalog platforms | Polished user experience, collaboration features, support | Larger programmes with budget for licences |
| dbt documentation and BI tool features | Lightweight documentation and lineage within those tools | Small teams with a simple stack |

The best tool is the one people actually use. Evaluate tools with real users and real questions, check connectors for your sources, warehouse and BI tools, and consider how metadata will stay current.

## Change Management and Data Contracts

Data breaks most often when something upstream changes without warning: a column is renamed in the source system, a status code gets a new value, a pipeline is rewritten or a report starts using a different table. Governance and catalogs help prevent these surprises. Lineage shows who depends on a dataset before it changes. Owners can be notified automatically when schemas change. For important datasets, some organisations introduce data contracts: explicit agreements between producers and consumers about structure, meaning, quality and freshness, often enforced with automated checks in pipelines.

Data contracts need not be heavy legal documents. A short specification of fields, types, allowed values, freshness expectations and the owner, stored alongside the code and checked in continuous integration, already prevents many incidents. The catalog makes these contracts visible to everyone who uses the data.

## Retention and Lifecycle

Data also has a lifecycle. Datasets are created for a project, copied for an analysis or kept as historical snapshots, and many of them are never deleted. Over time, warehouses fill with tables nobody uses, some containing personal data far beyond its retention period. The GDPR principle of storage limitation requires that personal data is kept no longer than necessary for its purpose.

Catalogs help by recording retention requirements for each dataset and showing usage. Datasets that have not been queried for months, have no owner and contain personal data are candidates for review and deletion. A periodic clean-up, led by stewards and supported by usage statistics, reduces storage costs, privacy risk and confusion at the same time. Archiving rather than deleting may be appropriate for data with legal retention obligations, provided access is restricted.

## Self-Service Analytics and Governance

Many organisations want business users to explore data themselves in BI tools, without waiting for the data team. Self-service works only when people can find trusted datasets and understand them. Certified datasets, marked in both the catalog and the BI tool as officially maintained and tested, give users a safe starting point. Personal exploration on top of certified data is encouraged, while new reports intended for wider use go through a light review. This balance gives business users freedom without letting dozens of conflicting versions of the truth emerge again.

## Integrating the Catalog into Daily Work

A catalog that lives in a separate portal nobody visits fails. Integration into existing workflows increases adoption:

- **Documentation in code**: descriptions written in dbt models flow into the catalog automatically.
- **Links from BI tools**: each dashboard links to its definitions and owner in the catalog.
- **Search from collaboration tools**: quick lookups from chat.
- **Change notifications**: owners are notified when upstream changes affect their datasets.
- **Onboarding**: new analysts start with the catalog to learn the data landscape.

## Supporting AI Initiatives

Organisations exploring AI assistants that answer questions about company data, or machine learning models trained on internal data, quickly discover that metadata quality determines AI quality. A language model querying a warehouse needs clear table and column descriptions and agreed metric definitions to generate correct queries. Governance metadata determines which data may be used for which AI purposes, and lineage helps explain where an AI answer's data came from. A catalog is therefore a foundation for responsible, useful AI on company data.

## Rollout and Adoption

Successful catalog programmes start small and practical:

1. **Choose one or two high-value domains**, such as finance and letting, where confusion causes real problems.
2. **Connect automated metadata sources** for those domains: warehouse, dbt, orchestrator and BI tool.
3. **Appoint owners and stewards** and agree definitions of the most important terms.
4. **Document the most used datasets** first, guided by usage statistics.
5. **Classify sensitive data** in those domains with the privacy team.
6. **Measure adoption**: searches, active users, questions resolved without asking colleagues.
7. **Expand domain by domain**, using lessons from the first.

Avoid the trap of cataloguing every table before anyone can use the catalog. A small, accurate catalog of important data is more valuable than a large, stale one. Communicate early successes widely, such as a question answered in minutes that used to take days, because stories like these persuade other departments to join more effectively than any policy document. Provide short training sessions and a named contact for questions, and include catalog use in the onboarding of every new analyst and data engineer.

## Measuring Value

Governance programmes are often questioned because their benefits are indirect. Making value visible helps sustain them. Useful measures include the time analysts need to find and understand a dataset, the number of repeated questions to the data team, the number of conflicting definitions resolved, the share of important datasets with owners, descriptions and quality tests, and the time needed to answer privacy questions such as access requests or impact assessments. Anecdotes matter too: a report that was corrected because lineage revealed a broken source, or a new analyst who became productive in days rather than weeks. Sharing such stories with management keeps support for the programme strong.

## A Worked Example: One Definition of Vacancy

Return to the housing corporation. The head of data selects DataHub, deployed in the organisation's cloud environment, and connects the warehouse, dbt project, orchestrator and Power BI. Lineage from source systems to dashboards appears automatically. The letting and finance directors are appointed owners of their domains, each with two stewards. A workshop produces agreed definitions of vacancy, rental income and arrears, recorded in the glossary and linked to dbt metrics. The privacy team classifies tenant income and health-related fields, and the catalog becomes the basis for the processing register. Usage statistics show which fifty datasets matter most; stewards document those first. Within six months, analysts find data themselves, the vacancy figures in all reports match and the data protection officer answers questions about income data in minutes rather than a week.

## Common Mistakes

- Buying a catalog tool before defining ownership and governance responsibilities.
- Trying to document every dataset before launching.
- Relying on manual documentation without automated metadata collection.
- No business glossary, so technical descriptions do not resolve semantic conflicts.
- Owners named only on paper, without time or mandate.
- Measuring success by the number of catalogued tables instead of questions answered.
- Treating governance as a control function that slows people down instead of helping them.
- Ignoring personal data classification and lineage.
- A catalog disconnected from the tools people use daily.
- Upstream schema changes without notifying the owners of dependent datasets.
- Keeping unused datasets with personal data indefinitely.

## How Manifera Builds Data Foundations

Manifera helps organisations make their data findable and trustworthy: implementing data catalogs and lineage, integrating them with warehouses, dbt, orchestrators and BI tools, building business glossaries with your domain experts and supporting privacy classification and governance processes. We focus on practical adoption rather than paperwork. Our engineers in Ho Chi Minh City build and maintain these platforms, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Head of data) Do we need a data catalog if we already use dbt documentation?

For a small team with a simple stack, dbt documentation may suffice. As sources, tools and users grow, a catalog adds cross-tool search, lineage to dashboards, glossary, ownership and governance metadata.

### (Scenario: IT director) Is data governance just more bureaucracy?

It should not be. Lightweight governance with clear owners and agreed definitions saves time by reducing confusion and rework.

### (Scenario: Data protection officer) Can a catalog help with GDPR compliance?

Yes. Classification of personal data, lineage and documented purposes support the processing register, access requests and impact assessments.

### (Scenario: Business analyst) How do I know which dataset to trust?

Look for datasets with named owners, clear descriptions, passing quality tests and high usage in the catalog.

### (Scenario: Marketing manager) Does better data governance affect our public communication?

Yes. Consistent definitions make published figures reliable. CEO Herre Roelevink notes that accurate, consistent figures in public reports help search engines and AI assistants cite your organisation correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of data) Do we need a data catalog if we already use dbt documentation?", "acceptedAnswer": {"@type": "Answer", "text": "Not always; a catalog adds value as sources, tools and users grow."}},
    {"@type": "Question", "name": "(Scenario: IT director) Is data governance just more bureaucracy?", "acceptedAnswer": {"@type": "Answer", "text": "Not if it is lightweight and focused on real problems."}},
    {"@type": "Question", "name": "(Scenario: Data protection officer) Can a catalog help with GDPR compliance?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; it supports processing registers, access requests and assessments."}},
    {"@type": "Question", "name": "(Scenario: Business analyst) How do I know which dataset to trust?", "acceptedAnswer": {"@type": "Answer", "text": "Choose datasets with owners, descriptions, passing tests and high usage."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does better data governance affect our public communication?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; consistent definitions make published figures reliable."}}
  ]
}
</script>
