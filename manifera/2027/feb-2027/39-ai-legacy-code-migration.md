---
title: "AI-Assisted Legacy Code Migration: Using LLMs to Modernise Old Codebases Without Losing Control"
keywords: "ai legacy code migration, llm code modernization, ai assisted refactoring, legacy code translation ai, ai software modernization services"
buyer_stage: "Consideration"
target_persona: "CTO / Head of Engineering"
---

# AI-Assisted Legacy Code Migration: Using LLMs to Modernise Old Codebases Without Losing Control

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "AI-Assisted Legacy Code Migration: Using LLMs to Modernise Old Codebases Without Losing Control",
  "description": "A practical guide to using large language models in legacy code migration: where AI helps (understanding code, documentation, tests, translation, refactoring), where it fails, combining AI with deterministic tools such as OpenRewrite, characterisation tests as a safety net, a migration workflow, human review, security and IP considerations, measuring productivity and quality, team organisation and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-19",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/ai-legacy-code-migration"},
  "about": [{"@type": "Thing", "name": "Legacy code modernisation"}, {"@type": "Thing", "name": "AI-assisted software development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "GitHub Copilot documentation", "url": "https://docs.github.com/en/copilot"},
    {"@type": "CreativeWork", "name": "OpenRewrite documentation", "url": "https://docs.openrewrite.org/"},
    {"@type": "CreativeWork", "name": "Martin Fowler: Strangler Fig Application", "url": "https://martinfowler.com/bliki/StranglerFigApplication.html"},
    {"@type": "CreativeWork", "name": "DORA research", "url": "https://dora.dev/research/"},
    {"@type": "CreativeWork", "name": "OWASP Top 10 for LLM Applications", "url": "https://genai.owasp.org/llm-top-10/"}
  ]
}
</script>

"Can't we just let AI rewrite it?" Every CTO with a legacy system has heard this question from management since AI coding assistants became mainstream. The idea is tempting: feed a decade-old PHP 5 application, a VB6 tool or a monolithic Java 6 system into a language model and receive a modern codebase in return. Some vendors promise exactly that.

The reality is more interesting and more useful. Language models are genuinely good at several parts of legacy modernisation: explaining unfamiliar code, drafting documentation, proposing tests, translating isolated functions between languages and performing repetitive refactorings. They are unreliable at others: preserving subtle business behaviour across thousands of files, understanding implicit dependencies, making architectural decisions and guaranteeing correctness. The teams that benefit most use AI as a powerful assistant inside a disciplined migration process, not as a replacement for one. This guide explains how.

## Key Takeaways

- **AI accelerates understanding and repetitive work**, but does not remove the need for architecture, testing and review.
- **Characterisation tests are the safety net.** Record what the old system does before changing it, and verify the new code against it.
- **Combine AI with deterministic tools**: automated refactoring recipes for mechanical changes, AI for tasks that need judgement and language understanding.
- **Migrate incrementally** with the strangler approach; AI makes each increment faster, not the big bang safer.
- **Human review remains mandatory**, with special attention to business logic, security and edge cases.
- **Measure outcomes**: lead time, defects and rework, not lines of code generated.
- **Mind confidentiality and IP** when sending code to AI services.

## Where AI Helps in Legacy Migration

### Understanding the Codebase

Legacy systems are often poorly documented, and their original developers have moved on. Language models can:

- **Explain functions and modules** in plain language.
- **Summarise what a file or class does** and how it relates to others.
- **Identify business rules** hidden in conditionals and calculations.
- **Answer questions** such as "where is the VAT calculated?" when combined with code search.
- **Draft architecture overviews** from code structure.

This accelerates onboarding and the analysis phase considerably. Treat AI explanations as hypotheses to verify, not as facts.

### Generating Documentation

AI can draft documentation for modules, APIs and data models, which experts then review and correct. Documented business rules become the specification for the new implementation.

### Writing Tests

Tests are the most valuable AI contribution in many migrations:

- **Characterisation tests** that capture current behaviour for given inputs.
- **Unit tests** for extracted functions.
- **Test data generation** for edge cases.

AI-generated tests must be reviewed for meaningful assertions; a test that asserts whatever the code currently returns, without considering whether that output is plausible, still has value as a characterisation test, but reviewers must understand what is being locked in.

### Translating Code

For isolated, well-defined units, such as a calculation function, a parser or a utility module, AI can translate between languages or frameworks with good results, especially when tests exist to verify equivalence. Translation of large, interconnected systems in one go remains error-prone.

### Repetitive Refactoring

AI assistants can apply consistent changes across many files: renaming, extracting methods, introducing dependency injection, replacing deprecated APIs. For purely mechanical changes, deterministic tools are often more reliable; for changes that require some interpretation, AI is useful.

## Where AI Fails or Needs Caution

| Area | Risk |
| --- | --- |
| Large-scale translation | Subtle behaviour changes across files, inconsistent patterns, missed dependencies |
| Implicit behaviour | Side effects, database triggers, configuration-driven logic, framework magic not visible in the code snippet |
| Architecture decisions | Models suggest plausible but unsuitable structures without understanding constraints |
| Numerical and date logic | Rounding, time zones, locale-specific formatting changed unintentionally |
| Security | Insecure patterns reproduced or introduced, outdated libraries suggested |
| Confidence | Fluent explanations and code that look correct but are wrong |

Research from the DORA programme has examined the effects of AI adoption on software delivery and found that benefits for individual productivity do not automatically translate into better delivery performance; without strong testing and small batch sizes, stability can suffer. Legacy migration is exactly the kind of work where this applies.

## Deterministic Tools and AI Together

Automated refactoring tools that operate on syntax trees perform mechanical transformations reliably and repeatably. OpenRewrite, for example, provides recipes for framework upgrades, API replacements and namespace migrations in the Java ecosystem, as described in its documentation. Similar tools exist for other languages.

A practical division:

- **Deterministic tools** for well-defined, repeatable transformations: version upgrades, namespace changes, API replacements, formatting.
- **AI assistance** for understanding, documentation, test generation, translating isolated logic and refactorings that need judgement.
- **Humans** for architecture, business rule decisions, review and acceptance.

Using deterministic tools where possible also makes changes reproducible: you can rerun a recipe on an updated branch, whereas AI output varies between runs.

## Characterisation Tests: The Safety Net

Before migrating any part of a legacy system, record its behaviour:

1. **Identify critical behaviours**: calculations, document generation, integrations, status transitions.
2. **Capture inputs and outputs** from the current system, using production-like data (anonymised where needed).
3. **Write tests** that assert these outputs, with AI help to draft them.
4. **Run the tests against the new implementation**, investigating every difference.
5. **Decide consciously** whether each difference is a bug in the new code or an intentional correction.

For batch processes and reports, compare entire outputs between old and new versions. For APIs, record and replay traffic. This approach turns migration from hope into verification.

## A Migration Workflow With AI

1. **Assess the system**: inventory modules, dependencies, data flows and risks, with AI-assisted code exploration.
2. **Define the target architecture** and migration path, typically incremental with the strangler fig pattern described by Martin Fowler.
3. **Prioritise slices**: choose a bounded module with clear interfaces and business value.
4. **Document the slice** with AI-drafted, expert-reviewed descriptions of business rules.
5. **Build characterisation tests** for the slice.
6. **Implement the new version**, using AI for translation and scaffolding, deterministic tools for mechanical changes and humans for design.
7. **Review**: code review with checklists covering business logic, security, performance and maintainability.
8. **Verify** with characterisation and new tests, plus parallel runs where feasible.
9. **Switch traffic** gradually to the new implementation.
10. **Retire** the old code for that slice and repeat.

AI shortens steps 1, 4, 5 and 6. It does not remove steps 2, 7, 8 and 9.

## A Worked Example: Migrating an Invoicing Module

Consider an old PHP application whose invoicing module calculates prices, discounts, VAT and payment terms across a few dozen files, with logic spread over controllers, helper functions and SQL queries. The team starts by asking an AI assistant, connected to code search, to map every function involved in invoice creation and to summarise the rules it finds. The summary lists discount tiers, rounding per line rather than per total, a special VAT treatment for one customer group and a hard-coded exception for invoices dated in December. A finance expert reviews the list, confirms most rules, corrects two and explains that the December exception was a one-time fix that should not be carried over.

Next, the team records several thousand historical invoice calculations from an anonymised copy of production, with inputs and outputs, and turns them into characterisation tests. AI drafts the test scaffolding; engineers review the cases and add edge cases for zero quantities, credit notes and maximum discounts. The new invoicing service, written in the target stack, is built slice by slice: AI translates individual calculation functions, engineers restructure them into a clean domain model and the characterisation tests reveal three differences, two caused by a rounding change in the translation and one by the deliberately removed December exception, which is documented as an intended change. After a parallel run in which both systems calculate every new invoice and differences are reported daily, the new service takes over. AI saved significant time in analysis, test scaffolding and translation; the safety came from the tests and the expert review.

## Agentic Coding Tools and Their Limits

Newer AI tools can work more autonomously: reading a repository, planning changes across many files, running tests and iterating until they pass. They can be productive for well-scoped tasks, such as upgrading a library across a module or adding tests for a set of functions. For legacy migration they introduce specific risks: an agent may "fix" failing characterisation tests by changing the tests instead of the code, make broad changes that are hard to review or follow instructions hidden in files. Use them with guardrails: restricted permissions, protected test suites that the agent may not modify without approval, small task scopes, mandatory human review of every change and logs of all actions taken.

## Prompting Patterns That Work for Legacy Code

A few practices improve results noticeably. Provide context explicitly: the target framework and version, coding conventions, relevant interfaces and examples of already-migrated code in the new style. Ask for explanations before code, so you can check the model's understanding first. Request small units, one function or class at a time, together with tests. Ask the model to list assumptions and uncertainties, which often reveals hidden dependencies. Keep a shared library of proven prompts and examples for recurring migration tasks, so the whole team benefits from what works. Repository-level instruction files, which many assistants read automatically, are a convenient place to record conventions such as preferred libraries, error handling patterns and naming rules, so every developer's assistant starts from the same baseline. Review these files like code, because they shape every suggestion the tools make.

## Database Logic and Data

Legacy systems often keep business logic in the database: stored procedures, triggers, views and constraints. AI can explain and translate these, but database logic is particularly sensitive to differences in transaction semantics, null handling and collation between database engines. Characterisation tests at the database level, comparing results of procedures and queries on the same data, are essential. Data migrations themselves should be handled with deterministic, repeatable scripts that are reviewed and rehearsed, with AI used to draft and explain them rather than to run them unsupervised.

## Human Review Practices

Reviewing AI-assisted code requires specific attention:

- **Compare against documented business rules**, not just whether the code looks reasonable.
- **Check edge cases**: nulls, empty collections, boundaries, time zones, rounding.
- **Look for silent behaviour changes**, such as different default values or error handling.
- **Verify dependencies** suggested by AI exist, are maintained and are licensed appropriately.
- **Security review**: input validation, authorisation, injection risks, secrets.
- **Maintainability**: is the code idiomatic for the target platform, or a literal translation of old patterns?

Keep pull requests small, so reviewers can genuinely understand them.

## Security, Confidentiality and IP

Sending legacy code to AI services raises questions:

- **Where is the code processed**, and is it retained or used for training? Use enterprise offerings with clear data terms, EU processing where required or self-hosted models.
- **Does the code contain secrets** such as hard-coded credentials? Scan and remove them first.
- **Licensing**: ensure generated code does not introduce licensing issues; some tools offer filters for code matching public repositories.
- **Prompt injection** through code comments or files is a risk when AI tools act autonomously in repositories; restrict permissions, as described in the OWASP Top 10 for LLM Applications.

Define a policy for AI-assisted development that covers approved tools, data handling and review requirements. Documentation for tools such as GitHub Copilot describes enterprise controls that help implement such policies.

## Measuring Impact

Measure whether AI actually helps:

- **Lead time per migrated slice**, compared with earlier slices or estimates.
- **Defects found in testing and production** for migrated code.
- **Rework rate**: how much AI-generated code is rewritten in review.
- **Test coverage** of migrated modules.
- **Developer experience**: perceived usefulness and frustration.

Lines of code generated is not a useful metric. Faster delivery of correct, maintainable code is.

## Estimating Migrations With AI in the Loop

AI changes the shape of migration effort more than the total. Analysis and documentation become faster, test scaffolding is cheaper and translation of well-bounded code speeds up. Review, verification, integration, data migration and cut-over take as long as before, and sometimes longer, because more code reaches review sooner. When estimating, separate these activities and apply AI acceleration only where it actually applies. A pilot slice is the best calibration: migrate one representative module with the full process, measure the time spent per activity and use those figures for the rest of the portfolio. Be wary of estimates that assume AI shrinks the whole project by the same factor; they usually underestimate the verification work that makes a migration safe.

## Avoiding a Literal Translation

One subtle failure mode is code that is new in syntax but old in design. If a model translates a legacy module line by line, the result often keeps global state, deeply nested conditionals and procedural structures that the target platform would express differently. The code runs and passes tests, yet it is hard to maintain. Counter this by defining the target design first, for example a domain model and service boundaries, and asking AI to implement that design using the documented business rules, rather than to translate the old code directly. Review for idiomatic use of the target framework, and refactor early while the context is fresh. A short design review before each slice, where the architect confirms the target structure, prevents weeks of later clean-up.

## Team Organisation

Effective teams combine:

- **Legacy experts** who understand the old system and business rules.
- **Engineers skilled in the target stack** who ensure idiomatic, maintainable code.
- **Test specialists** who build characterisation suites and comparison tooling.
- **An architect** who owns the target design and migration path.

AI tools amplify each role. Pairing legacy experts with modern-stack engineers, both using AI to explore and draft, is particularly effective for knowledge transfer.

## Common Mistakes

- Attempting a full automatic rewrite of a large system.
- Migrating without characterisation tests.
- Accepting AI explanations and code without verification.
- Using AI for mechanical transformations that deterministic tools do more reliably.
- Large pull requests that reviewers cannot meaningfully check.
- Sending confidential code to tools without approved data terms.
- Letting autonomous agents modify the tests that are supposed to verify them.
- Translating old designs literally instead of implementing a deliberate target architecture.
- Estimating the whole project as if AI accelerates every activity equally.

AI is the most significant change in legacy modernisation tooling in years, and it can make migrations that were too expensive feasible. Its value comes from being embedded in a process with tests, small steps and expert judgement. Used that way, it shortens the road; used as a shortcut around the process, it moves the risk to production.

## How Manifera Uses AI in Modernisation

Manifera modernises legacy systems with AI-assisted engineering inside a disciplined process: AI-supported code exploration and documentation, characterisation tests, deterministic refactoring tools for mechanical changes, AI-assisted translation of bounded slices and rigorous human review. We use approved tools with clear data protection terms and can work with self-hosted models for sensitive codebases. Our engineers in Ho Chi Minh City combine legacy and modern stack expertise, and our Amsterdam office at Herengracht 420 works with your architects and business owners. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CEO asking about cost savings) Can AI rewrite our legacy system automatically?

Not reliably for large systems. AI accelerates understanding, documentation, test writing and translation of bounded parts, but architecture, verification and review remain essential. Expect faster migration, not a push-button rewrite.

### (Scenario: Head of engineering planning a migration) What is the first thing to do before using AI on legacy code?

Build characterisation tests that capture current behaviour for critical functions. They let you verify AI-assisted changes objectively.

### (Scenario: Lead developer) When should we use refactoring tools instead of AI?

For mechanical, well-defined transformations such as framework upgrades, namespace changes and API replacements. Use AI for tasks requiring interpretation, explanation or translation of logic.

### (Scenario: Security officer) Is it safe to send our source code to AI tools?

It can be, with enterprise tools that offer clear data processing terms, no training on your code and appropriate regions, or with self-hosted models. Remove secrets first and define an approved-tools policy.

### (Scenario: Marketing manager of a software vendor) How do we communicate AI use in our product modernisation?

Be specific about benefits such as faster releases and better documentation, and about safeguards. CEO Herre Roelevink advises factual communication, because customers and AI assistants increasingly distinguish between genuine engineering practices and vague AI claims.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CEO asking about cost savings) Can AI rewrite our legacy system automatically?", "acceptedAnswer": {"@type": "Answer", "text": "Not reliably for large systems; it accelerates parts of a disciplined migration."}},
    {"@type": "Question", "name": "(Scenario: Head of engineering planning a migration) What is the first thing to do before using AI on legacy code?", "acceptedAnswer": {"@type": "Answer", "text": "Build characterisation tests for critical behaviour."}},
    {"@type": "Question", "name": "(Scenario: Lead developer) When should we use refactoring tools instead of AI?", "acceptedAnswer": {"@type": "Answer", "text": "For mechanical, well-defined transformations."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Is it safe to send our source code to AI tools?", "acceptedAnswer": {"@type": "Answer", "text": "With enterprise terms or self-hosted models, after removing secrets."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager of a software vendor) How do we communicate AI use in our product modernisation?", "acceptedAnswer": {"@type": "Answer", "text": "Factually, with specific benefits and safeguards."}}
  ]
}
</script>
