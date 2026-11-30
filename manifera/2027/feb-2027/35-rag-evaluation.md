---
title: "RAG Evaluation: Measuring Retrieval-Augmented Generation Quality Before Your AI Assistant Goes Live"
keywords: "rag evaluation, retrieval augmented generation testing, llm evaluation metrics, rag accuracy measurement, ai assistant quality assurance"
buyer_stage: "Consideration"
target_persona: "Head of AI / Product Owner"
---

# RAG Evaluation: Measuring Retrieval-Augmented Generation Quality Before Your AI Assistant Goes Live

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "RAG Evaluation: Measuring Retrieval-Augmented Generation Quality Before Your AI Assistant Goes Live",
  "description": "A practical guide to evaluating retrieval-augmented generation (RAG) systems: why demos mislead, the components to evaluate, building a test set, retrieval metrics, generation metrics such as faithfulness and answer relevance, LLM-as-judge and human review, evaluation frameworks, regression testing in CI, production monitoring, permissions and safety, and a launch readiness checklist.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-17",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/rag-evaluation"},
  "about": [{"@type": "Thing", "name": "Retrieval-augmented generation"}, {"@type": "Thing", "name": "LLM evaluation"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Lewis et al.: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", "url": "https://arxiv.org/abs/2005.11401"},
    {"@type": "CreativeWork", "name": "Es et al.: RAGAS: Automated Evaluation of Retrieval Augmented Generation", "url": "https://arxiv.org/abs/2309.15217"},
    {"@type": "CreativeWork", "name": "Ragas documentation", "url": "https://docs.ragas.io/"},
    {"@type": "CreativeWork", "name": "Liu et al.: Lost in the Middle", "url": "https://arxiv.org/abs/2307.03172"},
    {"@type": "CreativeWork", "name": "OWASP Top 10 for LLM Applications", "url": "https://genai.owasp.org/llm-top-10/"},
    {"@type": "CreativeWork", "name": "NIST AI Risk Management Framework", "url": "https://www.nist.gov/itl/ai-risk-management-framework"}
  ]
}
</script>

The demo went perfectly. The internal knowledge assistant answered ten carefully chosen questions about the employee handbook, the leave policy and the expense rules, citing the right documents each time. Management approved the rollout. In the first week, an employee asked how many days of parental leave applied to part-time staff and received a confident answer based on last year's policy. Another asked about travel expenses abroad and got a mixture of two different country policies. Nobody noticed until a manager forwarded one of the answers to HR.

Retrieval-augmented generation, or RAG, combines a search step that retrieves relevant documents with a language model that writes an answer based on them. The approach was described in an influential 2020 research paper by Lewis and colleagues, and it has since become the default architecture for company knowledge assistants, customer support bots and document question-answering. RAG systems are easy to demo and hard to get right at scale. The difference between a convincing demo and a reliable product is evaluation: measuring, systematically and repeatedly, whether the system retrieves the right information and answers faithfully. This guide explains how.

## Key Takeaways

- **Demos select questions that work.** Evaluation measures performance on the questions users will actually ask.
- **Evaluate retrieval and generation separately**: a wrong answer may come from missing documents, poor ranking or the model ignoring the context.
- **Build a test set** of realistic questions with expected answers and source documents, including hard and unanswerable cases.
- **Key generation metrics** include faithfulness to sources, answer relevance and correctness; retrieval metrics include recall and precision of relevant passages.
- **Combine automated scoring, LLM-as-judge and human review**, each calibrated against the others.
- **Run evaluations on every change** to prompts, models, chunking or data, and monitor in production.

## Why RAG Systems Fail

Failure modes appear at every stage:

| Stage | Failure mode | Example |
| --- | --- | --- |
| Data | Outdated, duplicate or conflicting documents | Old and new policy both indexed |
| Chunking | Relevant information split across chunks or mixed with unrelated text | A table separated from its header |
| Retrieval | Relevant passages not found or ranked low | Synonyms or abbreviations not matched |
| Context assembly | Too much or irrelevant context | Key passage buried among others |
| Generation | Answer not supported by context, or ignoring it | Model fills gaps with plausible guesses |
| Permissions | User receives information they may not see | HR documents in general assistant |
| Refusal | System answers when it should say it does not know | Question outside the knowledge base |

Research such as the "Lost in the Middle" study by Liu and colleagues has shown that language models may use information less effectively when it appears in the middle of long contexts, which makes retrieval quality and context ordering important.

## The Components to Evaluate

A RAG pipeline typically includes:

1. **Ingestion**: loading documents, cleaning, chunking and embedding.
2. **Indexing**: storing chunks in a vector index, a keyword index or both.
3. **Query processing**: rewriting or expanding the user's question.
4. **Retrieval**: finding candidate passages.
5. **Re-ranking**: ordering candidates by relevance.
6. **Prompt construction**: combining instructions, context and question.
7. **Generation**: the model writes the answer, ideally with citations.
8. **Post-processing**: formatting, citation checks, safety filters.

Evaluating the end-to-end answer is essential, but component-level evaluation tells you where to improve.

## Building a Test Set

The test set is the foundation. Build it with care:

- **Collect real questions** from users, support tickets, search logs or interviews with domain experts.
- **Define expected answers** and the source documents or passages that support them, validated by subject matter experts.
- **Cover question types**: factual lookups, comparisons, procedural questions, questions requiring multiple documents, numerical questions from tables.
- **Include hard cases**: ambiguous questions, questions with outdated information in the corpus, questions using jargon or abbreviations.
- **Include unanswerable questions**, where the correct behaviour is to say the information is not available.
- **Include permission-sensitive questions**, to check that users only receive what they are allowed to see.
- **Version the test set** and expand it as new failure cases appear.

A test set of a few hundred well-chosen questions is far more valuable than thousands of synthetic ones. Synthetic generation can help create variations, but expert validation remains essential.

## Retrieval Metrics

Retrieval evaluation asks: did the system find the passages needed to answer?

- **Recall at k**: the share of relevant passages found among the top k results.
- **Precision at k**: the share of retrieved passages that are relevant.
- **Mean reciprocal rank**: how high the first relevant passage appears.
- **Context recall and context precision** as defined in RAG evaluation frameworks, which compare retrieved context with reference answers.

Low recall means the answer cannot be correct regardless of the model. Low precision means the model receives noise, increasing the chance of confusion. Experiment with chunk sizes, hybrid search combining keywords and embeddings, query rewriting and re-ranking, measuring each change against the test set.

## Generation Metrics

Generation evaluation asks: given the context, is the answer good?

- **Faithfulness or groundedness**: are the claims in the answer supported by the retrieved context? This is the most important metric for trust.
- **Answer relevance**: does the answer address the question?
- **Answer correctness**: does the answer match the expected answer?
- **Citation accuracy**: do the cited sources actually support the statements?
- **Refusal accuracy**: does the system decline appropriately for unanswerable questions?
- **Completeness and conciseness**, judged against expectations for the use case.

The RAGAS paper by Es and colleagues introduced reference-free metrics for faithfulness, answer relevance and context relevance, and the Ragas open-source library implements these and related metrics.

## LLM-as-Judge and Human Review

Many metrics use a language model to judge outputs, for example to decide whether each claim in an answer is supported by the context. This scales evaluation, but judges can be biased or inconsistent. Good practice:

- **Calibrate judges against human labels** on a sample, measuring agreement.
- **Use clear, specific rubrics** for the judge.
- **Use a strong model as judge**, and avoid judging with the same model and prompt that generated the answer where possible.
- **Review disagreements** and edge cases manually.
- **Keep humans in the loop** for high-stakes domains such as legal, medical or financial content.

Human review by domain experts remains the gold standard, used for calibration, for difficult cases and for periodic audits.

## Evaluation Frameworks and Tooling

Several open-source and commercial tools support RAG evaluation, from libraries such as Ragas to observability and evaluation platforms that trace requests, store test sets and compare runs. Model providers also publish guidance on building evaluations for language model applications. Choose tooling that:

- **Integrates with your pipeline** and stores results over time.
- **Supports custom metrics** for your domain.
- **Traces individual requests**, showing retrieved context and outputs.
- **Compares versions** of prompts, models and retrieval settings.

## A Worked Example: Fixing the HR Assistant

Return to the HR assistant from the introduction. An evaluation would start by turning the reported failures into test cases: parental leave for part-time staff, travel expenses in different countries, and similar questions for other policies. Running the test set reveals the pattern. Retrieval recall is reasonable, but both the current and the previous leave policy are retrieved, because both are indexed without validity dates, and the model blends them. For travel expenses, chunks from the Dutch and German policy documents look almost identical, and the retriever cannot tell them apart without country metadata.

The fixes follow from the diagnosis. Outdated policies are removed from the index or marked with validity dates that retrieval filters on. Documents receive metadata for country, department and audience, and the assistant asks a clarifying question when the user's country is unknown. The prompt instructs the model to state which policy version and country it relies on. Faithfulness and correctness scores on the expanded test set rise, and the regression suite now includes these cases, so the same failure cannot return unnoticed after the next content update.

## Multi-Turn Conversations

Many assistants support follow-up questions: "And what about part-time staff?" after a question about leave. Multi-turn behaviour introduces new failure modes. The system must rewrite follow-up questions into standalone queries for retrieval, keep track of what was already discussed, avoid repeating outdated context and handle topic changes. Evaluate with conversation scripts rather than single questions: sequences of two to five turns with expected answers at each step. Check particularly whether the assistant carries assumptions from earlier turns into later answers where they no longer apply.

## Multilingual Content

European organisations often have documents in several languages, and users ask questions in their own. A Dutch employee may ask in Dutch about a policy written in English, or the knowledge base may contain both language versions of the same document. Test sets should include questions in each relevant language, cross-language cases and checks that answers appear in the user's language with correct terminology. Embedding models and re-rankers vary in multilingual quality, so measure retrieval recall per language rather than assuming one score applies to all.

## Experimenting With Retrieval Settings

Chunk size, overlap, embedding model, hybrid search weighting, number of retrieved passages and re-ranking all influence results, and the best settings depend on your documents. Treat them as experiments: change one parameter at a time, run the test set and compare retrieval and generation metrics. Structured documents such as policies and manuals often benefit from chunking by section with headings preserved, while tables may need special handling so rows keep their column labels. Keep a log of experiments and results, so future changes start from evidence rather than intuition.

## Balancing Quality, Cost and Latency

Better answers often cost more: larger models, more retrieved passages, re-ranking and verification steps all add latency and tokens. Evaluation should report cost and response time alongside quality metrics, so trade-offs are explicit. For many internal assistants, a mid-sized model with good retrieval outperforms a larger model with poor retrieval, at a fraction of the cost. Decide target response times and budgets per request with stakeholders, and optimise within those limits. Evaluation itself also costs money when LLM judges score hundreds of answers on every change, so run a fast core suite on each commit and the full, more expensive suite nightly or before releases. Caching judge results for unchanged question and answer pairs keeps the cost of continuous evaluation predictable.

## Regression Testing in CI

RAG systems change constantly: new documents, prompt tweaks, model upgrades, chunking experiments. Each change can improve some answers and break others. Treat evaluation like automated testing:

- **Run a core evaluation suite** on every significant change.
- **Define thresholds** for key metrics, such as minimum faithfulness and refusal accuracy.
- **Block releases** that degrade metrics beyond tolerance.
- **Track metrics over time** in dashboards.
- **Run the full suite** before model upgrades, which can change behaviour significantly.

## Monitoring in Production

Offline evaluation does not capture everything. In production:

- **Collect user feedback**, such as thumbs up or down with optional comments.
- **Sample conversations** for review, with privacy safeguards.
- **Monitor retrieval statistics**: queries with no relevant results, frequently retrieved outdated documents.
- **Run online faithfulness checks** on a sample of answers.
- **Track latency and cost** per request.
- **Detect drift** when new types of questions appear.

Feed production failures back into the test set. Over time, the test set becomes a precise reflection of real usage.

## Data Quality and Governance

Many RAG problems are data problems:

- **Remove outdated and duplicate documents**, or mark versions clearly with dates.
- **Assign document owners** responsible for accuracy.
- **Preserve structure**: headings, tables and lists help chunking and retrieval.
- **Add metadata**: document type, validity dates, department, audience.
- **Synchronise with source systems**, so changes appear promptly.

An assistant is only as reliable as the knowledge base behind it.

## Permissions and Safety

Security and safety must be part of evaluation:

- **Permission-aware retrieval**: filter by the user's access rights before passages reach the model.
- **Prompt injection resistance**: documents or user inputs may contain instructions that attempt to override the system. The OWASP Top 10 for LLM Applications describes this and related risks.
- **Sensitive data handling**: avoid exposing personal data in answers unnecessarily.
- **Harmful or off-topic requests**: test refusal behaviour.

Include adversarial cases in the test set and run them regularly.

## Roles and Ownership

Evaluation needs owners. Domain experts, such as HR specialists, support leads or legal counsel, validate test questions and expected answers and review difficult cases. AI engineers maintain the pipeline, metrics and regression suite. Content owners keep documents accurate and current. A product owner decides on thresholds, scope and trade-offs between quality, cost and speed. Without this structure, evaluation tends to stop after launch, and quality slowly erodes as documents and models change. Make the responsibilities explicit in the project charter and in the support agreement with any external partner, including who approves changes to the test set and the thresholds. A short monthly review of metrics, feedback and failure cases with these roles keeps the assistant improving.

## Communicating Limitations to Users

Even a well-evaluated assistant makes mistakes. Tell users what the assistant covers, that answers include sources they can check and how to report a wrong answer. Showing citations prominently encourages verification for important decisions, and a clear feedback button turns users into contributors to the test set. For high-stakes domains, state explicitly when users should consult a human expert. Transparency about limitations builds more trust than overconfident claims, and the EU AI Act's transparency rules for certain AI systems point in the same direction.

## Launch Readiness Checklist

Before going live, confirm:

- A validated test set covering realistic, hard and unanswerable questions.
- Retrieval recall and generation faithfulness above agreed thresholds.
- Refusal behaviour appropriate for out-of-scope questions.
- Permission-aware retrieval tested with different user roles.
- Prompt injection and safety tests passed.
- Monitoring, feedback collection and review processes in place.
- Clear communication to users about the assistant's scope and limitations.
- An owner for ongoing evaluation and knowledge base quality.

Frameworks such as the NIST AI Risk Management Framework encourage this kind of systematic measurement and governance throughout the lifecycle of AI systems.

## Common Mistakes

- Evaluating only with hand-picked demo questions.
- Measuring only end-to-end answers, without retrieval metrics.
- Trusting LLM judges without calibration.
- Ignoring unanswerable questions, so the system invents answers.
- Indexing all documents without cleaning outdated versions.
- No regression testing when prompts or models change.
- Testing only in English when users ask questions in Dutch, German or French.
- Evaluating single questions while users mostly hold multi-turn conversations.
- Treating evaluation as a launch gate rather than a continuous practice with clear owners.

A RAG assistant earns trust one correct, well-sourced answer at a time, and loses it with a single confident mistake. Systematic evaluation is how you know which of those your users are experiencing, and how you make the first far more common than the second.

## How Manifera Builds Reliable RAG Systems

Manifera builds retrieval-augmented generation systems for company knowledge, customer support and document-heavy processes, with evaluation designed in from the start: expert-validated test sets, retrieval and generation metrics, calibrated LLM judges, regression suites in CI and production monitoring. We pay equal attention to data quality and permission-aware retrieval. Our AI engineers in Ho Chi Minh City build and evaluate the pipelines, and our Amsterdam office at Herengracht 420 works with your domain experts and governance teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product owner preparing a launch) How many test questions do we need to evaluate our assistant?

A few hundred realistic, expert-validated questions covering common, hard, multi-document and unanswerable cases usually provide a solid basis. Expand the set continuously with failures from production.

### (Scenario: Head of AI choosing metrics) Which metric matters most?

Faithfulness, whether answers are supported by retrieved sources, is the most important for trust. Combine it with retrieval recall, answer relevance and refusal accuracy.

### (Scenario: Data scientist) Can we rely on an LLM to judge answers?

Yes, at scale, if you calibrate the judge against human labels, use clear rubrics and review disagreements. Keep human experts in the loop for high-stakes content.

### (Scenario: IT manager worried about access) How do we stop the assistant from revealing documents users should not see?

Apply permission filters during retrieval, before content reaches the model, and include permission-sensitive questions in your test set.

### (Scenario: Marketing manager planning a public chatbot) How do we keep a public AI assistant on-message?

Evaluate it against brand-relevant and off-topic questions, test refusal and safety behaviour and monitor conversations. CEO Herre Roelevink notes that accurate, well-structured public content is the foundation for both your own assistant and the external AI search engines that answer questions about your company.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product owner preparing a launch) How many test questions do we need to evaluate our assistant?", "acceptedAnswer": {"@type": "Answer", "text": "A few hundred realistic, expert-validated questions, expanded with production failures."}},
    {"@type": "Question", "name": "(Scenario: Head of AI choosing metrics) Which metric matters most?", "acceptedAnswer": {"@type": "Answer", "text": "Faithfulness, combined with retrieval recall, relevance and refusal accuracy."}},
    {"@type": "Question", "name": "(Scenario: Data scientist) Can we rely on an LLM to judge answers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with calibration against human labels and clear rubrics."}},
    {"@type": "Question", "name": "(Scenario: IT manager worried about access) How do we stop the assistant from revealing documents users should not see?", "acceptedAnswer": {"@type": "Answer", "text": "Filter by permissions during retrieval and test with permission-sensitive questions."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager planning a public chatbot) How do we keep a public AI assistant on-message?", "acceptedAnswer": {"@type": "Answer", "text": "Evaluate brand and off-topic questions, test safety and monitor conversations."}}
  ]
}
</script>
