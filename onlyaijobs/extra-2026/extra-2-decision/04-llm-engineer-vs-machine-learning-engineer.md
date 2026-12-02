---
Title: "LLM Engineer vs Machine Learning Engineer: Which Role Should You Pursue?"
Keywords: llm engineer vs machine learning engineer, llm engineer career, generative ai engineer netherlands, ml engineer career choice, llm engineer vacature
Buyer Stage: Decision
Target Persona: B (Experienced AI or ML engineer)
Content Format: Comparison Guide
---

# LLM Engineer vs Machine Learning Engineer: Which Role Should You Pursue?

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "LLM Engineer vs Machine Learning Engineer: Which Role Should You Pursue?",
  "description": "A decision guide comparing LLM engineering and classical machine learning engineering: what each role builds, which skills last, how employers in the Netherlands advertise them and how to choose without chasing hype.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2027-08-21",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/llm-engineer-vs-machine-learning-engineer"},
  "inLanguage": "en",
  "about": [{"@type": "Thing", "name": "LLM engineering career"}, {"@type": "Thing", "name": "Machine learning engineering career"}, {"@type": "Place", "name": "Netherlands"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Regulation (EU) 2024/1689 (Artificial Intelligence Act), EUR-Lex", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"},
    {"@type": "CreativeWork", "name": "NIST AI Risk Management Framework", "url": "https://www.nist.gov/itl/ai-risk-management-framework"},
    {"@type": "CreativeWork", "name": "Hugging Face Learn", "url": "https://huggingface.co/learn"},
    {"@type": "CreativeWork", "name": "Stack Overflow Developer Survey 2025", "url": "https://survey.stackoverflow.co/2025/"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "Large language model"},
    {"@type": "Thing", "name": "Retrieval-augmented generation"},
    {"@type": "Thing", "name": "Fine-tuning"},
    {"@type": "Thing", "name": "LLM evaluation"},
    {"@type": "Thing", "name": "Gradient boosting"},
    {"@type": "Thing", "name": "Time series forecasting"},
    {"@type": "Legislation", "name": "EU Artificial Intelligence Act"},
    {"@type": "Organization", "name": "NIST"},
    {"@type": "Organization", "name": "Hugging Face"}
  ]
}
</script>

Few job titles have appeared as quickly as "LLM engineer". Within a short period, vacancies for engineers who build applications on large language models went from rare to routine, and many machine learning engineers began to wonder whether their skills in tabular models, forecasting and classical deep learning were becoming less valuable. At the same time, many engineers who moved into LLM work discovered that a large part of the job is software integration, evaluation and cost control rather than modelling.

This guide is for engineers deciding which direction to take: towards LLM-centred application work, or towards broader machine learning engineering. It explains what each role actually builds, which skills are durable, how Dutch employers advertise these roles, and how to choose based on the work you want to do rather than the title that looks best this year.

## The Short Answer

Choose **LLM engineering** if you enjoy building products around language: retrieval systems, assistants, document processing, agents and workflows, and you are comfortable with fast-moving tooling, probabilistic outputs and evaluation problems that have no single right answer.

Choose **machine learning engineering** in the broader sense if you enjoy training models on an organisation's own data - demand forecasts, risk scores, recommendations, anomaly detection, computer vision - and you want skills that apply across a wide range of problems regardless of which model family is fashionable.

The best long-term position is often a machine learning engineer who can also build well with LLMs. The worst is an engineer who knows one vendor's API and nothing underneath it.

## What Each Role Builds

An **LLM engineer** typically builds applications that use pre-trained large language models, either through a provider's API or self-hosted open-weight models. The work includes designing prompts and system instructions, building retrieval-augmented generation pipelines that ground answers in an organisation's documents, chaining model calls into workflows or agents, handling structured outputs, fine-tuning when it is justified, and - crucially - evaluating whether the system is accurate, safe and affordable. The model is usually not trained from scratch; the engineering is in how it is used.

A **machine learning engineer** typically builds systems around models trained on the organisation's own data. The work includes feature engineering, training and validating models, deploying them as services or batch jobs, monitoring for drift and retraining. The models may be gradient-boosted trees for credit risk, time-series models for energy demand, convolutional networks for quality inspection, or recommendation models for e-commerce. LLMs may be one tool among many.

The difference is less about mathematics than about where the leverage lies: in LLM work, the leverage is in system design around a powerful general model; in classical ML work, the leverage is in data and modelling specific to the problem.

## A Direct Comparison

| Dimension | LLM engineer | Machine learning engineer |
|---|---|---|
| Typical systems | RAG, assistants, document processing, agents | Forecasting, scoring, recommendations, vision, anomaly detection |
| Model source | Pre-trained models via API or open weights | Models trained on the organisation's data |
| Core skills | Software engineering, retrieval, evaluation, prompt and context design | Data, features, training, validation, deployment, monitoring |
| Hardest problem | Reliable evaluation of open-ended output | Data quality and generalisation |
| Cost driver | Inference cost per request, token usage | Training and serving infrastructure, data pipelines |
| Tool stability | Changes very quickly | More stable, mature practices |
| Market spread | Concentrated in organisations investing in GenAI | Broad across sectors |

## Why the Distinction Matters for Your Career

The two roles reward different investments.

LLM engineering rewards **speed of learning and strong software engineering**. The tools, model capabilities and best practices change quickly. An engineer who learned a particular framework a year ago may find it superseded. What lasts is the underlying discipline: retrieval design, evaluation methodology, security thinking, cost awareness and the ability to build maintainable software around unreliable components.

Machine learning engineering rewards **depth in data and statistics**. Understanding bias and variance, leakage, validation strategy, calibration and the behaviour of models under distribution shift remains useful whatever the model family. These skills also make you a better LLM engineer, because evaluating an LLM system is fundamentally a statistical problem.

If you are early in your career, investing in the durable foundations of ML engineering and adding LLM skills on top is usually more robust than the reverse.

## How Dutch Employers Advertise These Roles

In the Netherlands, the language around these roles is still settling.

**"AI engineer" often means LLM engineer.** Many vacancies titled "AI Engineer" or "Generative AI Engineer" describe application development with LLMs: building assistants, integrating models into existing software, implementing RAG. Read the responsibilities.

**"Machine learning engineer" often means broader ML.** Vacancies with this title more often mention training pipelines, feature engineering and model deployment, although some now include LLM work as well.

**Consultancies advertise both heavily.** IT consultancies and secondment firms recruit for GenAI projects at clients across sectors. The work can be varied but sometimes involves short proofs of concept rather than production systems.

**Traditional sectors mix both.** Banks, insurers, energy companies and logistics firms in the Netherlands often run established ML models for core processes and are adding LLM applications for document handling and customer service. These employers can offer exposure to both.

## The Evaluation Problem

If there is one skill that separates strong LLM engineers from weak ones, it is evaluation.

A classical ML model has a clear target and a clear metric: accuracy, recall, mean absolute error. An LLM application producing summaries, answers or decisions often has no single correct output. Engineers must design evaluation sets, define criteria, use human review where needed, measure retrieval quality separately from generation quality, and track regressions when prompts or models change.

Organisations that do this well produce reliable systems. Organisations that skip it ship demos that degrade in production. When you interview for an LLM role, ask how the team evaluates its systems. If the answer is "we try it and see", you will be doing a lot of firefighting.

## Cost, Latency and Security

LLM systems introduce operational concerns that classical ML engineers handle differently.

**Cost** scales with usage in a way that training-based systems often do not. An LLM engineer needs to understand token consumption, caching, model selection by task and when a smaller model is good enough.

**Latency** matters for interactive applications, and chained calls add up quickly.

**Security** includes new attack surfaces such as prompt injection, data leakage through retrieval and misuse of tools that agents can call. Organisations increasingly expect LLM engineers to think about these risks from the start.

Machine learning engineers face their own versions of these issues - serving costs, inference latency, adversarial inputs - but the patterns are more established.

## Regulation and Accountability

The EU AI Act sets obligations according to the risk of an AI system's use, and includes specific provisions for general-purpose AI models and transparency obligations for certain systems that interact with people or generate content. For engineers, this means that both LLM applications and classical ML systems may carry documentation, transparency and oversight requirements depending on how they are used. A credit-scoring model and a hiring assistant can both fall into high-risk categories regardless of whether they use an LLM.

The practical career implication is that engineers who can document how a system works, how it was evaluated and how it is monitored will be valued in both roles.

## What the Public Evidence Tells Us

Several authoritative sources help put the LLM-versus-ML question in perspective without relying on hype.

**The EU AI Act**, published as Regulation (EU) 2024/1689 and available on EUR-Lex, distinguishes between providers of general-purpose AI models and those who build systems on top of them. Most LLM engineers in the Netherlands work on the second side: they deploy or integrate models rather than train foundation models. Reading the definitions clarifies which obligations are likely to touch your work.

**The NIST AI Risk Management Framework**, published by the US National Institute of Standards and Technology and widely used by European organisations as a practical reference, organises AI risk work around functions it calls Govern, Map, Measure and Manage. NIST has also published a companion profile for generative AI. For a candidate, the framework is a useful map of the skills employers increasingly need beyond building: measurement, documentation and ongoing management of risk.

**Hugging Face's free courses** cover transformers, fine-tuning and related topics in depth. Working through them is an inexpensive way to discover whether you enjoy the model-level side of LLM work, or whether you prefer to treat models as components.

**The Stack Overflow Developer Survey** reports year on year on developers' use of AI tools and their trust in AI output. Recent editions show widespread adoption alongside persistent concerns about accuracy - a useful reminder that the hardest part of LLM engineering is reliability, not access.

## How to Choose

Ask yourself:

- Do you enjoy working with data specific to an organisation, or with general-purpose models applied to many tasks?
- Are you comfortable with a toolset that changes every few months?
- Would you rather tune a model's features or design a system's retrieval and evaluation?
- How important is a broad market across sectors and regions?
- Do you enjoy software integration work, or would you rather focus on modelling?

If your answers lean towards fast-moving systems, language and integration, LLM engineering is a good fit. If they lean towards data, statistics and breadth, broader ML engineering is.

## Questions to Ask Employers

- What is the LLM system for, and who uses it today?
- How is quality evaluated, and how often?
- Is it in production, or still a proof of concept?
- Which models are used, and who decides when to change them?
- Are there classical ML systems as well, and could I work on them?
- How are cost and security monitored?

The answers reveal whether a role is genuine production engineering or demo work.

## When Each Choice Is Clearly Right

**LLM engineering is likely right if:**

- You are a strong software engineer who enjoys building products.
- You are fascinated by language and retrieval problems.
- You enjoy rapid change and can keep learning continuously.
- You are joining an organisation with real production use cases and a serious approach to evaluation.

**Broader ML engineering is likely right if:**

- You enjoy statistics and modelling on specific data.
- You want skills that apply across many sectors.
- You prefer mature practices to fast-changing tools.
- You want to work in sectors such as energy, manufacturing, logistics or finance where classical ML remains central.

## Building a Combined Profile

The strongest candidates in the coming years are likely to combine both. Practical steps:

- If you are an ML engineer, build one production-quality LLM application with proper evaluation, and write up how you measured quality.
- If you are an LLM engineer, train and deploy one classical model on tabular or time-series data, and write up how you validated it.
- In both cases, learn evaluation and monitoring deeply; they transfer across model families.

## Open-Weight or API Models: A Career Consideration

LLM roles divide further according to how an organisation accesses models, and that division shapes what you learn.

In organisations that use **commercial APIs**, the engineering focuses on application architecture: retrieval, orchestration, evaluation, guardrails, cost management and vendor selection. You learn to build reliable products quickly, but you may rarely touch model internals.

In organisations that **self-host open-weight models** - often for reasons of data sovereignty, cost at scale or regulatory comfort, which are common considerations in European healthcare, government and finance - the work extends into inference infrastructure, GPU capacity planning, quantisation, serving frameworks and fine-tuning. This side of LLM engineering overlaps heavily with MLOps and classical ML engineering, and the skills are arguably more durable.

When you compare offers, ask which approach the organisation uses and whether that is likely to change. A role that combines both gives you the broadest experience.

## What the First Six Months Look Like

In a typical **LLM engineering** role, the first months often involve taking over or building an application that already has users: a document assistant, a customer service tool, an internal search system. You will spend time understanding failure cases, building an evaluation set from real queries, improving retrieval, and negotiating with stakeholders about what "good enough" means. Expect to spend more time on data and evaluation than you anticipated.

In a typical **ML engineering** role, the first months often involve understanding an existing model's data pipeline, retraining process and monitoring, then improving one part of it - a feature, a validation step, a deployment process. Expect to spend more time on data quality than on model architecture.

In both, the engineers who are trusted quickly are the ones who measure before they change things.

## Portfolio Evidence Employers Look For

For **LLM roles**, strong evidence is a working application with a documented evaluation approach: how you built the test set, which metrics you used, how retrieval quality was measured separately from answer quality, and what you changed as a result. A short write-up of a failure and how you diagnosed it is often more persuasive than a polished demo.

For **ML roles**, strong evidence is a model trained on realistic data with a clear validation strategy, a deployment and a monitoring plan. Explain how you avoided leakage and how you would detect drift.

For both, readable code, tests and a README that a stranger can follow matter more than the sophistication of the model.

## Where These Roles Sit Geographically

LLM application roles in the Netherlands concentrate where software product teams concentrate: Amsterdam, Utrecht, Rotterdam and Eindhoven, plus consultancies that place engineers across the country. Broader ML engineering roles are more evenly spread, because the organisations that run forecasting, maintenance or quality models - manufacturers, energy companies, logistics firms, agricultural technology companies - are located throughout the country, from Groningen to Limburg.

If staying close to home matters to you, check how many roles of each type exist within a realistic commute before you specialise. A narrow specialism with no local demand turns every job change into a relocation decision.

## Mistakes to Avoid

**Chasing the title.** "LLM engineer" is in demand now, but a role that consists of wiring APIs together without evaluation will not build lasting skills.

**Dismissing classical ML.** Many of the most valuable systems in Dutch organisations - forecasting, pricing, risk, maintenance - remain classical ML problems.

**Ignoring software engineering.** Both roles require production-quality code. Notebook-only experience is a weakness in either.

**Joining a proof-of-concept factory.** If every project ends at a demo, ask why before you join.

## Key Takeaways

- LLM engineers build systems around pre-trained models; ML engineers build systems around models trained on the organisation's own data.
- LLM engineering changes quickly and rewards software engineering and evaluation skill; ML engineering rewards depth in data and statistics.
- Dutch vacancies titled "AI engineer" often mean LLM work, so read responsibilities rather than titles.
- Evaluation, cost and security are the hard parts of LLM work; ask how a team handles them.
- A combined profile - ML foundations plus production LLM experience - is the most robust position.

## Where to Start

Compare what is actually advertised near you: filter by machine learning and generative AI categories, and read the responsibilities to see which roles are production work.

Browse current AI, machine learning and data jobs by category and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: engineer comparing roles) What is the difference between an LLM engineer and a machine learning engineer?
An LLM engineer builds applications around pre-trained language models, focusing on retrieval, workflows and evaluation. A machine learning engineer builds systems around models trained on an organisation's own data.

### (Scenario: ML engineer worried about relevance) Is classical machine learning becoming less valuable?
No. Forecasting, risk scoring, recommendations and vision remain core in many sectors, and the statistical skills behind them also make better LLM engineers.

### (Scenario: candidate reading vacancies) Do Dutch vacancies for AI engineers mean LLM work?
Often, yes. Many "AI Engineer" and "Generative AI Engineer" roles describe LLM application work. Read the responsibilities to be sure.

### (Scenario: candidate preparing for interviews) What skill matters most for LLM engineering?
Evaluation: designing test sets, criteria and monitoring for open-ended outputs. Strong software engineering, cost awareness and security thinking follow closely.

### (Scenario: engineer planning long term) Should I specialise in LLMs or stay broad?
For most engineers, the most robust path is broad ML foundations plus demonstrable production LLM experience, rather than specialising in one vendor's tools.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "What is the difference between an LLM engineer and a machine learning engineer?", "acceptedAnswer": {"@type": "Answer", "text": "LLM engineers build around pre-trained language models; ML engineers build around models trained on the organisation's own data."}},
    {"@type": "Question", "name": "Is classical machine learning becoming less valuable?", "acceptedAnswer": {"@type": "Answer", "text": "No; forecasting, risk, recommendations and vision remain core in many sectors."}},
    {"@type": "Question", "name": "Do Dutch vacancies for AI engineers mean LLM work?", "acceptedAnswer": {"@type": "Answer", "text": "Often, yes; read the responsibilities to be sure."}},
    {"@type": "Question", "name": "What skill matters most for LLM engineering?", "acceptedAnswer": {"@type": "Answer", "text": "Evaluation of open-ended outputs, followed by software engineering, cost and security."}},
    {"@type": "Question", "name": "Should I specialise in LLMs or stay broad?", "acceptedAnswer": {"@type": "Answer", "text": "Broad ML foundations plus production LLM experience is the most robust path."}}
  ]
}
</script>
