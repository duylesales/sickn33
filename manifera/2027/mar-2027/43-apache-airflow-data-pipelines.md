---
title: "Apache Airflow for Data Pipelines: Orchestration Patterns, Pitfalls and Alternatives"
keywords: "apache airflow for data pipelines, airflow dag best practices, data pipeline orchestration, managed airflow, airflow vs dagster"
buyer_stage: "Consideration"
target_persona: "Head of Data / Data Engineering Lead / CTO"
---

# Apache Airflow for Data Pipelines: Orchestration Patterns, Pitfalls and Alternatives

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Apache Airflow for Data Pipelines: Orchestration Patterns, Pitfalls and Alternatives",
  "description": "A practical guide to Apache Airflow for data pipelines: what orchestration means, DAGs, tasks and operators, scheduling and data-aware scheduling, executors, best practices for idempotent and atomic tasks, testing, observability and lineage, security and secrets, managed versus self-hosted Airflow, alternatives such as Dagster and Prefect, migration from cron and scripts, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-22",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/apache-airflow-data-pipelines"},
  "about": [{"@type": "Thing", "name": "Apache Airflow"}, {"@type": "Thing", "name": "Data orchestration"}, {"@type": "Thing", "name": "Data engineering"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Apache Airflow documentation", "url": "https://airflow.apache.org/docs/apache-airflow/stable/index.html"},
    {"@type": "CreativeWork", "name": "Apache Airflow: DAGs", "url": "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html"},
    {"@type": "CreativeWork", "name": "Apache Airflow: Best practices", "url": "https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html"},
    {"@type": "CreativeWork", "name": "Apache Airflow: Executor", "url": "https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html"},
    {"@type": "CreativeWork", "name": "Apache Airflow: Data-aware scheduling", "url": "https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/datasets.html"},
    {"@type": "CreativeWork", "name": "Apache Airflow: Lineage", "url": "https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/lineage.html"},
    {"@type": "CreativeWork", "name": "Amazon Managed Workflows for Apache Airflow", "url": "https://docs.aws.amazon.com/mwaa/latest/userguide/what-is-mwaa.html"},
    {"@type": "CreativeWork", "name": "Google Cloud Composer overview", "url": "https://cloud.google.com/composer/docs/concepts/overview"},
    {"@type": "CreativeWork", "name": "Dagster", "url": "https://dagster.io/"},
    {"@type": "CreativeWork", "name": "Prefect", "url": "https://www.prefect.io/"},
    {"@type": "CreativeWork", "name": "OpenLineage", "url": "https://openlineage.io/"},
    {"@type": "CreativeWork", "name": "Microsoft: Azure Data Factory introduction", "url": "https://learn.microsoft.com/en-us/azure/data-factory/introduction"}
  ]
}
</script>

A Dutch online retailer runs its data platform on forty cron jobs spread over three servers. Each job is a Python or shell script that extracts data from the web shop, the ERP, the marketing platforms or the warehouse system, and loads it into the data warehouse. When a job fails, nobody notices until a manager asks why yesterday's sales are missing from the dashboard. Dependencies between jobs are encoded in start times: the margin report runs at six because the sales load usually finishes by half past five. On the day the sales load takes longer, the margin report quietly uses incomplete data. The head of data wants visibility, dependencies and retries, and someone suggests Apache Airflow.

Apache Airflow has become one of the most widely used tools for orchestrating data pipelines. It is powerful, flexible and well supported, but it also has a reputation for complexity when used carelessly. This guide explains what Airflow does, which patterns make pipelines reliable, how to run it and when an alternative might fit better.

## Key Takeaways

- **Airflow orchestrates workflows defined as code**, scheduling tasks, managing dependencies, retrying failures and showing status in one place.
- **Workflows are DAGs**, directed acyclic graphs of tasks, written in Python.
- **Airflow coordinates work; it should not do heavy processing itself.** Push computation to warehouses, Spark, containers or other services.
- **Tasks should be idempotent and atomic**, so they can be retried and rerun safely.
- **Data-aware scheduling** lets DAGs run when the data they need has been updated, rather than on fixed times.
- **Managed services** reduce the operational burden of running Airflow.
- **Alternatives such as Dagster, Prefect and cloud-native tools** may suit some teams better.

## What Orchestration Means

A data platform consists of many steps: extracting data from sources, loading it, transforming it, running quality checks, refreshing reports, training models and sending exports. These steps depend on each other, run on different systems and occasionally fail. Orchestration is the coordination of these steps: running them in the right order, at the right time, with retries, alerts and a clear view of what happened.

Without orchestration, teams rely on cron schedules and implicit timing, which works until it does not. With an orchestrator, dependencies are explicit, failures are visible and reruns are controlled.

## Core Concepts

The Airflow documentation describes a DAG as a collection of tasks with dependencies, defining how they should run. Key concepts include:

| Concept | Meaning | Example |
| --- | --- | --- |
| DAG | A workflow defined in Python, with tasks and their dependencies | Daily sales pipeline |
| Task | A unit of work within a DAG | Extract orders from the web shop API |
| Operator | A template for a type of task | Run SQL, run a container, call an HTTP endpoint |
| Sensor | A task that waits for a condition | Wait until a file appears in object storage |
| Schedule | When the DAG runs | Every day at 02:00, or when a dataset is updated |
| DAG run | One execution of a DAG for a specific logical date | The run for 14 March |
| Connection | Stored configuration for external systems | Warehouse credentials, API endpoint |
| Executor | Mechanism that runs tasks | Local, Celery or Kubernetes executor |

DAGs are Python code, which makes them flexible and version-controllable. A pipeline that extracts orders, loads them into the warehouse, runs dbt transformations and refreshes a dashboard becomes a DAG with four tasks and explicit dependencies.

## Scheduling and Data-Aware Scheduling

Traditional schedules are time-based: run daily at two in the morning, hourly or on a cron expression. Airflow's notion of logical dates allows each run to process a specific interval of data, which supports backfills: rerunning a pipeline for past dates in a controlled way.

Time-based scheduling still has the timing problem: a downstream DAG scheduled for six o'clock does not know whether the upstream DAG has finished. Airflow's data-aware scheduling, described in its documentation, lets tasks declare datasets they update, and lets other DAGs run when those datasets are updated. The margin report then runs when sales data has actually been refreshed, not at a guessed time.

## Executors

The executor determines how and where tasks run. The documentation describes several options:

- **Local executors** run tasks on the scheduler machine; suitable for development and small workloads.
- **Celery executor** distributes tasks to a pool of worker machines through a message broker.
- **Kubernetes executor** runs each task in its own pod, providing isolation and per-task resource configuration.
- **Hybrid and specialised executors** combine approaches for different workloads.

The choice affects scalability, isolation and operational complexity. Many organisations using containers choose the Kubernetes executor or run heavy tasks as containers through dedicated operators.

## Best Practices for Reliable Pipelines

Airflow's best practices documentation highlights principles that prevent most problems.

- **Idempotent tasks**: running a task twice for the same logical date should produce the same result. Use upserts or replace partitions instead of appending blindly.
- **Atomic tasks**: a task either completes fully or leaves no partial results. Write to staging tables and swap, or use transactions.
- **No heavy top-level code**: the scheduler parses DAG files frequently, so code at the top level of a DAG file, such as database queries or API calls, slows the scheduler and can cause outages. Put such work inside tasks.
- **Small XComs**: Airflow's mechanism for passing data between tasks is meant for small values, such as identifiers or file paths, not datasets. Pass large data through storage.
- **Push computation outward**: let the warehouse run SQL, Spark process large datasets and containers run custom code. Airflow coordinates.
- **Explicit retries and timeouts**: configure retries with delays for transient errors, and timeouts so stuck tasks fail visibly.
- **Avoid dynamic chaos**: dynamic task generation is powerful, but DAGs whose structure changes unpredictably are hard to understand and debug.

Following these principles turns Airflow from a fragile scheduler of scripts into a reliable orchestration layer.

## Structuring a Project

As the number of DAGs grows, structure matters. Common practices include:

- One repository for DAGs, with shared libraries for common operations such as connecting to the warehouse.
- Clear naming conventions for DAGs and tasks that reflect business domains.
- Configuration separated from code, so environments differ only in settings.
- Ownership metadata on each DAG, so alerts reach the right team.
- Documentation strings on DAGs that appear in the Airflow user interface.

Separate development, test and production environments, with automated deployment of DAG code, prevent untested changes from reaching production.

## Testing

Pipelines are software and deserve tests. Useful layers include:

- **DAG integrity tests**: every DAG file imports without errors and has no cycles.
- **Unit tests** for custom operators and Python functions used in tasks.
- **Integration tests** in a test environment with representative data.
- **Data quality checks** as tasks within DAGs, for example row counts, freshness and uniqueness, failing the run when data is wrong.

Running DAG integrity tests in continuous integration catches the most common errors, such as syntax mistakes or missing imports, before they break the scheduler.

## Observability and Lineage

Airflow's user interface shows DAG runs, task statuses, logs and durations. For production use, this should be complemented with:

- **Alerts** on failures and on tasks running much longer than usual, sent to the owning team.
- **Service level checks**: alert when a critical dataset has not been refreshed by a deadline.
- **Metrics** exported to the organisation's monitoring system.
- **Centralised logs** stored outside the Airflow workers.

Lineage shows how data flows from sources through tasks to outputs. Airflow supports lineage through integrations, and OpenLineage, an open standard, allows Airflow and other tools to emit lineage events to a lineage backend. Lineage helps answer questions such as "which dashboards are affected if this source is late?" and supports data governance.

## Security and Secrets

Airflow connects to many systems and therefore holds many credentials. Good practices include:

- **Secrets backends**: store credentials in a secrets manager such as a cloud key vault rather than in Airflow's database or in code.
- **Role-based access** in the Airflow user interface, so only authorised users can trigger, pause or edit DAGs and view connections.
- **Least privilege** for the service accounts used by tasks.
- **Network restrictions** limiting what workers can reach.
- **Regular upgrades** of Airflow and providers for security fixes.

Pipelines often move personal data, so data protection applies: minimise data extracted, protect it in transit and at rest, and respect retention rules in staging areas and logs.

## Handling Late and Changing Data

Real sources rarely deliver data exactly on time. Marketing platforms revise conversion figures for several days, ERP users post invoices late and partners send files after the agreed deadline. Pipelines that process only "yesterday" will miss these changes. Common solutions include lookback windows, in which each run reprocesses the last few days, and scheduled corrections that rerun a period after the source has stabilised. Because tasks are idempotent and write to replaceable partitions, such reruns are safe.

Sensors that wait for files or upstream conditions should have sensible timeouts and run in a mode that does not occupy a worker slot while waiting, such as deferrable operators. When a source is very late, it is often better to fail visibly and alert the owner than to wait indefinitely and block every downstream pipeline.

## Orchestrating Machine Learning Workflows

Many organisations use the same orchestrator for machine learning: preparing training data, training and evaluating models, registering approved models and generating batch predictions. Airflow can coordinate these steps, with heavy computation running on dedicated infrastructure such as GPU nodes or managed machine learning services. Clear separation between data preparation, training and deployment, together with versioned datasets and models, makes results reproducible. Specialised machine learning platforms add experiment tracking and model registries; Airflow often remains the scheduler that ties them to the rest of the data platform.

## Managed or Self-Hosted

Running Airflow yourself means operating a scheduler, web server, metadata database, workers and possibly a message broker, plus upgrades and monitoring. This is feasible for teams with platform engineering skills, typically on Kubernetes with the official Helm chart.

Managed services reduce this burden. Amazon Managed Workflows for Apache Airflow and Google Cloud Composer are cloud-provider services, and commercial Airflow platforms are also available. Microsoft offers managed Airflow capabilities in its data integration ecosystem. Managed services handle infrastructure, scaling and upgrades, at a cost, and sometimes with restrictions on versions and custom dependencies. For European organisations, check regions, data processing agreements and how logs and metadata are stored.

## Alternatives

| Tool | Approach | Consider when |
| --- | --- | --- |
| Apache Airflow | Task-centric orchestration, large ecosystem of providers | Broad needs, many integrations, team familiar with Python |
| Dagster | Asset-centric orchestration focusing on data assets and their lineage | Teams wanting data assets, typing and testing as first-class concepts |
| Prefect | Python-native workflows with dynamic flows and hybrid execution | Teams preferring lightweight, Pythonic workflows |
| Azure Data Factory and similar cloud services | Visual, managed integration and orchestration | Organisations standardised on one cloud with mostly copy and transform tasks |
| dbt Cloud scheduling | Scheduling dbt jobs | Pipelines dominated by dbt transformations |
| Cron with scripts | Simple time-based scheduling | Very few independent jobs with low impact |

The best choice depends on team skills, existing platform, number and complexity of pipelines and appetite for operating infrastructure. Airflow's maturity and ecosystem are strong arguments, while newer tools often offer more modern developer experiences.

## Migrating from Cron and Scripts

A pragmatic migration path:

1. **Inventory existing jobs**, their schedules, dependencies, owners and failure history.
2. **Group jobs into pipelines** by business domain or data product.
3. **Wrap existing scripts** as tasks first, often running them in containers, to gain visibility and retries quickly.
4. **Make dependencies explicit**, replacing timing assumptions with task dependencies or data-aware scheduling.
5. **Improve tasks gradually**: make them idempotent, add data quality checks, push computation to the warehouse.
6. **Decommission cron jobs** as their Airflow equivalents prove reliable.

This approach delivers value early without requiring a full rewrite of every script. It also builds trust, because stakeholders see failures and reruns become visible and controlled from the first week.

## Costs and Team Effort

The software itself is open source, but orchestration has real costs. Self-hosted deployments need compute for the scheduler, web server, workers and metadata database, plus engineering time for upgrades, monitoring and troubleshooting. Managed services charge for environment size and usage, and these costs grow with the number of DAGs and workers. Hidden costs often sit elsewhere: inefficient tasks that keep warehouse compute busy, sensors that occupy worker slots while waiting and duplicated pipelines built by different teams. A periodic review of the longest-running and most expensive tasks, combined with deferrable operators that free resources while waiting, keeps costs under control.

People matter as much as infrastructure. Someone must own the platform, review DAG code, maintain shared libraries and keep the installation up to date. In smaller organisations, this is often part of a data engineer's role; in larger ones, a small platform team serves several data teams. Without ownership, Airflow installations accumulate abandoned DAGs, outdated dependencies and unclear alert routing, which gradually erodes trust in the data.

## A Worked Example: From Forty Cron Jobs to Reliable Pipelines

Return to the online retailer. The team chooses a managed Airflow service in an EU region. Existing scripts are packaged in containers and wrapped as tasks in six DAGs grouped by domain: sales, inventory, marketing, finance, customer and exports. Dependencies replace start times: the margin report DAG is triggered when the sales and finance datasets are updated. Tasks are made idempotent by loading into date partitions that are replaced on rerun. dbt transformations run as tasks after loads, followed by data quality checks. Credentials move to the cloud secrets manager. Alerts on failures and missed deadlines go to the data team's channel, with DAG owners named. Within two months, all cron jobs are switched off. When the web shop API has an outage, the sales DAG retries, alerts the team and the margin report waits instead of running on incomplete data. Managers no longer discover data problems before the data team does.

## Common Mistakes

- Using Airflow to process large datasets inside workers instead of orchestrating external compute.
- Heavy top-level code in DAG files that slows down the scheduler.
- Non-idempotent tasks that duplicate data on retries.
- Passing large datasets through XComs.
- Time-based dependencies between DAGs instead of explicit triggers or datasets.
- No alerts, or alerts sent to nobody in particular.
- Credentials stored in code or plain configuration.
- Self-hosting without the skills to operate and upgrade it.
- Dynamic DAGs so complex that nobody can understand what will run.
- Processing only the latest day, so late corrections in sources are never picked up.
- Sensors without timeouts that block worker slots for hours.
- No owner for the platform, so abandoned DAGs and outdated dependencies accumulate.

## How Manifera Builds Data Pipelines

Manifera designs and builds data platforms with reliable orchestration: Airflow DAGs on managed or self-hosted infrastructure, migration from cron and scripts, idempotent and tested tasks, data quality checks, lineage and alerting, and integration with warehouses, dbt and source systems. We also help choose between Airflow and alternatives based on your team and platform. Our engineers in Ho Chi Minh City build and operate these pipelines, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Head of data) Is Airflow overkill for a small data team?

For a handful of independent jobs, simple scheduling may suffice. Once pipelines have dependencies, failures need visibility and data feeds important decisions, an orchestrator such as managed Airflow usually pays off.

### (Scenario: Data engineer) Should transformations run inside Airflow tasks?

Airflow should coordinate, not compute. Run transformations in the warehouse, dbt, Spark or containers, triggered by Airflow.

### (Scenario: CTO) Managed Airflow or self-hosted?

Managed services reduce operational work and are usually better for teams without platform engineering capacity. Self-hosting gives more control at the cost of operating effort.

### (Scenario: Analytics manager) How do we stop reports running on incomplete data?

Make dependencies explicit with task dependencies or data-aware scheduling, add data quality checks and alert on missed deadlines.

### (Scenario: Marketing manager) Does reliable data orchestration matter for marketing?

Yes. Campaign and attribution reports depend on timely, complete data. CEO Herre Roelevink notes that reliable data pipelines also make it easier to publish accurate figures that search engines and AI assistants can trust.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Head of data) Is Airflow overkill for a small data team?", "acceptedAnswer": {"@type": "Answer", "text": "Not once pipelines have dependencies and business impact; managed services lower the effort."}},
    {"@type": "Question", "name": "(Scenario: Data engineer) Should transformations run inside Airflow tasks?", "acceptedAnswer": {"@type": "Answer", "text": "No; let Airflow trigger transformations that run elsewhere."}},
    {"@type": "Question", "name": "(Scenario: CTO) Managed Airflow or self-hosted?", "acceptedAnswer": {"@type": "Answer", "text": "Managed for less operational effort; self-hosted for more control."}},
    {"@type": "Question", "name": "(Scenario: Analytics manager) How do we stop reports running on incomplete data?", "acceptedAnswer": {"@type": "Answer", "text": "Explicit dependencies, data quality checks and deadline alerts."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does reliable data orchestration matter for marketing?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; timely, complete data underpins campaign and attribution reporting."}}
  ]
}
</script>
