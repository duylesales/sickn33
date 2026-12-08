---
Title: "From DevOps to MLOps: What Changes, What Transfers and How to Make the Switch"
Keywords: devops to mlops, devops engineer to mlops engineer, mlops career change, mlops skills for devops, machine learning operations jobs
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Career Guide
---

# From DevOps to MLOps: What Changes, What Transfers and How to Make the Switch

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "From DevOps to MLOps: What Changes, What Transfers and How to Make the Switch",
  "description": "A career guide for moving from DevOps to MLOps: how ML systems differ from traditional software, which DevOps skills transfer, the ML concepts to learn, the MLOps tool landscape, data and model versioning, model serving, monitoring for drift, governance, a learning plan, portfolio projects and target roles.",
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
  "datePublished": "2028-04-24",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/from-devops-to-mlops"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "MLOps"
    },
    {
      "@type": "Thing",
      "name": "DevOps"
    },
    {
      "@type": "Thing",
      "name": "Machine learning engineering"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Google Cloud: MLOps continuous delivery",
      "url": "https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning"
    },
    {
      "@type": "CreativeWork",
      "name": "Martin Fowler: Continuous Delivery for ML",
      "url": "https://martinfowler.com/articles/cd4ml.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Sculley et al. (2015), Hidden Technical Debt in Machine Learning Systems",
      "url": "https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems"
    },
    {
      "@type": "CreativeWork",
      "name": "MLflow documentation",
      "url": "https://www.mlflow.org/docs/latest/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Kubernetes documentation",
      "url": "https://kubernetes.io/docs/home/"
    },
    {
      "@type": "CreativeWork",
      "name": "Docker documentation",
      "url": "https://docs.docker.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Terraform documentation",
      "url": "https://developer.hashicorp.com/terraform/docs"
    },
    {
      "@type": "CreativeWork",
      "name": "Prometheus documentation",
      "url": "https://prometheus.io/docs/introduction/overview/"
    },
    {
      "@type": "CreativeWork",
      "name": "Evidently AI documentation",
      "url": "https://docs.evidentlyai.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "DVC documentation",
      "url": "https://dvc.org/doc"
    },
    {
      "@type": "CreativeWork",
      "name": "KServe documentation",
      "url": "https://kserve.github.io/website/"
    },
    {
      "@type": "CreativeWork",
      "name": "Feast feature store documentation",
      "url": "https://docs.feast.dev/"
    },
    {
      "@type": "CreativeWork",
      "name": "DORA research",
      "url": "https://dora.dev/research/"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Continuous delivery for machine learning"
    },
    {
      "@type": "Thing",
      "name": "Model registry"
    },
    {
      "@type": "Thing",
      "name": "Feature store"
    },
    {
      "@type": "Thing",
      "name": "Data drift"
    },
    {
      "@type": "Thing",
      "name": "Kubernetes"
    },
    {
      "@type": "Thing",
      "name": "Infrastructure as code"
    }
  ]
}
</script>

DevOps transformed how software is built and run. Teams adopted continuous integration and delivery, infrastructure as code, containers, automated testing, monitoring and a culture of shared ownership between development and operations. Research programmes such as DORA have studied which practices are associated with high software delivery performance. Machine learning teams face many of the same problems that DevOps solved, plus several new ones. MLOps applies DevOps principles to machine learning systems and adds practices for data, models and experiments.

For DevOps engineers, the move to MLOps is a natural career step. Organisations with machine learning in production need people who can build reliable pipelines, platforms and deployment processes for models, and many data science teams lack these skills. DevOps engineers bring exactly the engineering discipline that ML teams need. What they must add is an understanding of how machine learning systems differ from traditional software and the specific tools and practices that address those differences.

This guide explains what changes when moving from DevOps to MLOps, which skills transfer, which concepts to learn, the tool landscape, a learning plan, portfolio projects and target roles.

## Why ML Systems Are Different

In traditional software, behaviour is defined by code. If the code does not change, the behaviour does not change. In machine learning systems, behaviour is defined by code, data and the trained model together. A model can degrade without any code change because the data it sees in production drifts away from the data it was trained on. Training is often non-deterministic, and reproducing a model requires the same code, data, configuration and sometimes hardware.

The well-known paper by Sculley and colleagues on hidden technical debt in machine learning systems describes these differences: the model code is often a small part of a larger system of data collection, feature extraction, configuration, serving, monitoring and analysis tools. Problems such as entanglement, where changing one input changes everything, and undeclared consumers of model outputs create debt that is specific to ML. MLOps exists to manage this complexity.

## What Transfers From DevOps

- **CI/CD.** Building automated pipelines for testing, building and deploying is directly relevant, extended to models.
- **Infrastructure as code.** Tools such as Terraform are used to provision ML infrastructure, from compute clusters to storage and serving endpoints.
- **Containers and orchestration.** Docker and Kubernetes underpin many ML platforms and serving systems.
- **Monitoring and observability.** Experience with metrics, logs, alerts and tools such as Prometheus transfers, extended to model and data metrics.
- **Reliability engineering.** Incident response, capacity planning, rollbacks and service level objectives apply to ML services.
- **Security and access control.** Managing secrets, permissions and network policies is just as important for ML.
- **Culture.** Collaboration, automation and continuous improvement are at the heart of MLOps as well.

## What You Need to Learn: ML Fundamentals

You do not need to become a research scientist, but you need to understand the ML lifecycle well enough to support it. Learn what training, validation and test sets are, what overfitting means, how models are evaluated, what hyperparameters are, how features are created and what inference involves. Understand the difference between batch and online inference, and the computational characteristics of training versus serving, including GPU usage.

A practical way to learn is to train a few models yourself, for example with scikit-learn for tabular data and a small deep learning model, and to deploy them. Working through the full lifecycle once gives you the vocabulary and intuition to work with data scientists.

## What You Need to Learn: Data and Model Versioning

Reproducibility in ML requires versioning not only code, but also data, models and configuration. Data version control tools such as DVC track datasets and pipelines alongside Git. Experiment tracking and model registry tools such as MLflow record parameters, metrics and artefacts for each training run, and manage model versions through stages such as staging and production.

As a DevOps engineer, you know the value of artefact repositories and release management. Model registries play a similar role for models, with the addition of metadata about training data, evaluation results and approvals.

## What You Need to Learn: Pipelines for Training

ML pipelines automate the steps from data to model: data extraction, validation, feature engineering, training, evaluation and registration. Google Cloud's guidance on MLOps describes levels of maturity, from manual processes to automated pipelines with continuous training, where models are retrained automatically when new data arrives or performance degrades. Martin Fowler's site hosts an article on continuous delivery for machine learning that describes how CD principles apply to ML systems.

Orchestration tools, such as workflow orchestrators and ML-specific pipeline frameworks, schedule and run these steps. DevOps engineers often take ownership of the platform on which pipelines run, while data scientists define the steps.

## What You Need to Learn: Model Serving

Serving makes models available for predictions, either in batch jobs or as online services with latency requirements. Serving frameworks such as KServe run models on Kubernetes with features such as autoscaling, canary deployments and standardised inference protocols. Other options include managed cloud services and specialised inference servers for deep learning models.

Serving introduces concerns familiar to DevOps engineers, such as latency, throughput, scaling and rollouts, plus ML-specific ones: ensuring that features at serving time are computed the same way as during training, managing model versions, and running shadow or A/B deployments to compare models on live traffic.

## What You Need to Learn: Feature Management

Features are the inputs to models, often derived from raw data through transformations. Inconsistent feature computation between training and serving, known as training-serving skew, is a common source of silent errors. Feature stores such as Feast manage feature definitions and provide consistent access for training and online serving, including point-in-time correct retrieval for training data.

Not every organisation needs a feature store, but understanding the problem it solves helps you design reliable systems.

## What You Need to Learn: Monitoring Models and Data

Traditional monitoring checks whether a service is up and fast. ML monitoring must also check whether the model is still right. This includes monitoring input data for drift and quality issues, monitoring prediction distributions, and, when ground truth becomes available, monitoring model performance. Tools such as Evidently provide reports and tests for data drift and model quality, and metrics can be exported to monitoring stacks such as Prometheus.

Designing alerts for ML is challenging, because drift does not always mean performance has dropped, and ground truth may arrive with long delays. Working with data scientists to decide what to monitor and how to respond is part of the job.


## Governance and Compliance for ML Systems

ML systems in regulated sectors, and AI systems under the EU AI Act, require documentation, traceability and controls. For high-risk AI systems, the AI Act requires among other things risk management, data governance, technical documentation, record keeping through logging, human oversight, and appropriate accuracy, robustness and cybersecurity. Even outside high-risk categories, organisations increasingly expect to know which model made which decision, on what data it was trained and who approved it.

MLOps platforms support this through lineage tracking, model registries with approval workflows, audit logs and reproducible pipelines. DevOps engineers with experience in compliance-heavy environments, such as finance or healthcare, bring valuable knowledge of change management and audit requirements.

## Large Language Models and LLMOps

Large language models add new operational challenges, sometimes called LLMOps. Serving large models requires GPUs and careful optimisation for throughput and latency. Many applications use external model APIs, which require management of keys, quotas, costs and fallbacks. Prompts, retrieval configurations and model versions must be versioned and evaluated together, because a change in any of them can change behaviour. Evaluation of open-ended text outputs requires test sets, automated scoring and human review. Safety guardrails and monitoring for misuse are also needed.

DevOps engineers moving into MLOps will increasingly encounter these topics. The core principles remain the same: automation, versioning, testing, monitoring and controlled rollouts, applied to a new kind of system.

## A Worked Example: Building an ML Platform

Imagine a Dutch insurer whose data scientists build models for claims triage, fraud detection and customer churn. Each model is deployed differently: one runs as a nightly script on a virtual machine, another as a container built by hand, a third inside a vendor tool. Nobody knows exactly which version of each model is in production, retraining is manual and monitoring is limited to whether jobs ran.

A DevOps engineer joins the team to build an ML platform. They start by interviewing data scientists about their workflows and pain points. They introduce MLflow for experiment tracking and as a model registry, and DVC for versioning training data. They build CI/CD pipelines that test training code, run training on a Kubernetes cluster, evaluate the model against agreed thresholds and register it. Deployments to a KServe-based serving platform happen through pull requests with approval from a model owner, using canary rollouts.

They add monitoring: service metrics in Prometheus, data drift reports with Evidently, and performance dashboards updated as claims are resolved. Infrastructure is defined in Terraform. Within months, all three models run on the platform, deployments take hours instead of weeks, and the risk team has an audit trail of every model version. The DevOps engineer, now an MLOps engineer, has become central to the team's ability to deliver.

## A Learning Plan for DevOps Engineers

A practical learning plan can be completed in a few months alongside work. Start by learning ML fundamentals through a short course and by training simple models yourself. Next, set up MLflow and track experiments for those models, then register and version them. Add DVC to version your data and pipeline.

Then build a training pipeline that runs automatically on new data, deploy the model to Kubernetes with a serving framework, and set up a CI/CD process for both code and model changes. Finally, add monitoring for service metrics, data drift and model performance, and simulate drift to see how your alerts behave. Document everything as you go. The result is both a learning experience and a portfolio project.

## Portfolio Projects

- **End-to-end ML platform on Kubernetes.** Training pipeline, experiment tracking, model registry, serving with canary deployment, monitoring and infrastructure as code.
- **Drift monitoring demonstration.** Deploy a model, simulate drift in incoming data, detect it with monitoring tools and trigger retraining.
- **LLM serving and evaluation.** Serve an open-source language model or wrap an external API, with prompt versioning, an evaluation suite in CI and cost monitoring.
- **Reproducibility showcase.** Show that a model can be rebuilt exactly from versioned code, data and configuration.

Publish code and a clear write-up for each project, explaining design decisions and trade-offs.

## Working With Data Scientists

Data scientists and DevOps engineers often have different working styles. Data scientists experiment, iterate quickly and work in notebooks. DevOps engineers value automation, standardisation and stability. MLOps engineers bridge these cultures. Successful MLOps engineers build platforms that make the right way the easy way: templates for projects, simple commands for training and deployment, and sensible defaults. They avoid imposing heavy processes that slow experimentation.

Listening to data scientists, understanding their workflows and involving them in platform design leads to adoption. Platforms that data scientists avoid provide no value, however well engineered.

## Organisational Models

Organisations organise MLOps in different ways. Some have a central ML platform team that builds shared infrastructure for all data science teams. Others embed MLOps engineers in product teams. Many use a combination: a platform team for shared tools and embedded engineers for specific products. Smaller organisations may have a single engineer covering both ML and infrastructure.

When considering roles, ask how MLOps is organised, because it determines whether you will build platforms, support specific models or do both.

## Target Roles and Employers

Look for titles such as MLOps engineer, ML platform engineer, ML infrastructure engineer, machine learning engineer with a platform focus and AI platform engineer. Employers include banks and insurers, e-commerce companies, technology firms, telecom and energy companies, healthcare organisations and consultancies. In the Netherlands, many large organisations in Amsterdam, Rotterdam, Utrecht and Eindhoven have ML platform teams, and demand has grown with the adoption of language models.

## Common Pitfalls

- **Building a platform before understanding needs.** Start with data scientists' real workflows and pain points.
- **Over-engineering.** Not every team needs a feature store, real-time serving and continuous training on day one.
- **Ignoring data.** Many ML failures come from data issues, not infrastructure. Monitor data quality and drift.
- **Treating models like stateless services.** Model behaviour depends on data and can degrade silently.
- **Underestimating costs.** GPU usage and model APIs can become expensive without monitoring and controls.

## Testing ML Systems

Testing in ML goes beyond unit tests for code. Data tests check that inputs have expected schemas, ranges and distributions. Model tests check that performance on a held-out set meets thresholds, that performance is acceptable across important segments, and that the model behaves sensibly on known edge cases. Integration tests check that the serving system produces the same predictions as the training environment for the same inputs, catching training-serving skew. Infrastructure tests check that pipelines and serving endpoints work as expected.

DevOps engineers can bring rigour to this area by building testing into pipelines, so that a model that fails tests cannot be deployed. Agreeing with data scientists on thresholds and test sets is part of the work, because these decisions combine technical and business judgement.

## Cost Management

ML workloads can be expensive. Training large models requires GPUs for hours or days, serving models with low latency requires always-on capacity, and data storage grows with every experiment. Without controls, costs can grow quickly. MLOps engineers implement cost monitoring by team and project, use spot or preemptible instances for training where appropriate, autoscale serving capacity, clean up unused artefacts and choose model sizes that fit requirements.

Experience with cloud cost management from DevOps work transfers directly. Making costs visible to data science teams helps them make informed trade-offs between model complexity and cost.

## Career Progression

MLOps engineers can progress to senior and staff roles leading platform architecture, to engineering management of ML platform teams, or to roles such as head of ML engineering. Some specialise further in areas such as LLM infrastructure, GPU optimisation or ML security. The combination of DevOps experience and ML knowledge is valued, and as more organisations move models into production, demand for experienced MLOps engineers continues.

## Questions to Ask Employers

Ask how many models are in production, how they are deployed and monitored today, how MLOps is organised, which tools are already in use, how data scientists and engineers collaborate, and what the biggest pain points are. The answers tell you whether you will be building from scratch, improving an existing platform or supporting specific products, and whether the organisation is ready to invest in MLOps.

## Key Takeaways

- Moving from DevOps to MLOps builds on CI/CD, infrastructure as code, containers, monitoring and reliability skills.
- ML systems differ because behaviour depends on code, data and models together, and can degrade silently through drift.
- Key concepts to learn include ML fundamentals, data and model versioning, training pipelines, model serving, feature management and model monitoring.
- Governance, testing, cost management and LLM operations are growing parts of the MLOps role.
- An end-to-end portfolio project and roles such as MLOps engineer or ML platform engineer make the switch concrete.

## Where to Start

Train a simple model, track it with MLflow, version its data with DVC and deploy it to Kubernetes with monitoring for drift, all defined as code.

When you are ready, browse MLOps and ML platform engineering roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: DevOps engineer with Kubernetes experience) Can I move into MLOps without a data science background?
Yes. Your infrastructure, CI/CD and reliability skills are in demand. You need to learn ML fundamentals, the model lifecycle and ML-specific tools, but you do not need to become a data scientist.

### (Scenario: engineer comparing roles) What is the difference between MLOps engineer and ML engineer?
MLOps engineers focus on platforms, pipelines, deployment and monitoring for ML, while ML engineers often also build and optimise models. Titles overlap, so read the responsibilities in each vacancy.

### (Scenario: DevOps engineer planning learning) Which MLOps tools should I learn first?
Start with experiment tracking and model registry such as MLflow, data versioning such as DVC, a serving framework such as KServe, and data drift monitoring such as Evidently, on top of your Docker, Kubernetes and Terraform skills.

### (Scenario: candidate building a portfolio) What project best shows MLOps skills?
An end-to-end pipeline that trains a model from versioned data, tracks experiments, registers models, deploys them with CI/CD to a serving platform, and monitors drift and performance with alerts.

### (Scenario: engineer concerned about LLMs) How do large language models change MLOps?
They add concerns such as GPU-heavy serving, prompt and model version management, evaluation of open-ended outputs, cost monitoring and safety guardrails, often grouped under the term LLMOps.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can I move into MLOps without a data science background?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. Your infrastructure, CI/CD and reliability skills are in demand. You need to learn ML fundamentals, the model lifecycle and ML-specific tools, but you do not need to become a data scientist."
      }
    },
    {
      "@type": "Question",
      "name": "What is the difference between MLOps engineer and ML engineer?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "MLOps engineers focus on platforms, pipelines, deployment and monitoring for ML, while ML engineers often also build and optimise models. Titles overlap, so read the responsibilities in each vacancy."
      }
    },
    {
      "@type": "Question",
      "name": "Which MLOps tools should I learn first?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Start with experiment tracking and model registry such as MLflow, data versioning such as DVC, a serving framework such as KServe, and data drift monitoring such as Evidently, on top of your Docker, Kubernetes and Terraform skills."
      }
    },
    {
      "@type": "Question",
      "name": "What project best shows MLOps skills?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "An end-to-end pipeline that trains a model from versioned data, tracks experiments, registers models, deploys them with CI/CD to a serving platform, and monitors drift and performance with alerts."
      }
    },
    {
      "@type": "Question",
      "name": "How do large language models change MLOps?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "They add concerns such as GPU-heavy serving, prompt and model version management, evaluation of open-ended outputs, cost monitoring and safety guardrails, often grouped under the term LLMOps."
      }
    }
  ]
}
</script>
