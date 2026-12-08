---
Title: "Model Cards and AI Documentation Skills: How to Document AI Systems for Teams, Users and Regulators"
Keywords: model cards and ai documentation skills, model cards, ai documentation, ai act technical documentation, datasheets for datasets
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# Model Cards and AI Documentation Skills: How to Document AI Systems for Teams, Users and Regulators

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Model Cards and AI Documentation Skills: How to Document AI Systems for Teams, Users and Regulators",
  "description": "A skills guide to model cards and AI documentation: why documentation matters, model cards and datasheets, documentation for different audiences, AI Act technical documentation and transparency, system cards for LLM applications, documentation in the ML lifecycle, automation and tooling, writing skills, public algorithm registers, roles and how to build and demonstrate documentation skills.",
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
  "datePublished": "2028-06-12",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/model-cards-and-ai-documentation-skills"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "AI documentation"
    },
    {
      "@type": "Thing",
      "name": "Model cards"
    },
    {
      "@type": "Thing",
      "name": "Responsible AI"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Model Cards for Model Reporting (arXiv)",
      "url": "https://arxiv.org/abs/1810.03993"
    },
    {
      "@type": "CreativeWork",
      "name": "Datasheets for Datasets (arXiv)",
      "url": "https://arxiv.org/abs/1803.09010"
    },
    {
      "@type": "CreativeWork",
      "name": "Regulation (EU) 2024/1689 (AI Act)",
      "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"
    },
    {
      "@type": "CreativeWork",
      "name": "NIST AI Risk Management Framework",
      "url": "https://www.nist.gov/itl/ai-risk-management-framework"
    },
    {
      "@type": "CreativeWork",
      "name": "Hugging Face Documentation",
      "url": "https://huggingface.co/docs"
    },
    {
      "@type": "CreativeWork",
      "name": "Algoritmeregister",
      "url": "https://algoritmes.overheid.nl/"
    },
    {
      "@type": "CreativeWork",
      "name": "MLflow documentation",
      "url": "https://www.mlflow.org/docs/latest/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Write the Docs",
      "url": "https://www.writethedocs.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "The Turing Way",
      "url": "https://book.the-turing-way.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "European Commission: AI Act",
      "url": "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Datasheets for datasets"
    },
    {
      "@type": "Thing",
      "name": "System cards"
    },
    {
      "@type": "Thing",
      "name": "Technical documentation"
    },
    {
      "@type": "Thing",
      "name": "Algorithm register"
    },
    {
      "@type": "Thing",
      "name": "Model registry"
    },
    {
      "@type": "Thing",
      "name": "Docs as code"
    }
  ]
}
</script>

Ask an AI team what their most neglected task is, and many will say documentation. Models are trained, deployed and updated, but the reasoning behind them lives in notebooks, Slack threads and the memories of people who may have moved on. When a model misbehaves, a regulator asks questions, a new team member joins or a business stakeholder wants to know whether a model can be used for a new purpose, the lack of documentation becomes painful.

Good documentation is increasingly recognised as a core part of responsible AI. Model cards, datasheets for datasets and system cards have become standard formats. The EU AI Act requires technical documentation for high-risk AI systems and transparency for users. Public sector organisations publish algorithm descriptions in registers. As a result, the ability to document AI systems clearly, accurately and efficiently is becoming a valuable skill for data scientists, ML engineers, AI governance professionals and technical writers.

This guide explains why AI documentation matters, which formats and frameworks to know, how to write for different audiences, how documentation fits into the ML lifecycle, which tools help, and how to build and demonstrate model cards and AI documentation skills.

## Why AI Documentation Matters

**Accountability.** Documentation records who decided what, why and based on which evidence. When things go wrong, it enables investigation and learning.

**Appropriate use.** Models are built for specific purposes and contexts. Documentation tells others what a model is intended for, where it works well and where it should not be used, reducing the risk of misuse.

**Transparency and trust.** Users, customers and affected people increasingly expect to understand how AI systems that affect them work.

**Regulatory compliance.** The AI Act, sector regulations and data protection rules require documentation of AI systems, data and risk management.

**Knowledge continuity.** Teams change. Documentation preserves knowledge about data, design choices and known issues.

**Quality.** Writing documentation forces teams to think through assumptions, limitations and evaluation, often revealing problems.

Risk management frameworks, such as the NIST AI Risk Management Framework, emphasise documentation throughout the AI lifecycle as a foundation for governance and accountability.

## Model Cards

Model cards were proposed by Margaret Mitchell and colleagues in the 2019 paper Model Cards for Model Reporting. A model card is a short document that accompanies a trained model and describes:

- **Model details:** who developed it, when, version, model type and licence.
- **Intended use:** primary intended uses and users, and out-of-scope uses.
- **Factors:** relevant groups, environments or instruments that may affect performance.
- **Metrics:** performance measures used and why.
- **Evaluation data:** datasets used for evaluation and their characteristics.
- **Training data:** information about training data, as far as can be shared.
- **Quantitative analyses:** results, ideally disaggregated across relevant groups.
- **Ethical considerations:** risks, sensitive use cases and mitigation.
- **Caveats and recommendations:** limitations and advice for users.

Model cards have been widely adopted. Platforms such as Hugging Face use model cards as the standard documentation for models shared on their hub, and their documentation explains how to write them.

## Datasheets for Datasets

Datasheets for Datasets, proposed by Timnit Gebru and colleagues, apply a similar idea to datasets. Inspired by datasheets in the electronics industry, they answer questions about motivation, composition, collection process, preprocessing and labelling, uses, distribution and maintenance. Datasheets help dataset users understand whether a dataset is suitable for their purpose and what biases or limitations it may have.

For organisations, documenting internal datasets in a similar way supports data governance, reuse and compliance, including with data governance requirements for high-risk AI systems under the AI Act.


## System Cards and Documentation for LLM Applications

Many AI products today are systems that combine models, retrieval, tools, prompts, guardrails and user interfaces. Documenting only the underlying model is not enough. System cards, used by several AI developers for large models and applications, describe the system as a whole: its capabilities, intended uses, safety evaluations, risks and mitigations.

For LLM applications built within organisations, useful documentation includes the purpose and users; the models used and their versions; prompts and system instructions, or a summary if they are sensitive; data sources for retrieval and how they are maintained; tools and permissions; guardrails and safety measures; evaluation results for quality, safety and fairness; known limitations and failure modes; human oversight and escalation; and monitoring and incident response. Because prompts, models and data change often, keeping this documentation current requires discipline and automation.

## Documentation Under the AI Act

The AI Act sets documentation requirements depending on the system's role and risk level. For high-risk AI systems, providers must draw up technical documentation before placing the system on the market or putting it into service and keep it up to date. Annex IV of the regulation lists the required elements, including a general description of the system, a detailed description of its elements and development process, information about monitoring, functioning and control, the risk management system, changes over the lifecycle, standards applied, the EU declaration of conformity and the post-market monitoring plan.

High-risk systems must also be accompanied by instructions for use for deployers, including the system's characteristics, capabilities and limitations, performance, human oversight measures and expected lifetime. Record-keeping through automatic logging is required. Providers of general-purpose AI models have their own documentation obligations, including information for downstream providers. Transparency obligations apply to certain other systems, such as those interacting with people or generating synthetic content.

The European Commission's AI Act pages provide an overview of the regulation and its implementation timeline. Practitioners do not need to be lawyers, but they should understand which documentation their systems require and work with legal and compliance colleagues to produce it.

## Public Algorithm Registers

In the Netherlands, the government's algorithm register gives the public information about algorithms used by government organisations, including their purpose, how they work, the data used, human involvement and risks. Public sector data scientists and AI professionals increasingly contribute to register entries. Writing for the public requires different skills from technical documentation: plain language, clarity about impact on citizens, and honesty about limitations, without unnecessary jargon.

## Writing for Different Audiences

AI documentation serves several audiences, and each needs different content and style:

**Developers and maintainers** need technical detail: architecture, data pipelines, features, training procedures, hyperparameters, evaluation methodology, dependencies and known issues.

**Model validators and auditors** need evidence: evaluation results, tests, risk assessments, decisions and their justifications.

**Business owners and users** need practical information: what the system does, how to use outputs, when to trust them, limitations and whom to contact.

**Regulators** need structured documentation that maps to legal requirements.

**Affected people and the public** need plain-language explanations of what the system does, how it affects them and what rights they have.

One document rarely serves all audiences well. Many organisations maintain layered documentation: detailed technical documentation, a model card or system card, user guides and public summaries, linked together and kept consistent.

## Documentation in the ML Lifecycle

Documentation is most useful and least burdensome when it is created as part of the work rather than afterwards. At problem definition, document the purpose, intended use, stakeholders, success criteria and initial risk assessment. During data preparation, document data sources, collection, preprocessing, labelling and known biases, ideally as a datasheet. During development, record experiments, design decisions and alternatives considered, using experiment tracking. During evaluation, document metrics, test datasets, disaggregated results and robustness tests. At approval, compile the model card and risk documentation for review. At deployment, document configuration, monitoring, human oversight and instructions for use. In operations, update documentation when models are retrained, data changes or incidents occur.

## Automation and Tooling

Manual documentation quickly becomes outdated. Automation helps keep it accurate. Experiment tracking and model registries, such as MLflow, record parameters, metrics, artefacts and lineage automatically, and can store model descriptions and tags. Templates for model cards and datasheets can be generated and partially filled from metadata. Evaluation pipelines can produce standard reports, including disaggregated metrics, that are attached to model versions. Documentation as code, keeping documentation in version control alongside code and reviewing it in pull requests, keeps it synchronised with changes. Communities such as Write the Docs promote docs-as-code practices and good technical writing.

Automation cannot replace human judgement about intended uses, limitations and ethical considerations, but it can handle the repetitive parts and make gaps visible.

## Writing Skills for AI Documentation

Good AI documentation is clear, accurate, concise and honest. Useful writing practices include: write for a specific audience and purpose; lead with the most important information, such as intended use and key limitations; use plain language and define necessary technical terms; be specific, writing "accuracy drops for images taken at night" rather than "performance may vary"; quantify where possible and give uncertainty; state limitations and out-of-scope uses explicitly; keep structure consistent, using templates; and review documentation with someone from the target audience.

The Turing Way, a community handbook on reproducible and responsible data science, includes guidance on documentation and communication that is useful for AI practitioners.

## Roles That Use AI Documentation Skills

- **Data scientists and ML engineers,** who document their own models and systems.
- **MLOps engineers,** who build documentation automation into pipelines and registries.
- **AI governance and compliance specialists,** who define documentation standards and review documentation.
- **Model validators and auditors,** who assess documentation quality and completeness.
- **Technical writers** specialising in AI and data products.
- **Product managers,** who own user-facing documentation and transparency.

Demand is growing in regulated sectors, public sector organisations and companies preparing for the AI Act.

## Building Your Skills

1. **Read the foundations:** the Model Cards and Datasheets for Datasets papers, and examples of high-quality model cards on Hugging Face.
2. **Study regulation:** read the AI Act's provisions on technical documentation, instructions for use and transparency, and summaries from the European Commission.
3. **Practise:** write model cards and datasheets for your own projects or public models, and ask for feedback.
4. **Automate:** use experiment tracking and model registries, and build templates that pull information from metadata.
5. **Write for the public:** practise plain-language summaries, for example by studying entries in the Dutch algorithm register.
6. **Learn technical writing:** take a course or follow resources from technical writing communities.
7. **Review others' documentation:** critical reading sharpens your own writing.

## Portfolio Project Ideas

- **Complete model documentation:** train a model on a public dataset and publish it with a thorough model card, a datasheet for the dataset and a plain-language summary.
- **Documentation pipeline:** build a pipeline that automatically generates parts of a model card, including disaggregated metrics, from experiment tracking data.
- **LLM system card:** document a small LLM application, including prompts, retrieval sources, guardrails, evaluations and limitations.
- **AI Act mapping:** create a template that maps technical documentation sections to the requirements listed in the AI Act for a hypothetical high-risk system.

## Common Mistakes

- **Writing documentation at the end,** when details are forgotten.
- **Vague limitations,** such as "may not work in all cases".
- **Reporting only aggregate metrics** without disaggregated results.
- **One document for all audiences,** satisfying none.
- **Outdated documentation** after retraining or changes.
- **Omitting out-of-scope uses,** inviting misuse.
- **Overly long documents** that nobody reads.
- **Treating documentation as a compliance checkbox** rather than a tool for quality and trust.

## Interview Preparation

Interviewers may ask "What would you include in a model card for a credit scoring model?", "How would you keep documentation current in a fast-moving ML team?", "How would you explain a model to the public?" or "What documentation does the AI Act require for high-risk systems?". Strong answers show knowledge of formats, audience awareness, practical approaches to automation and an understanding of regulatory requirements, along with examples from your own work.

## A Worked Example: Documenting a Triage Model

Consider a hospital data science team that has developed a model to help prioritise referrals for specialist appointments. Before deployment, the team prepares layered documentation.

The datasheet for the training data describes the source of referrals, the period covered, how labels were defined from later clinical outcomes, known gaps such as under-representation of certain referral sources, and how personal data was handled. The model card describes the model's intended use, supporting clinicians in prioritising referrals rather than making final decisions; out-of-scope uses, such as triage in emergency settings; performance overall and for relevant patient groups, including age groups and referral types; known limitations, such as lower performance for rare conditions; and recommendations, such as always reviewing low-confidence predictions.

Instructions for clinicians explain in plain language what the score means, how to use it in their workflow, when to disregard it and how to report problems. A short public summary for the hospital's website explains that a decision support tool is used, what it does, that clinicians make the decisions and how patients can ask questions. Technical documentation for internal governance and, where applicable, regulatory purposes includes architecture, risk assessment, validation results, monitoring plans and change history.

When the model is retrained six months later, the pipeline updates performance sections automatically, and the team reviews and updates the narrative sections. This layered, maintained documentation makes the system understandable to everyone who needs to understand it.

## Documentation Reviews

Documentation improves dramatically when someone else reviews it. Build documentation review into model approval processes: a colleague from another team checks whether the model card is understandable, a domain expert checks whether intended uses and limitations are realistic, and a governance or compliance colleague checks completeness against internal standards. Reviewers should ask simple questions: Could a new team member maintain this model using this documentation? Would a user know when not to trust the output? Would an auditor find the evidence they need? Documentation that passes these tests is far more valuable than documentation that merely fills a template.

## Documentation for Third-Party and Vendor Models

Organisations increasingly use AI models and systems from vendors rather than building their own. Documentation remains essential in this case. Deployers need sufficient information from providers to understand intended uses, limitations and performance, and under the AI Act, providers of high-risk systems must supply instructions for use. Practitioners should know how to request and assess vendor documentation: Does it describe intended uses and limitations clearly? Does it report performance on data similar to ours? Does it explain how the system was tested for bias and robustness? Internally, deployers should document how they use the vendor system, which configuration and data they apply, their own evaluation results and human oversight arrangements. Being able to evaluate and complement vendor documentation is an increasingly valuable skill as more AI is bought rather than built. Keep vendor documents, your own assessments and correspondence together, so that the full picture is available when the system is reviewed or updated.

## Key Takeaways

- Model cards and AI documentation skills support accountability, appropriate use, transparency, compliance and knowledge continuity.
- Know the main formats: model cards, datasheets for datasets and system cards for LLM applications, and how they map to AI Act requirements.
- Write layered documentation for developers, validators, users, regulators and the public, using plain language and specific limitations.
- Build documentation into the ML lifecycle, automate what you can with registries and docs as code, and review documentation like code.
- Demonstrate skills with published model cards, datasheets, system cards and automated documentation pipelines.

## Where to Start

Pick one model you have built, write a one-page model card with explicit intended uses, out-of-scope uses, disaggregated results and limitations, and ask a non-technical colleague whether it is clear.

To see which employers in the Netherlands look for responsible AI, documentation and governance skills, browse [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs), free and without an account.

## Frequently Asked Questions

### (Scenario: ML engineer writing a first model card) What should a model card include?
Model details, intended and out-of-scope uses, relevant factors, metrics, evaluation and training data, disaggregated results, ethical considerations, and limitations and recommendations, written for its intended audience.

### (Scenario: compliance officer preparing for the AI Act) Are model cards enough for AI Act technical documentation?
Not on their own. Model cards cover part of what is needed, but technical documentation for high-risk systems must address the system as a whole, including risk management, data governance, human oversight, accuracy, robustness and cybersecurity, as set out in the regulation.

### (Scenario: team with no documentation habits) How do we make documentation part of everyday ML work?
Use templates, generate parts automatically from pipelines and registries, keep documentation in version control alongside code, include documentation in definitions of done and review it in model approvals.

### (Scenario: public sector data scientist) How does a model card relate to the Dutch algorithm register?
The algorithm register describes algorithms for the public in accessible terms. Internal model cards and technical documentation provide the detailed information from which register entries can be written accurately.

### (Scenario: candidate building a portfolio) How can I show AI documentation skills?
Publish a model with a thorough model card, a datasheet for its dataset and a short plain-language summary, and show how documentation is generated and updated as part of your pipeline.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What should a model card include?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Model details, intended and out-of-scope uses, relevant factors, metrics, evaluation and training data, disaggregated results, ethical considerations, and limitations and recommendations, written for its intended audience."
      }
    },
    {
      "@type": "Question",
      "name": "Are model cards enough for AI Act technical documentation?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Not on their own. Model cards cover part of what is needed, but technical documentation for high-risk systems must address the system as a whole, including risk management, data governance, human oversight, accuracy, robustness and cybersecurity, as set out in the regulation."
      }
    },
    {
      "@type": "Question",
      "name": "How do we make documentation part of everyday ML work?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Use templates, generate parts automatically from pipelines and registries, keep documentation in version control alongside code, include documentation in definitions of done and review it in model approvals."
      }
    },
    {
      "@type": "Question",
      "name": "How does a model card relate to the Dutch algorithm register?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The algorithm register describes algorithms for the public in accessible terms. Internal model cards and technical documentation provide the detailed information from which register entries can be written accurately."
      }
    },
    {
      "@type": "Question",
      "name": "How can I show AI documentation skills?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Publish a model with a thorough model card, a datasheet for its dataset and a short plain-language summary, and show how documentation is generated and updated as part of your pipeline."
      }
    }
  ]
}
</script>
