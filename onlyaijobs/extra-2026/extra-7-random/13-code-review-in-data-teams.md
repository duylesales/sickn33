---
Title: "Code Review in Data Teams: A Practical Playbook for Data and AI Leads"
Keywords: code review in data teams, data science code review, reviewing sql and notebooks, analytics code review checklist, data team engineering practices
Buyer Stage: Consideration
Target Persona: C (Hiring manager or recruiter building AI teams)
Content Format: Management Guide
---

# Code Review in Data Teams: A Practical Playbook for Data and AI Leads

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Code Review in Data Teams: A Practical Playbook for Data and AI Leads",
  "description": "A playbook for data and AI leads introducing or improving code review: what makes data code review different, what to review in SQL, notebooks, pipelines and models, review culture, tooling, metrics and how review supports onboarding, quality and retention.",
  "author": {
    "@type": "Organization",
    "name": "OnlyAIJobs",
    "url": "https://onlyaijobs.eu"
  },
  "publisher": {
    "@type": "Organization",
    "name": "OnlyAIJobs",
    "url": "https://onlyaijobs.eu"
  },
  "datePublished": "2028-03-22",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/code-review-in-data-teams"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Code review"
    },
    {
      "@type": "Thing",
      "name": "Data team management"
    },
    {
      "@type": "Thing",
      "name": "Software quality"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Google Engineering Practices: Code Review",
      "url": "https://google.github.io/eng-practices/review/"
    },
    {
      "@type": "CreativeWork",
      "name": "DORA research programme",
      "url": "https://dora.dev/"
    },
    {
      "@type": "CreativeWork",
      "name": "dbt documentation",
      "url": "https://docs.getdbt.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Jupyter",
      "url": "https://jupyter.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "pytest documentation",
      "url": "https://docs.pytest.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "Great Expectations",
      "url": "https://greatexpectations.io/"
    },
    {
      "@type": "CreativeWork",
      "name": "The Turing Way",
      "url": "https://book.the-turing-way.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "Sculley et al. (2015), Hidden Technical Debt in Machine Learning Systems",
      "url": "https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Organization",
      "name": "Google"
    },
    {
      "@type": "Thing",
      "name": "Pull request"
    },
    {
      "@type": "Thing",
      "name": "SQL"
    },
    {
      "@type": "Thing",
      "name": "Jupyter"
    },
    {
      "@type": "Thing",
      "name": "Continuous integration"
    },
    {
      "@type": "Organization",
      "name": "DORA"
    }
  ]
}
</script>

Most software teams take code review for granted. Every change is reviewed by at least one colleague before it is merged, and the practice is part of how engineers learn, share knowledge and keep quality high. Data teams are often different. Analysts write SQL in a business intelligence tool, data scientists keep logic in notebooks on their laptops, and pipelines are changed directly in production. Reviews, if they happen, are informal and inconsistent.

For data and AI leads, introducing effective code review is one of the highest-leverage improvements available. It catches errors before they reach dashboards and models, spreads knowledge across the team, raises everyone's skills and makes the team more attractive to experienced candidates who expect professional practices. This playbook explains what makes code review in data teams different, what to review, how to build a healthy review culture and how to measure whether it works.

## Why Code Review Matters More in Data Teams Than You Think

Google's engineering practices documentation describes the primary purpose of code review as ensuring that the overall health of the codebase improves over time. In data teams, the stakes include not just code health but the correctness of numbers people make decisions on.

Data errors are often silent. A join that duplicates rows, a filter that excludes a segment, or a window function with the wrong partition does not throw an error. It produces a plausible but wrong figure. Once that figure appears in a board report or drives a pricing model, the cost of the error multiplies. Review is one of the few practices that catches logic errors before they have consequences.

Review also addresses a structural risk in data teams: knowledge concentration. When only one person understands a critical pipeline or model, the team is vulnerable to absence, departure and burnout. Review spreads understanding naturally.

Finally, review is a powerful development tool. Junior analysts and data scientists learn faster when experienced colleagues comment on their work, and seniors sharpen their own thinking when they explain choices.

## What Makes Data Code Review Different

Reviewing data code differs from reviewing application code in several ways.

**Correctness depends on data.** Code can look correct and still be wrong because of data characteristics, such as duplicate keys, nulls or late-arriving records. Reviewers need to think about the data, not only the code.

**Methodology matters.** In analytics and data science, reviewers must ask whether the approach answers the question: is this the right metric, the right comparison, the right evaluation? This is closer to peer review in research than to classic code review.

**Mixed artefacts.** Data teams review SQL, Python, notebooks, configuration, dashboards and model documentation. Each needs different attention.

**Results are part of the change.** A pull request that changes a metric definition should show the effect on the numbers, not only the code diff.

The DORA research programme has linked practices such as lightweight change approval and small batch sizes with better delivery outcomes. These principles apply to data teams too: small, frequent, well-reviewed changes are safer than large, infrequent ones.

## What to Review: SQL and Transformations

For SQL and transformation code, reviewers should check:

- **Grain.** What does one row represent? Does the query preserve or change the grain intentionally?
- **Joins.** Are join keys unique where expected? Could the join duplicate or drop rows?
- **Filters.** Do filters match the business definition? Are edge cases such as test accounts, cancelled orders or internal users handled consistently?
- **Nulls.** How are missing values handled in calculations and comparisons?
- **Time.** Are time zones, date boundaries and inclusive or exclusive ranges correct?
- **Performance.** Will the query scan unnecessary data or create expensive shuffles?
- **Tests.** Are there tests for uniqueness, nulls and accepted values? Transformation frameworks such as dbt make these easy to add.
- **Naming and documentation.** Are models and columns named clearly and documented?

A useful reviewer habit is to ask for row counts before and after a change, and for a comparison of key metrics, so the effect is visible.

## What to Review: Notebooks and Analysis

Notebooks are hard to review because diffs are noisy and outputs may not match the code. Teams handle this by clearing outputs before committing, using tools that produce readable diffs, or reviewing a rendered version alongside the code. The Jupyter ecosystem offers several such options.

For analysis, reviewers should focus on:

- **The question.** Is the analysis answering the question stakeholders asked?
- **Data selection.** Is the population appropriate? Are exclusions justified and documented?
- **Methods.** Are statistical methods suitable? Are assumptions checked?
- **Interpretation.** Do conclusions follow from the results? Are uncertainty and limitations stated?
- **Reproducibility.** Can someone else rerun the analysis and get the same results?

## What to Review: Pipelines and Production Code

For pipelines and production code, standard software review criteria apply: readability, structure, error handling, logging, tests and security. Data-specific points include idempotency, so that reruns do not create duplicates; handling of schema changes; data quality checks with tools such as Great Expectations; and monitoring.

Tests written with frameworks such as pytest should accompany changes to transformation logic. Reviewers should check that tests cover edge cases, not only the happy path.

## What to Review: Models

Model changes deserve review of both code and methodology:

- **Data splits.** Is there leakage between training and test sets? Are splits appropriate for time-dependent data?
- **Features.** Could any feature leak information from the future or from the label?
- **Evaluation.** Are metrics appropriate for the business problem? Is performance reported by relevant segments?
- **Baselines.** Is the model compared with a simple baseline and with the current production model?
- **Fairness and risk.** Are there groups for which the model performs worse? Are risks documented?
- **Reproducibility.** Are code, data version and parameters recorded?

Sculley and colleagues' paper on hidden technical debt in ML systems describes many failure modes, such as undeclared consumers and data dependencies, that careful review can catch.

## Building a Healthy Review Culture

Review only works if people trust it. Leads shape that culture more than any tool.

**Set expectations.** Agree that every change to shared code, models and production pipelines is reviewed. Define what counts as shared.

**Keep changes small.** Large pull requests get shallow reviews. Encourage small, focused changes with clear descriptions.

**Respond quickly.** Slow reviews frustrate authors and encourage workarounds. Agree on a target response time, such as within one working day.

**Be kind and specific.** Comments should address the code, not the person. Explain why a change is suggested. Distinguish between required changes and optional suggestions.

**Praise good work.** Positive comments reinforce good practices and make review feel less like an exam.

**Rotate reviewers.** Spreading reviews spreads knowledge and avoids bottlenecks on senior staff.

**Let juniors review.** Juniors learn by reviewing too. Their questions often reveal unclear code.

Google's code review guidance emphasises that reviewers should favour approving changes that improve overall code health, even if they are not perfect. Perfectionism slows teams down without improving outcomes.

## Tooling and Automation

Automate what can be automated so that human reviewers can focus on logic and methodology.

- **Formatters and linters** for Python and SQL remove style debates.
- **Continuous integration** runs tests and checks on every pull request.
- **Data diffs** that compare outputs before and after a change help reviewers see the effect on numbers.
- **Pull request templates** remind authors to describe purpose, testing and impact.
- **Documentation checks** ensure new models and columns are documented.

A pull request template for a data team might ask: What question or problem does this change address? How was it tested? What is the effect on key metrics or row counts? Are there downstream consumers to notify?

## Handling Common Objections

Introducing review in a team that has worked without it often meets resistance.

**"It slows us down."** Small changes with fast reviews add little delay, and catching errors early saves far more time than it costs. Track review turnaround to keep it fast.

**"Nobody else understands my domain."** That is exactly the risk review reduces. Start with pairing on reviews until knowledge spreads.

**"Analysts are not engineers."** Review in analytics focuses on logic and definitions, not software engineering perfection. Tailor expectations.

**"We are too small."** Even a team of two benefits from reviewing each other's critical changes.

## Measuring Whether Review Works

Useful measures include review turnaround time, pull request size, the share of changes reviewed, the number of data incidents caused by unreviewed changes, and team members' perceptions gathered in retrospectives. Avoid measuring the number of comments per reviewer, which encourages nitpicking.

The DORA research programme's focus on delivery speed and stability provides a useful frame: good review should improve stability without significantly harming speed.

## Code Review and Hiring

Review practices also affect hiring. Experienced data scientists and engineers often ask in interviews how the team reviews code. A clear answer signals a professional environment where they will learn and their work will be respected. A vague answer can deter strong candidates.

Review is also a good lens for assessing candidates. Some teams include a review exercise in their hiring process: the candidate reviews a short pull request containing a few deliberate problems, such as a join that duplicates rows or a leaky feature. This tests practical judgement and communication in a realistic setting, and it is often more informative than abstract coding puzzles.

## Onboarding Through Review

For new hires, review is one of the fastest ways to learn a codebase and the team's standards. Some teams assign each new hire a review buddy for their first months. New hires review changes to learn the code, and their own changes receive detailed, educational feedback. This structured approach shortens the time to productivity and helps new hires feel supported.

## Review for Dashboards and Metrics

Dashboards and metric definitions are often changed without review, yet they shape decisions directly. Teams can extend review to these artefacts by storing metric definitions and dashboard configurations as code where tools allow, or by requiring a second person to check changes to key metrics. A simple rule, such as "any change to a board-level metric needs review and a note in the changelog", prevents many surprises.

## References for Leads

Google's engineering practices documentation on code review explains the purpose of review, what to look for, and how to write and respond to comments.

The DORA research programme provides evidence on practices, including change approval and small batches, associated with delivery performance.

The dbt documentation describes tests and documentation for SQL transformations that support review.

The Jupyter project documentation covers tools that make notebooks easier to share and review.

The pytest and Great Expectations documentation cover code tests and data quality tests that reviewers can rely on.

The Turing Way includes guidance on collaborative and reproducible research practices, including review.

Sculley and colleagues' paper on hidden technical debt highlights ML-specific risks that review should address.

## A Starting Plan for Your Team

1. Agree on which artefacts require review.
2. Adopt a pull request template with questions about purpose, testing and impact.
3. Set up formatters, linters and CI tests.
4. Agree on a review response time target.
5. Rotate reviewers and include juniors.
6. Add data diffs or row-count comparisons for transformation changes.
7. Review the process in a retrospective after a month and adjust.

## Writing Good Review Comments

The quality of comments determines whether review helps or harms. Effective comments are specific, explain the reasoning and suggest a way forward. "This join might duplicate rows because customer_id is not unique in the addresses table; could we deduplicate addresses first or join on address_id?" is far more useful than "this looks wrong".

It helps to label the weight of a comment. Many teams use prefixes such as "blocking", "suggestion" or "nit" for minor style points, so authors know what must change before merging and what is optional. Questions are also valuable: "What happens here if the order date is null?" invites the author to think rather than simply complying.

Leads should model good commenting behaviour, because team members copy what they see. A lead who writes harsh or vague comments will create a defensive review culture regardless of what the guidelines say.

## Responding to Review as an Author

Authors also have responsibilities. Good authors make reviewers' work easier: they write a clear description, keep changes small, highlight areas where they are uncertain and include evidence such as test results or metric comparisons. When they receive comments, they respond to each one, either by making the change or by explaining why they disagree. Disagreements that cannot be resolved in comments are best discussed in a short conversation rather than a long thread.

Coaching team members to be good authors, not only good reviewers, often has the larger effect on review speed and quality.

## Review in Regulated Environments

In banks, insurers, healthcare organisations and public bodies, review may be part of formal governance. Model risk management frameworks often require independent validation of models, and changes to regulatory reports may need documented approval. In these environments, code review complements formal validation rather than replacing it. Recording reviews in the version control system provides an audit trail showing who approved what and when.

Leads in regulated sectors should align code review practices with governance requirements early, so that the team does not maintain two parallel processes. When review records can serve as evidence for auditors, compliance becomes a by-product of good engineering rather than an extra burden.

## Review for AI and Language Model Applications

Teams building applications with large language models face new review questions. Prompt templates, retrieval settings and evaluation datasets change system behaviour as much as code does, so they should be versioned and reviewed. Reviewers should ask whether a prompt change was evaluated on a representative test set, whether it introduces risks such as leaking instructions or sensitive data, and whether outputs are validated before reaching users. Treating prompts and evaluations as reviewable artefacts brings the same discipline to AI features that review brings to code.

## The Lead's Own Role

Leads sometimes stop submitting their own work for review, either because they are busy or because nobody feels comfortable challenging them. This sends the wrong signal. Leads who submit their changes for review, accept comments graciously and visibly change their work in response demonstrate that review is about quality rather than hierarchy. It also prevents the lead from becoming a single point of failure for critical code.

## A Short Example of a Review Conversation

Consider a pull request from a junior analyst that changes the definition of "active customer" from a purchase in the last 90 days to a purchase or login in the last 60 days. A good reviewer does not only check the SQL. They ask who requested the change, which dashboards and models use the metric, and what the effect is on the number of active customers. The author adds a comparison showing the new definition reduces the count noticeably, and a note listing the affected reports. The reviewer suggests announcing the change to report owners and adding a changelog entry. The code was fine from the start; the review made the change safe.

## Key Takeaways

- Code review in data teams catches silent data errors, spreads knowledge and accelerates learning.
- Review SQL for grain, joins, filters, nulls and time; analysis for questions, methods and interpretation; models for leakage, evaluation and risk.
- Build a culture of small changes, fast responses and kind, specific comments.
- Automate formatting, tests and data diffs so humans can focus on logic.
- Strong review practices help attract experienced candidates and onboard new hires faster.

## Where to Start

Introduce a pull request template and a review response target this month, and add row-count comparisons to transformation changes.

If you are building or growing a data team, list your AI and data roles where candidates looking for professional practices can find them, and browse the market at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: lead of a small analytics team) Is code review worth it for a team of three?
Yes, at least for shared and critical changes. Even small teams benefit from catching errors early and spreading knowledge.

### (Scenario: lead introducing review) How do I review notebooks effectively?
Clear outputs before committing or use tools that produce readable diffs, and review a rendered version alongside the code with a focus on question, method and interpretation.

### (Scenario: manager worried about speed) Will code review slow my team down?
Not if changes are small and reviews are fast. Track turnaround time and keep pull requests focused.

### (Scenario: lead reviewing ML work) What should reviewers check in a model change?
Data splits and leakage, feature validity, evaluation metrics, baselines, performance by segment, fairness risks and reproducibility.

### (Scenario: hiring manager) Can code review be used in hiring?
Yes. A short review exercise with a few deliberate problems tests practical judgement and communication in a realistic way.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is code review worth it for a team of three?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, at least for shared and critical changes. Even small teams benefit from catching errors early and spreading knowledge."
      }
    },
    {
      "@type": "Question",
      "name": "How do I review notebooks effectively?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Clear outputs before committing or use tools that produce readable diffs, and review a rendered version alongside the code with a focus on question, method and interpretation."
      }
    },
    {
      "@type": "Question",
      "name": "Will code review slow my team down?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Not if changes are small and reviews are fast. Track turnaround time and keep pull requests focused."
      }
    },
    {
      "@type": "Question",
      "name": "What should reviewers check in a model change?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Data splits and leakage, feature validity, evaluation metrics, baselines, performance by segment, fairness risks and reproducibility."
      }
    },
    {
      "@type": "Question",
      "name": "Can code review be used in hiring?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. A short review exercise with a few deliberate problems tests practical judgement and communication in a realistic way."
      }
    }
  ]
}
</script>
