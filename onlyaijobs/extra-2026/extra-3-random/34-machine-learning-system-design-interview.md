---
Title: "Machine Learning System Design Interview: A Step-by-Step Framework With Practice Problems"
Keywords: machine learning system design interview, ml system design, ml design interview framework, ml engineer interview preparation, recommendation system design interview, OnlyAIJobs
Buyer Stage: Decision
Target Persona: B (Experienced AI or ML engineer)
Content Format: Interview Guide
---

# Machine Learning System Design Interview: A Step-by-Step Framework With Practice Problems

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Machine Learning System Design Interview: A Step-by-Step Framework With Practice Problems",
  "description": "A preparation guide to the machine learning system design interview: what interviewers assess, a seven-step framework, a full walkthrough, practice problems for recommendation, search, fraud and LLM systems, and the mistakes that cost candidates offers.",
  "author": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "publisher": {"@type": "Organization", "name": "OnlyAIJobs", "url": "https://onlyaijobs.eu"},
  "datePublished": "2028-01-03",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://onlyaijobs.eu/blog/machine-learning-system-design-interview"},
  "inLanguage": "en",
  "citation": [
    {"@type": "CreativeWork", "name": "Google: Rules of Machine Learning", "url": "https://developers.google.com/machine-learning/guides/rules-of-ml"},
    {"@type": "CreativeWork", "name": "ml-ops.org", "url": "https://ml-ops.org/"},
    {"@type": "CreativeWork", "name": "Continuous Delivery for Machine Learning (martinfowler.com)", "url": "https://martinfowler.com/articles/cd4ml.html"},
    {"@type": "CreativeWork", "name": "Google SRE Books", "url": "https://sre.google/books/"},
    {"@type": "CreativeWork", "name": "Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv:2005.11401)", "url": "https://arxiv.org/abs/2005.11401"},
    {"@type": "CreativeWork", "name": "MLflow documentation", "url": "https://www.mlflow.org/docs/latest/index.html"},
    {"@type": "CreativeWork", "name": "Kubernetes documentation", "url": "https://kubernetes.io/docs/home/"},
    {"@type": "CreativeWork", "name": "Apache Spark documentation", "url": "https://spark.apache.org/docs/latest/"},
    {"@type": "CreativeWork", "name": "TREC (Text REtrieval Conference)", "url": "https://trec.nist.gov/"},
    {"@type": "CreativeWork", "name": "Regulation (EU) 2016/679 (GDPR) on EUR-Lex", "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"},
    {"@type": "CreativeWork", "name": "Regulation (EU) 2024/1689 (AI Act) on EUR-Lex", "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"}
  ],
  "mentions": [
    {"@type": "Organization", "name": "OnlyAIJobs"},
    {"@type": "Thing", "name": "ML system design"},
    {"@type": "Thing", "name": "Recommendation systems"},
    {"@type": "Thing", "name": "Feature engineering"},
    {"@type": "Thing", "name": "Online and offline evaluation"},
    {"@type": "Thing", "name": "Model serving"}
  ]
}
</script>

For mid-level and senior machine learning engineers, the machine learning system design interview is often the round that decides the offer. Coding rounds show you can implement; ML theory rounds show you understand algorithms; but the design round shows whether you can build a complete system that solves a real problem under real constraints. It is also the round where experienced engineers most often underperform, because the format is open-ended and rewards structure as much as knowledge.

This guide explains what interviewers assess, gives a seven-step framework, walks through a complete design, offers practice problems across common domains, and lists the mistakes that cost candidates offers. It is written for engineers interviewing at European technology companies, scale-ups and AI teams in larger organisations, where ML system design rounds are now common for ML engineer, applied scientist and senior data scientist roles.

## What Interviewers Assess

A typical ML system design round lasts 45 to 60 minutes. You receive a broad prompt, such as "Design a system that recommends articles to users" or "Design a fraud detection system for payments", and lead the discussion. Interviewers usually assess:

- **Problem framing**: do you clarify goals, users, constraints and success metrics before designing?
- **ML formulation**: can you turn a business problem into an ML task with labels, features and objectives?
- **Data understanding**: do you consider data sources, quality, labelling, bias and privacy?
- **Modelling judgement**: do you choose appropriate models and start with baselines?
- **Evaluation**: do you define offline and online evaluation sensibly?
- **System architecture**: can you design training pipelines, serving, storage and monitoring?
- **Trade-offs**: do you reason about latency, cost, accuracy, freshness and complexity?
- **Communication**: can you structure the discussion and respond to feedback?

Unlike a classic software system design interview, the emphasis is on the full ML lifecycle rather than only distributed systems scale. But infrastructure still matters, especially for senior roles.

## The Seven-Step Framework

**Step 1: Clarify requirements (5-8 minutes).** Ask about the business goal, users, scale, latency requirements, existing systems, data availability and constraints such as privacy or regulation. Summarise the requirements back to the interviewer.

**Step 2: Frame the ML problem (5 minutes).** Define the prediction target, the type of task (classification, ranking, regression, generation), and how predictions will be used.

**Step 3: Data and labels (5-8 minutes).** Identify data sources, how labels are obtained, potential biases, data freshness and privacy considerations.

**Step 4: Features and models (8-10 minutes).** Propose a baseline, then improvements. Describe key feature groups and model choices, explaining trade-offs.

**Step 5: Evaluation (5-8 minutes).** Define offline metrics, online metrics and experiment design.

**Step 6: Serving and architecture (8-10 minutes).** Describe the training pipeline, feature computation, model serving, latency strategy and storage.

**Step 7: Monitoring and iteration (5 minutes).** Explain how you detect problems, retrain models and improve the system over time.

Time allocations are guidelines. Interviewers may steer you deeper into certain areas; follow their lead while keeping the overall structure visible.

## Step 1 in Depth: Clarifying Requirements

Strong candidates ask focused questions, such as:

- What is the business objective: engagement, revenue, retention, risk reduction?
- Who are the users, and how many?
- What latency is acceptable for predictions?
- How often does the underlying data change?
- What data do we already collect?
- Are there regulatory or privacy constraints?
- What exists today: a rule-based system, a simple model, nothing?

Avoid asking dozens of questions without direction. Ask the ones that change your design, and state reasonable assumptions when the interviewer leaves things open.

## Step 2 in Depth: Framing the ML Task

The same business problem can be framed in different ways. A recommendation system can be framed as predicting clicks, predicting watch time, ranking items by expected satisfaction, or a multi-objective combination. Fraud detection can be framed as binary classification, anomaly detection or ranking transactions for review. Explain your choice and its consequences. For example, optimising for clicks may favour sensational content; optimising for long-term satisfaction is better aligned with user value but harder to measure.

Google's "Rules of Machine Learning" stress choosing simple, observable objectives at first and being careful about proxies. Mentioning this kind of reasoning shows maturity.

## Step 3 in Depth: Data and Labels

Discuss where training data comes from: logs, transactions, user feedback, human labelling or third-party sources. Address common issues:

- **Label delay**: fraud labels may arrive weeks later through chargebacks.
- **Selection bias**: recommendation logs reflect what the previous system showed.
- **Class imbalance**: fraud and anomalies are rare.
- **Data quality**: missing values, duplicates, inconsistent schemas.
- **Privacy**: in Europe, GDPR principles such as purpose limitation and data minimisation affect which data you can use and how long you can keep it.

Interviewers appreciate candidates who raise these issues proactively.

## Step 4 in Depth: Features and Models

Start with a baseline: popularity-based recommendations, logistic regression for fraud, BM25 for search. Then propose improvements, such as gradient-boosted trees, two-tower neural models for retrieval, or transformer-based rankers. Describe feature groups rather than listing individual features: user features, item features, context features and interaction features. Discuss how features are computed in batch and in real time, and how you prevent training-serving skew by sharing feature logic.

For systems involving language models, explain whether you would use retrieval-augmented generation, an approach described by Lewis and colleagues in their 2020 paper on arXiv, fine-tuning or prompting alone, and why.

## Step 5 in Depth: Evaluation

**Offline metrics** depend on the task: precision, recall and AUC for classification; NDCG, MRR and recall at k for ranking; RMSE or MAE for regression. Information retrieval evaluation has a long tradition, exemplified by the NIST Text REtrieval Conference (TREC), which established many ranking evaluation methods still used today.

**Online metrics** reflect business outcomes: click-through rate, conversion, retention, fraud losses, manual review workload.

**Experiment design**: A/B tests with appropriate duration, guardrail metrics and statistical power. Mention risks such as novelty effects and interference between users.

Explain how offline metrics connect to online outcomes and why they sometimes diverge.

## Step 6 in Depth: Serving and Architecture

Describe a clear architecture:

- **Data ingestion and storage**: event streams, data lake or warehouse, processed with tools such as Apache Spark for large-scale batch computation.
- **Feature pipelines**: batch and streaming feature computation, a feature store or shared feature definitions.
- **Training pipeline**: scheduled or triggered training, experiment tracking and model registry, for example with MLflow.
- **Serving**: batch predictions, online inference services or a combination, often containerised and orchestrated with Kubernetes.
- **Candidate generation and ranking**: for recommendation and search, a two-stage design where a fast retrieval step selects candidates and a more expensive model ranks them.
- **Caching and latency management**: precomputation, approximate nearest neighbour search, model distillation.

Practices described in Martin Fowler's article on continuous delivery for machine learning and on ml-ops.org, such as versioning data and models and automating deployment, show you think about production maturity.

## Step 7 in Depth: Monitoring and Iteration

Explain what you monitor: input data distributions, prediction distributions, model performance when labels arrive, latency, error rates and business metrics. Describe alerting thresholds and responses. Google's SRE books provide useful concepts such as service level objectives and incident response, which apply to ML services. Discuss retraining strategy: scheduled, triggered by drift, or continuous. Mention feedback loops, where the model influences the data it later trains on, and how you would mitigate them, for example through exploration or randomisation.

## A Complete Walkthrough: News Article Recommendations

To illustrate the framework, here is a condensed walkthrough for the prompt "Design a system that recommends news articles on a European news site's homepage."

**Requirements.** Goal: increase meaningful engagement, measured by return visits and reading time, not only clicks. Several million daily users, many anonymous. Articles are fresh: thousands published daily, most relevant for a day or two. Latency under 100 milliseconds for homepage rendering. Editorial constraints: certain stories must appear; diversity of topics matters. GDPR applies; personalisation requires a lawful basis and respect for consent choices.

**ML framing.** Ranking problem: for each user and request, rank candidate articles by predicted probability of meaningful engagement, defined as a click followed by reading time above a threshold.

**Data.** Impression and click logs, reading time, article metadata and text, user history for logged-in or consenting users, context such as time and device. Labels from engagement events. Bias: previous homepage positions influence clicks, so log positions and correct for position bias.

**Baseline.** Rank recent articles by popularity within the last hours, adjusted by editorial priority.

**Improved model.** Two stages. Candidate generation: recent articles plus content-based retrieval using article embeddings and user interest embeddings. Ranking: gradient-boosted trees or a neural ranker using user, article, context and interaction features. Cold start for new articles uses content features; cold start for anonymous users uses context and popularity.

**Evaluation.** Offline: NDCG and recall on held-out days, with position-bias correction. Online: A/B test measuring return visits, reading time and click-through, with guardrails on topic diversity and editorial compliance.

**Architecture.** Streaming ingestion of events; near-real-time features for article popularity; batch-computed user embeddings refreshed daily; ranking service deployed in containers with caching; precomputed candidate lists per segment for fallback.

**Monitoring.** Track engagement metrics, prediction distributions, latency and diversity. Retrain the ranker daily due to fast-changing content.

This walkthrough fits within about 40 minutes when presented concisely, leaving time for follow-up questions.

## Practice Problems

1. **Fraud detection for card payments.** Focus on label delay, class imbalance, real-time latency and cost-sensitive evaluation.
2. **Search ranking for an e-commerce site.** Focus on query understanding, retrieval, learning to rank and relevance evaluation.
3. **Customer support assistant using a language model.** Focus on retrieval, hallucination risk, evaluation, privacy and human handover.
4. **Demand forecasting for a grocery chain.** Focus on time series features, hierarchical forecasts and evaluation by store and product.
5. **Content moderation for a community platform.** Focus on precision versus recall trade-offs, human review queues and multilingual content.
6. **Estimated time of arrival prediction for a delivery service.** Focus on real-time features, regression evaluation and uncertainty.
7. **Duplicate listing detection for a marketplace.** Focus on embeddings, similarity search and thresholds.

Practise each in 45 minutes, ideally with a partner playing interviewer.

## Designing LLM-Based Systems

More interviews now include language model systems. Key topics include:

- choosing between prompting, retrieval and fine-tuning;
- retrieval design: chunking, embeddings, hybrid search and reranking;
- evaluation: task-specific test sets, human review, automated evaluation with caution;
- safety: prompt injection, data leakage and harmful outputs;
- cost and latency: model selection, caching and routing;
- privacy: handling personal data in prompts and logs under GDPR.

Interviewers look for candidates who treat language models as components in a system with evaluation and controls, not as magic.

## How Seniority Changes Expectations

**Mid-level candidates** should present a coherent end-to-end design with sensible models and metrics.

**Senior candidates** should go deeper on trade-offs, scale, failure modes, experimentation and monitoring, and should drive the discussion confidently.

**Staff and principal candidates** should discuss organisational aspects: platform reuse, team ownership, build versus buy, long-term evolution and risk management.

## Communication Tips

- Draw a simple diagram early and update it.
- State assumptions explicitly.
- Summarise at transitions: "So far we have X; next I will cover Y."
- Invite feedback: "Would you like me to go deeper on features or move to serving?"
- Admit uncertainty honestly and reason through it.

## Trade-Offs Interviewers Love to Probe

Senior design rounds often turn into discussions of trade-offs. Prepare clear positions on these common ones:

**Batch versus real-time inference.** Batch predictions are cheaper and simpler, and they suit use cases where inputs change slowly, such as daily product recommendations by email. Real-time inference is needed when context matters at request time, such as fraud scoring or search ranking. Many systems combine both: batch-computed candidates and embeddings with real-time ranking.

**Model complexity versus latency.** A larger model may improve accuracy but break latency budgets. Options include distillation, quantisation, caching, two-stage architectures and running expensive models only on top candidates.

**Freshness versus stability.** Frequent retraining keeps models current but increases operational risk and can introduce unexpected behaviour. Explain how you would validate new models before promotion, for example with shadow deployments and automated checks against holdout sets.

**Precision versus recall.** The right balance depends on error costs. In fraud detection, missing fraud costs money, but false positives annoy legitimate customers and create review workload. Discuss how you would choose thresholds with business stakeholders.

**Build versus buy.** Managed services and vendor APIs speed up delivery but may raise cost, lock-in and data protection questions. In Europe, data residency and processing agreements often influence this choice.

## Handling Interviewer Pushback

Interviewers frequently challenge your design: "What if latency must be under 20 milliseconds?", "What if you have no labels?", "What if traffic grows tenfold?". These challenges are not signs that you are failing; they test adaptability. Respond by restating the new constraint, explaining which parts of the design are affected and proposing adjustments. If you do not know the best answer, reason aloud from principles. Defending a design rigidly against reasonable concerns is a negative signal, while abandoning a sound design at the first question also looks weak. Aim for thoughtful adjustment.

## Fairness, Explainability and Regulation

European interviewers increasingly ask about fairness and explainability, especially for systems affecting people's access to credit, jobs, housing or services. Be ready to discuss how you would measure performance across user groups, how you would explain individual decisions where required, and how human oversight fits into the system. Mention that some use cases are classified as high-risk under the EU AI Act, which brings obligations around data governance, documentation, logging and human oversight. You do not need legal detail, but showing awareness signals that you can design systems suitable for the European market.

## A Preparation Plan for Two Weeks

**Days 1-3.** Learn the framework and review fundamentals: ranking metrics, classification metrics, A/B testing, feature pipelines and serving patterns.

**Days 4-7.** Complete one practice problem per day under time pressure. Write a short self-review after each: what you missed, where you lost time.

**Days 8-10.** Practise with a partner who interrupts and pushes back. Focus on trade-offs and adapting designs.

**Days 11-14.** Study the target company's products and think about how their systems might work. Prepare two or three designs relevant to their domain, and rest before the interview.

## What Practitioners and References Show

**Google's Rules of Machine Learning** guide objective selection and baseline-first thinking.

**ml-ops.org** and **Martin Fowler's article on continuous delivery for machine learning** describe production practices.

**Google's SRE books** cover reliability and monitoring concepts for ML services.

**The RAG paper by Lewis et al.** underpins many LLM system designs.

**MLflow**, **Kubernetes** and **Apache Spark documentation** describe tools commonly referenced in designs.

**TREC** represents the tradition of rigorous ranking evaluation.

**The GDPR and the EU AI Act on EUR-Lex** define privacy and AI-specific constraints for European systems.

## Common Mistakes

**Jumping straight to models.** Clarify requirements and framing first.

**Ignoring data issues.** Labels, bias and freshness often matter more than architecture.

**Skipping baselines.** Interviewers expect a simple starting point.

**Only offline metrics.** Connect to online outcomes and experiments.

**No monitoring plan.** Production systems need observation and iteration.

## Key Takeaways

- The machine learning system design interview assesses framing, data, modelling, evaluation, architecture and communication.
- Use a seven-step framework and keep it visible during the discussion.
- Start with baselines and explain trade-offs explicitly.
- Prepare for LLM-based system designs, including evaluation and safety.
- Practise timed designs across several domains with a partner.

## Where to Start

Pick three practice problems from this guide and complete each in 45 minutes this week, drawing diagrams and recording yourself. Then explore ML engineering vacancies at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs). Employers hiring ML engineers can list their first vacancy free via info@onlyaijobs.eu.

## Frequently Asked Questions

### (Scenario: data scientist moving to ML engineering) How much infrastructure knowledge do I need?
Enough to describe training pipelines, serving options, feature computation and monitoring. Deep distributed systems knowledge matters more for senior and platform roles.

### (Scenario: candidate who ran out of time) How do I avoid running out of time?
Follow a timed framework, summarise frequently and ask the interviewer where to go deeper.

### (Scenario: candidate unsure about models) Should I propose deep learning models?
Start with a baseline, then propose more complex models only where they add clear value.

### (Scenario: candidate interviewing for LLM roles) Will I get LLM system design questions?
Increasingly yes. Prepare retrieval, evaluation, safety and cost considerations.

### (Scenario: employer) Can we list ML engineering roles on OnlyAIJobs?
Yes. Your first vacancy is free via info@onlyaijobs.eu.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "How much infrastructure knowledge do I need for ML system design interviews?", "acceptedAnswer": {"@type": "Answer", "text": "Enough to describe pipelines, serving, features and monitoring; more for senior roles."}},
    {"@type": "Question", "name": "How do I avoid running out of time in an ML system design interview?", "acceptedAnswer": {"@type": "Answer", "text": "Follow a timed framework, summarise often and ask where to go deeper."}},
    {"@type": "Question", "name": "Should I propose deep learning models?", "acceptedAnswer": {"@type": "Answer", "text": "Start with a baseline and add complexity only where it adds clear value."}},
    {"@type": "Question", "name": "Will I get LLM system design questions?", "acceptedAnswer": {"@type": "Answer", "text": "Increasingly yes; prepare retrieval, evaluation, safety and cost."}},
    {"@type": "Question", "name": "Can we list ML engineering roles on OnlyAIJobs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; the first vacancy is free via info@onlyaijobs.eu."}}
  ]
}
</script>
