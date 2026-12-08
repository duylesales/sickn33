---
Title: "Credit Risk Modelling Jobs: Careers Building PD, LGD and EAD Models in European Banking"
Keywords: credit risk modelling jobs, credit risk modeller career, pd lgd ead models, irb model development, banking data science jobs netherlands
Buyer Stage: Awareness
Target Persona: B (Experienced AI or ML engineer)
Content Format: Career Guide
---

# Credit Risk Modelling Jobs: Careers Building PD, LGD and EAD Models in European Banking

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Credit Risk Modelling Jobs: Careers Building PD, LGD and EAD Models in European Banking",
  "description": "A career guide to credit risk modelling jobs in European banks and lenders: what PD, LGD and EAD models are, regulatory and accounting contexts, model development and validation, the role of machine learning, skills, data governance and how to enter the field.",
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
  "datePublished": "2028-03-28",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/credit-risk-modelling-jobs"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Credit risk modelling"
    },
    {
      "@type": "Thing",
      "name": "Banking"
    },
    {
      "@type": "Thing",
      "name": "Model risk management"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "European Banking Authority",
      "url": "https://www.eba.europa.eu/"
    },
    {
      "@type": "CreativeWork",
      "name": "Basel Committee on Banking Supervision",
      "url": "https://www.bis.org/bcbs/"
    },
    {
      "@type": "CreativeWork",
      "name": "Basel: BCBS 239",
      "url": "https://www.bis.org/publ/bcbs239.htm"
    },
    {
      "@type": "CreativeWork",
      "name": "EBA guidelines loan origination",
      "url": "https://www.eba.europa.eu/regulation-and-policy/credit-risk/guidelines-on-loan-origination-and-monitoring"
    },
    {
      "@type": "CreativeWork",
      "name": "Regulation (EU) 2024/1689 (AI Act)",
      "url": "https://eur-lex.europa.eu/eli/reg/2024/1689/oj"
    },
    {
      "@type": "CreativeWork",
      "name": "Regulation (EU) 2016/679 (GDPR)",
      "url": "https://eur-lex.europa.eu/eli/reg/2016/679/oj"
    },
    {
      "@type": "CreativeWork",
      "name": "scikit-learn documentation",
      "url": "https://scikit-learn.org/stable/"
    },
    {
      "@type": "CreativeWork",
      "name": "SHAP documentation",
      "url": "https://shap.readthedocs.io/"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Organization",
      "name": "European Banking Authority"
    },
    {
      "@type": "Organization",
      "name": "Basel Committee on Banking Supervision"
    },
    {
      "@type": "Organization",
      "name": "De Nederlandsche Bank"
    },
    {
      "@type": "Thing",
      "name": "IFRS 9"
    },
    {
      "@type": "Thing",
      "name": "Internal ratings-based approach"
    },
    {
      "@type": "Thing",
      "name": "AI Act"
    }
  ]
}
</script>

Every time a bank grants a mortgage, a business loan or a credit card, it takes a risk that the borrower will not repay. Measuring that risk accurately matters for the bank's profitability, its capital requirements, its financial statements and, ultimately, financial stability. The people who build the models that quantify credit risk, credit risk modellers, are among the most established quantitative professionals in finance.

Credit risk modelling jobs are found at banks, consumer lenders, fintech companies, leasing companies, insurers with credit exposure, consultancies and supervisory authorities. In the Netherlands, large banks, specialised lenders and the supervisory community create steady demand. The field combines statistics, machine learning, finance and regulation, and it offers a clear career path for data scientists who are comfortable with rigour and documentation.

This guide explains what credit risk modelling involves, the regulatory context, the role of machine learning, the skills employers look for and how to enter the field.

## The Building Blocks: PD, LGD and EAD

Credit risk is commonly decomposed into three components.

**Probability of default (PD)** is the likelihood that a borrower will default within a given period, usually one year. PD models use information about the borrower, such as financial ratios for companies or payment history and income for individuals, to estimate default risk.

**Loss given default (LGD)** is the share of the exposure the lender expects to lose if the borrower defaults, after recoveries from collateral, guarantees and collection. LGD depends on collateral, seniority, recovery processes and economic conditions.

**Exposure at default (EAD)** is the amount owed at the time of default. For a fixed loan, this is relatively predictable; for credit lines and cards, borrowers may draw more before defaulting, so EAD must be modelled.

Expected loss is often expressed as the product of PD, LGD and EAD. These components feed into regulatory capital, accounting provisions, pricing, limit setting and portfolio management.

## Regulatory Capital and the IRB Approach

Under the Basel framework, developed by the Basel Committee on Banking Supervision and implemented in the EU through capital requirements legislation, banks must hold capital against credit risk. Banks can use standardised approaches with prescribed risk weights, or, with supervisory approval, internal ratings-based (IRB) approaches that use their own estimates of PD and, in the advanced approach, LGD and EAD.

IRB models are subject to extensive requirements on data, methodology, validation, governance and use. The European Banking Authority publishes guidelines and regulatory technical standards on topics such as the definition of default, PD and LGD estimation and treatment of defaulted exposures. Supervisors, including the European Central Bank for significant institutions and national supervisors such as De Nederlandsche Bank, review and approve models.

Working on IRB models means working within a detailed rulebook. This is demanding, but it also provides structure and clear standards, and IRB experience is highly valued in the job market.

## Accounting Provisions: IFRS 9

Beyond capital, banks must set aside provisions for expected credit losses under the IFRS 9 accounting standard. IFRS 9 requires forward-looking estimates of expected losses, using lifetime expected losses for exposures whose credit risk has increased significantly. This involves models that project PD, LGD and EAD over the lifetime of loans under different macroeconomic scenarios.

IFRS 9 modelling combines credit risk modelling with economic scenario analysis and accounting judgement. It requires close collaboration with finance teams and auditors. Many credit risk modellers work on both regulatory and accounting models, which use similar data but serve different purposes and follow different rules.

## Credit Decisioning and Scorecards

Credit risk models are also used to decide whether to grant credit and on what terms. Application scorecards estimate the risk of new applicants; behavioural scorecards update risk for existing customers based on account behaviour. The EBA guidelines on loan origination and monitoring set expectations for how lenders assess creditworthiness, including the use of automated models.

Scorecards have traditionally been built with logistic regression on carefully binned variables, producing points-based models that are easy to interpret and explain. This tradition reflects regulatory and business needs for transparency, which remain important today.

## Machine Learning in Credit Risk

Machine learning methods such as gradient boosting and neural networks can capture non-linear relationships and interactions that traditional scorecards miss, potentially improving risk discrimination. Many banks and fintechs use machine learning in credit decisioning, fraud detection and early-warning systems.

However, machine learning in credit risk faces specific challenges:

- **Explainability.** Lenders must explain decisions to customers, supervisors and internal reviewers. Explanation methods such as SHAP help, but supervisors expect understanding of model behaviour, not only post-hoc explanations.
- **Stability.** Models must perform consistently over time and across economic cycles. Complex models can overfit to recent conditions.
- **Data requirements.** Default events are relatively rare, especially for low-risk portfolios, which limits how complex models can be.
- **Regulatory acceptance.** Supervisors have discussed machine learning in IRB models and expect institutions to manage additional model risk, but approval processes remain demanding.
- **Fairness.** Credit decisions affect access to essential services, and discriminatory outcomes are prohibited.

Under the EU AI Act, AI systems used to evaluate the creditworthiness of natural persons or establish their credit score are listed as high-risk, with exceptions such as systems used for detecting financial fraud. High-risk systems carry obligations around risk management, data governance, documentation, human oversight, accuracy and robustness. The GDPR also gives individuals rights regarding automated decisions with significant effects.

As a result, many institutions use machine learning as a challenger to traditional models, for feature discovery, or in less regulated parts of the credit lifecycle, while keeping interpretable models in regulatory and decision-critical uses. Data scientists entering credit risk should be prepared for this balance.

## Model Validation and Model Risk Management

Credit risk models undergo independent validation. Validators review data, methodology, assumptions, performance, documentation and implementation, and they challenge model developers. Many institutions have separate model validation teams, and supervisors expect validation to be independent of development.

Model risk management frameworks govern the entire lifecycle: development, validation, approval, implementation, monitoring, periodic review and retirement. Documentation is extensive. Every choice, from data exclusions to variable transformations, must be justified.

Validation roles are an excellent entry point and career path. Validators see many models, develop broad expertise and build strong critical thinking skills. Some professionals move between development and validation over their careers.

## Data and Data Governance

Credit risk models depend on long histories of high-quality data: loan characteristics, repayment behaviour, defaults, recoveries and collateral values. Data issues, such as inconsistent default definitions over time, missing recovery data or changes in source systems, are common and must be addressed carefully.

The Basel Committee's principles for effective risk data aggregation and risk reporting, known as BCBS 239, set expectations for banks' data architecture, accuracy, completeness and timeliness of risk data. Credit risk modellers frequently work with data engineers and data governance teams to meet these expectations.

Personal data used in credit models falls under the GDPR, requiring a lawful basis, data minimisation, security and respect for individuals' rights.

## Typical Tasks of a Credit Risk Modeller

- Preparing modelling datasets from loan, payment and default data.
- Defining target variables consistent with regulatory default definitions.
- Selecting and transforming risk drivers, with attention to economic intuition.
- Developing PD, LGD and EAD models with appropriate methods.
- Calibrating models to long-run averages and applying margins of conservatism where required.
- Testing performance: discrimination, calibration, stability and benchmarking.
- Writing extensive model documentation.
- Responding to validation findings and supervisory questions.
- Monitoring models in production and recalibrating when needed.
- Supporting stress testing and scenario analysis.

## Skills Employers Look For

- Strong statistics: regression, especially logistic regression, survival analysis, time series and model validation techniques.
- Programming: Python, R or SAS, and SQL. Many banks are migrating from SAS to Python, creating demand for people comfortable with both.
- Machine learning, with an understanding of its limitations in regulated settings.
- Finance and banking knowledge: loan products, collateral, accounting and capital concepts.
- Regulatory understanding: Basel framework, EBA guidelines, IFRS 9 and, increasingly, the AI Act.
- Documentation and communication: writing clear, rigorous documentation and explaining models to non-specialists.
- Attention to detail and patience with governance processes.

Backgrounds in econometrics, statistics, mathematics, actuarial science, physics and quantitative finance are common.

## A Worked Example: Rebuilding a Mortgage PD Model

Imagine a Dutch bank whose mortgage PD model must be redeveloped after changes to the regulatory definition of default and several years of new data. The modelling team assembles a dataset covering a long period, aligned to the new default definition, with borrower, loan and collateral characteristics.

They analyse candidate risk drivers such as loan-to-value, debt service ratios, payment history and employment type, checking that relationships are monotonic and economically sensible. They build a logistic regression model with binned variables and compare it with a gradient boosting challenger. The challenger shows slightly better discrimination, but the interpretable model performs similarly and is more stable over time, so it becomes the primary model, with the challenger used to identify interactions worth adding.

The team calibrates the model to a long-run average default rate including economic downturn periods, adds margins of conservatism for data limitations, documents every step and submits the model for independent validation. Validators challenge the treatment of a data gap in early years; the team performs sensitivity analysis and adjusts the margin. After internal approval, the model is submitted to the supervisor.

The process takes many months and involves more documentation than modelling, but it produces a model the bank, its validators and its supervisor can trust.

## How to Enter Credit Risk Modelling

**Graduates** with quantitative degrees can join graduate programmes or junior modeller and validator roles at banks and consultancies. Knowledge of logistic regression, survival analysis and Python or SAS helps.

**Data scientists from other sectors** can transfer by learning the regulatory context and documenting work rigorously. Emphasise statistical depth, interpretability and experience in regulated environments.

**Actuaries and econometricians** bring relevant methods and often move into credit risk successfully.

**Consultancy** is a common route: risk consultancies work on modelling and validation projects for many banks, providing broad exposure.

A portfolio project might build a PD scorecard on a public credit dataset, compare logistic regression with gradient boosting on discrimination, calibration and stability, and write documentation as if for a validator.

## Interview Questions to Expect

- Explain PD, LGD and EAD and how they combine into expected loss.
- How would you handle a low-default portfolio?
- How do you assess calibration and discrimination?
- What are the challenges of using machine learning in IRB models?
- How does IFRS 9 differ from regulatory capital modelling?
- How would you respond to a validation finding you disagree with?

## Career Paths

Credit risk modellers can progress to senior and lead modeller roles, model validation leadership, heads of credit risk modelling, chief risk officer functions, consultancy partnerships or supervisory roles. Skills also transfer to other risk areas, such as market risk, operational risk and climate risk modelling, and to data science leadership in financial services.

## Stress Testing and Scenario Analysis

Credit risk modellers often contribute to stress testing, where banks estimate how losses and capital would evolve under adverse economic scenarios. Supervisory stress tests, such as those coordinated by the European Banking Authority for large EU banks, require institutions to project credit losses under prescribed scenarios using consistent methodologies. Internal stress tests support capital planning and risk appetite.

Stress testing links credit risk parameters to macroeconomic variables such as unemployment, house prices, interest rates and economic growth. Modellers build satellite models that translate scenario paths into PD and LGD projections, and they must explain results to senior management and supervisors. This work combines econometrics, credit risk knowledge and communication under deadline pressure, and it is an excellent way to understand how a bank's portfolio responds to the economy.

## Climate Risk and New Frontiers

Climate-related risks are a growing area within credit risk. Supervisors expect banks to assess how physical risks, such as flooding, and transition risks, such as stricter energy efficiency requirements for buildings, could affect borrowers' ability to repay and collateral values. In the Netherlands, flood risk and energy labels for homes are particularly relevant to mortgage portfolios.

Climate risk modelling is still developing, with data gaps and methodological uncertainty. It offers opportunities for credit risk modellers who are curious and comfortable with ambiguity, and it increasingly appears in job descriptions at banks and supervisors.

## Working Life and Culture

Credit risk modelling teams tend to have a culture of rigour, review and documentation. Work follows annual cycles of model monitoring, periodic reviews, validation and supervisory interactions. Deadlines around regulatory submissions and financial reporting can be intense, while other periods allow deeper methodological work.

For people who enjoy precision, understanding the reasons behind numbers and seeing their work used in important decisions, this environment is rewarding. For people who prefer fast experimentation and frequent deployment, it can feel slow. Being honest with yourself about this fit helps you decide whether credit risk is the right specialism.

Collaboration is constant. Modellers work with credit risk managers, finance, IT, data teams, validators, internal audit and supervisors. Strong interpersonal skills and the ability to handle challenge constructively are essential, because every model will be questioned by someone.

## The Shift From SAS to Python

Many banks built their credit risk infrastructure on SAS over decades and are now moving to Python and modern data platforms. This transition creates opportunities for data scientists who can translate legacy code, rebuild pipelines with good engineering practices and ensure results are reproduced exactly during migration. Reproducing outputs to the decimal point matters, because model changes require governance approval, and an unintended difference during migration can count as a model change.

Candidates who combine credit risk knowledge with modern engineering skills, such as version control, testing and automated pipelines, are particularly attractive during these transitions.

## Low-Default Portfolios

Some portfolios, such as loans to large corporates, banks or sovereigns, experience very few defaults. Building statistically robust PD models with so few events is difficult. Modellers use approaches such as pooling data across similar portfolios, using external ratings and default studies as benchmarks, expert judgement frameworks with structured scoring, and conservative calibration methods designed for low-default settings. Supervisors pay close attention to these portfolios, and justification of methodology is critical. Experience with low-default modelling is a specialist skill that commands respect in wholesale banking.

## Signals of a Strong Candidate

Interviewers in credit risk look for statistical rigour, healthy scepticism about model results, clear writing and an understanding of why regulation exists. Candidates who explain trade-offs between discrimination and stability, who know that calibration matters as much as ranking, and who can discuss documentation without sighing tend to do well.

## Key Takeaways

- Credit risk modelling jobs centre on PD, LGD and EAD models for capital, accounting provisions and credit decisions.
- The work happens within a detailed regulatory framework, including Basel standards, EBA guidelines and IFRS 9.
- Machine learning is used, but explainability, stability and regulatory expectations, including the AI Act for creditworthiness assessment, shape its role.
- Validation, documentation and data governance are central to the job.
- Quantitative graduates, data scientists, actuaries and econometricians can all enter, often via banks or risk consultancies.

## Where to Start

Build a documented PD scorecard on a public credit dataset, compare it with a machine learning challenger, and read the EBA's guidance on loan origination and monitoring.

When you are ready, browse credit risk, model validation and banking data science roles across the Netherlands and Europe, filtered by distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: data scientist considering banking) What does a credit risk modeller do?
They build and maintain models estimating probability of default, loss given default and exposure at default for capital, accounting provisions and credit decisions, with extensive documentation and validation.

### (Scenario: ML engineer) Can I use machine learning in credit risk models?
Yes, but explainability, stability and regulatory expectations limit its use in some areas. Many banks use machine learning as challengers or in less regulated parts of the lifecycle.

### (Scenario: graduate choosing a path) Is model validation a good starting role?
Yes. Validators review many models, build broad expertise and strong critical thinking, and can later move into development or leadership.

### (Scenario: candidate learning regulation) Does the EU AI Act apply to credit scoring?
AI systems used to evaluate creditworthiness of natural persons or establish their credit score are listed as high-risk, with exceptions such as fraud detection, carrying additional obligations.

### (Scenario: analyst comparing tools) Do I need SAS for credit risk jobs?
Some banks still use SAS, but many are moving to Python. Knowing Python and being willing to work with SAS code is a practical combination.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What does a credit risk modeller do?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "They build and maintain models estimating probability of default, loss given default and exposure at default for capital, accounting provisions and credit decisions, with extensive documentation and validation."
      }
    },
    {
      "@type": "Question",
      "name": "Can I use machine learning in credit risk models?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes, but explainability, stability and regulatory expectations limit its use in some areas. Many banks use machine learning as challengers or in less regulated parts of the lifecycle."
      }
    },
    {
      "@type": "Question",
      "name": "Is model validation a good starting role?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. Validators review many models, build broad expertise and strong critical thinking, and can later move into development or leadership."
      }
    },
    {
      "@type": "Question",
      "name": "Does the EU AI Act apply to credit scoring?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "AI systems used to evaluate creditworthiness of natural persons or establish their credit score are listed as high-risk, with exceptions such as fraud detection, carrying additional obligations."
      }
    },
    {
      "@type": "Question",
      "name": "Do I need SAS for credit risk jobs?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Some banks still use SAS, but many are moving to Python. Knowing Python and being willing to work with SAS code is a practical combination."
      }
    }
  ]
}
</script>
