---
Title: "Model Serving Skills: How ML Engineers Put Models Into Production"
Keywords: model serving skills, ml model deployment, model inference api, kserve, machine learning engineer production skills
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# Model Serving Skills: How ML Engineers Put Models Into Production

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Model Serving Skills: How ML Engineers Put Models Into Production",
  "description": "A detailed guide to the model serving skills employers expect from machine learning engineers: batch versus online inference, serving patterns, packaging, latency and throughput, scaling, rollout strategies, monitoring and how these skills are tested.",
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
  "datePublished": "2028-03-17",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/model-serving-skills"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Model serving"
    },
    {
      "@type": "Thing",
      "name": "Machine learning deployment"
    },
    {
      "@type": "Thing",
      "name": "MLOps"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "KServe documentation",
      "url": "https://kserve.github.io/website/"
    },
    {
      "@type": "CreativeWork",
      "name": "Triton Inference Server",
      "url": "https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Ray Serve documentation",
      "url": "https://docs.ray.io/en/latest/serve/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "ONNX Runtime",
      "url": "https://onnxruntime.ai/docs/"
    },
    {
      "@type": "CreativeWork",
      "name": "Kubernetes documentation",
      "url": "https://kubernetes.io/docs/home/"
    },
    {
      "@type": "CreativeWork",
      "name": "FastAPI documentation",
      "url": "https://fastapi.tiangolo.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Google SRE Books",
      "url": "https://sre.google/books/"
    },
    {
      "@type": "CreativeWork",
      "name": "Google: Rules of Machine Learning",
      "url": "https://developers.google.com/machine-learning/guides/rules-of-ml"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "KServe"
    },
    {
      "@type": "Thing",
      "name": "Triton Inference Server"
    },
    {
      "@type": "Thing",
      "name": "Ray Serve"
    },
    {
      "@type": "Thing",
      "name": "ONNX Runtime"
    },
    {
      "@type": "Thing",
      "name": "Kubernetes"
    },
    {
      "@type": "Thing",
      "name": "FastAPI"
    },
    {
      "@type": "Organization",
      "name": "Google"
    }
  ]
}
</script>

Training a good model is only half the job. Until a model is serving predictions to the systems and people who need them, it creates no value. Model serving, the engineering of getting predictions out of a model reliably, quickly and at a sensible cost, is therefore one of the most important skill areas for machine learning engineers. It is also an area where many data scientists and junior ML engineers have limited experience, because coursework and many notebooks end at evaluation.

Job descriptions for machine learning engineers in the Netherlands and across Europe regularly mention "deploying models to production", "building inference services", "experience with KServe, Triton or similar" or "low-latency serving". This guide explains what those phrases mean, which skills employers look for, the decisions you will face when serving models, and how interviews test this area.

## Batch Versus Online Inference

The first decision in any serving design is whether predictions are needed in batch or online.

**Batch inference** computes predictions for many records at once on a schedule. Examples include nightly churn scores for all customers, weekly demand forecasts for every product and store, or monthly credit risk scores for a loan portfolio. Results are written to a table or file that other systems read. Batch inference is simpler to build, easier to monitor and cheaper per prediction. It is the right choice whenever predictions do not need to reflect the very latest data.

**Online inference** computes predictions on request, usually through an API, with latency measured in milliseconds. Examples include fraud checks during payment, search ranking, product recommendations on a page, and chat assistants. Online inference is necessary when predictions depend on information only available at request time or must be fresh.

**Streaming inference** sits between the two: predictions are computed as events arrive in a stream and written to a store or sent to another system, without a synchronous request.

A common mistake is choosing online serving when batch would do. Experienced ML engineers ask: how fresh do predictions need to be? If daily is enough, batch is usually the better choice. Interviewers like candidates who make this trade-off explicit.

## Packaging Models

Before a model can be served, it must be packaged with everything needed to run it: the model weights or artefact, preprocessing code, dependencies and runtime. Common approaches include:

- **Container images** containing the model, code and dependencies, built in CI and pushed to a registry.
- **Standard model formats** such as ONNX, which allow models trained in one framework to be served by a runtime optimised for inference. The ONNX Runtime documentation describes supported operators and performance features.
- **Framework-specific formats** that serving systems understand natively.
- **Model registry artefacts** that link the packaged model to the training run that produced it.

A crucial and often overlooked point is preprocessing. Features computed during training must be computed identically during serving. If preprocessing lives in a notebook and is reimplemented by hand in the serving code, training-serving skew is likely. Google's Rules of Machine Learning emphasise reusing code between training and serving for exactly this reason. Packaging preprocessing together with the model, or using a shared feature pipeline, is a key skill.

## Serving Patterns

There are several common patterns for online serving.

**A simple web service.** A model loaded into a Python web application built with a framework such as FastAPI, running in containers behind a load balancer. This is easy to build and understand, and sufficient for many use cases.

**A dedicated model server.** Systems such as Triton Inference Server are optimised for serving models efficiently, with features such as dynamic batching, concurrent model execution and GPU support. They are particularly useful for deep learning models and high throughput.

**A serving platform on Kubernetes.** KServe and similar platforms provide standard interfaces for deploying models on Kubernetes, with autoscaling, canary rollouts and support for multiple frameworks. The KServe documentation describes these capabilities.

**A distributed serving framework.** Ray Serve and similar frameworks allow complex inference pipelines, where several models and processing steps are composed, to scale across clusters.

**Managed cloud services.** Cloud providers offer managed endpoints that handle infrastructure, scaling and monitoring.

Employers do not expect you to have used all of these. They expect you to understand the trade-offs: simplicity versus performance, control versus convenience, and the operational burden each option brings.

## Latency and Throughput

Latency is how long a single prediction takes; throughput is how many predictions a system can handle per second. Both matter, and they often pull in different directions.

For online inference, the latency budget is usually set by the calling system. A payment fraud check might have a strict budget for the whole decision, including network calls, feature retrieval and model execution. Engineers must measure where time goes, often finding that feature retrieval or preprocessing takes longer than the model itself.

Common techniques for improving latency and throughput include:

- **Model optimisation.** Using smaller models, quantisation, pruning or distillation where accuracy allows.
- **Runtime optimisation.** Using inference-optimised runtimes and compiled models.
- **Batching.** Grouping requests together to use hardware efficiently, at the cost of some latency.
- **Caching.** Storing predictions for repeated inputs, or precomputing predictions for common cases.
- **Hardware choices.** Using GPUs for large deep learning models, but CPUs for many classic models where GPUs add cost without benefit.

Being able to discuss percentile latency, such as the 95th or 99th percentile, rather than only averages, shows that you understand what users actually experience. The Google SRE books explain why tail latency matters for reliable services.

## Scaling and Resource Management

Online serving must handle variable load. Autoscaling adds or removes replicas based on metrics such as CPU use, request rate or queue length. Scaling to zero saves costs for rarely used models but introduces cold-start delays. GPU-based models are expensive to keep running and slow to start, which makes scaling decisions more consequential.

Kubernetes is a common foundation for serving at scale, and the Kubernetes documentation explains resource requests and limits, horizontal pod autoscaling and other concepts that affect serving performance. ML engineers who understand these concepts can work effectively with platform teams and avoid common problems, such as pods killed for exceeding memory limits when a large model loads.

## Rollout Strategies

Deploying a new model version carries risk. A model that performed well offline may behave differently on live traffic. Safe rollout strategies include:

- **Shadow deployment.** The new model receives copies of live requests and makes predictions that are logged but not used. This lets you compare predictions and performance without affecting users.
- **Canary release.** A small percentage of traffic goes to the new model, increasing gradually if metrics look healthy.
- **A/B testing.** Traffic is split between models to measure the effect on business outcomes with statistical rigour.
- **Blue-green deployment.** A full new environment is prepared and traffic is switched over, with the old environment kept ready for rollback.

Rollback should always be quick and well-rehearsed. Interviewers often ask how you would deploy a new model safely; a strong answer combines a rollout strategy with clear success metrics and an automatic or rapid rollback path.

## Monitoring Served Models

Once a model is serving, it needs monitoring at several levels.

**Service health.** Request rates, error rates, latency percentiles and resource use, as for any service.

**Input data.** Distributions of input features compared with training data, rates of missing or invalid values, and unexpected categories.

**Predictions.** Distribution of predictions over time; a sudden shift often signals a data problem.

**Model performance.** Accuracy or business metrics once ground truth becomes available, which may take days or months.

Logging inputs and predictions, with appropriate privacy safeguards, makes investigation possible when something goes wrong. Google's Rules of Machine Learning recommend logging features at serving time so they can be used to detect skew and to train future models.

## Reliability and Fallbacks

Models fail. Dependencies time out, feature stores become unavailable, a new model version produces errors. Well-designed serving systems have fallbacks: a simpler model, a rule-based default, a cached prediction or a graceful degradation of the user experience. The right fallback depends on the use case. For a recommendation widget, showing popular items is fine. For a fraud check, the fallback might be to route the transaction for manual review.

Designing fallbacks requires talking to product and business stakeholders about acceptable behaviour when the model is unavailable. Engineers who raise these questions early prevent painful incidents later.

## Security and Privacy

Serving endpoints are exposed to other systems and sometimes to the internet. They need authentication, authorisation, input validation and rate limiting. Models trained on personal data need protection against attacks that try to extract information about training data. Logging must respect data protection requirements under the GDPR, which may mean pseudonymising identifiers or limiting retention.

For language model applications, additional risks such as prompt injection and data leakage through outputs apply. Security reviews are increasingly part of the deployment process for ML systems.

## Cost Management

Serving costs can exceed training costs over a model's lifetime, especially for large models with heavy traffic. Engineers manage cost through model optimisation, appropriate hardware, autoscaling, batching, caching and by questioning whether online serving is necessary at all. Tagging resources by model and team allows costs to be attributed, which helps prioritise optimisation work.

A useful habit is to calculate the cost per thousand predictions for each model and compare it with the value the model creates. This makes trade-offs between accuracy and cost concrete.

## A Worked Example: Serving a Recommendation Model

Imagine a Dutch online retailer that wants to show personalised product recommendations on its homepage. The data science team has trained a model that scores products for each user based on browsing history and product attributes.

The first design question is whether recommendations can be precomputed. If they can be refreshed nightly, a batch job can compute the top products for each active user and write them to a fast key-value store. The homepage simply looks up the precomputed list. This is cheap, simple and fast.

If recommendations must reflect what the user browsed a minute ago, online inference is needed. The serving system receives a request, retrieves recent activity and user features, scores a set of candidate products and returns the top results within the page's latency budget. Candidate generation might use a fast retrieval step, with the model only ranking a few hundred candidates.

A hybrid is common: precompute candidates in batch, re-rank them online using fresh session information. The team rolls out the new system with a shadow deployment, then an A/B test measuring clicks and purchases, with popular products as a fallback if the service is unavailable.

Being able to walk through a design like this, explaining each trade-off, is exactly what system design interviews look for.

## How Employers Test Model Serving Skills

**System design interviews.** Design the serving system for a fraud model, recommender or search ranker. Expect questions on batch versus online, latency budgets, scaling, rollouts, monitoring and fallbacks.

**Practical exercises.** Wrap a trained model in an API, containerise it and explain how you would deploy it. Some employers ask candidates to optimise a slow inference service.

**Debugging scenarios.** Latency spiked after a deployment; predictions shifted after a data change; a pod keeps restarting. What do you check?

**Experience questions.** Tell us about a model you put into production. What went wrong, and what did you learn?

## What the Documentation and Research Offer

The KServe documentation describes standardised model serving on Kubernetes, including autoscaling, canary rollouts and inference protocols.

The Triton Inference Server documentation explains dynamic batching, concurrent model execution and multi-framework support for high-performance inference.

The Ray Serve documentation shows how to compose and scale inference pipelines.

The ONNX Runtime documentation explains how standard model formats and optimised runtimes improve inference performance.

The FastAPI documentation is a practical starting point for building simple model APIs in Python.

The Google SRE books cover service reliability, tail latency and alerting principles that apply directly to model serving.

Google's Rules of Machine Learning give practical guidance on training-serving skew, logging and deployment.

## Building Evidence

Train a modest model on a public dataset, package it with its preprocessing in a container, serve it through a FastAPI application, and then deploy it to a local Kubernetes cluster using a serving platform. Add metrics for latency and errors, load test it, try batching or an optimised runtime and measure the difference. Implement a canary rollout of a second model version and a rollback.

Write up the results, including latency percentiles before and after optimisation. A project like this gives you concrete answers for almost every serving question an interviewer might ask.

## Versioning and Reproducibility in Serving

Every prediction served in production should be traceable to a specific model version. When a customer complains about a decision, or a regulator asks how a score was produced, the team must be able to say which model, trained on which data with which code, made the prediction. That requires versioned model artefacts in a registry, deployment records showing which version served traffic at which time, and prediction logs that include the model version.

This traceability is particularly important in regulated sectors. Banks, insurers and healthcare organisations in the Netherlands work under supervisory expectations for model governance, and the EU AI Act sets requirements for logging and documentation for high-risk AI systems. ML engineers who build traceability into serving from the start save their organisations considerable effort later.

## Testing Before Deployment

Serving code deserves the same testing discipline as any other production software. Useful tests include unit tests for preprocessing, contract tests that check the API accepts and returns the expected formats, tests that compare predictions from the packaged model with predictions from the training environment on a fixed sample, and load tests that confirm latency targets are met under expected traffic.

The comparison test is particularly valuable. If the packaged model produces different predictions from the training notebook for the same inputs, something in packaging or preprocessing has gone wrong. Catching this before deployment prevents subtle skew. Interviewers are often impressed when candidates mention this test, because it shows awareness of a failure mode many teams discover only in production.

## Collaboration With Product and Platform Teams

Model serving sits at the boundary between data science, platform engineering and product development. Data scientists own model quality, platform teams own infrastructure, and product teams own the user experience. ML engineers often act as the connector, translating model requirements into infrastructure needs and product constraints into latency and reliability targets.

Strong communication is therefore part of the skill set. Being able to explain to a product manager why a model needs two hundred milliseconds, or to a platform engineer why a model needs a particular amount of memory, prevents misunderstandings that otherwise surface as incidents.

## Key Takeaways

- Model serving skills start with choosing between batch, online and streaming inference based on freshness needs.
- Package preprocessing with the model to avoid training-serving skew.
- Understand serving patterns, from simple APIs to dedicated model servers and Kubernetes platforms, and their trade-offs.
- Latency percentiles, scaling, safe rollouts, monitoring, fallbacks and cost management are core production skills.
- A deployed, load-tested and monitored portfolio project is strong evidence for ML engineering roles.

## Where to Start

Take a model you have trained, wrap it in an API, containerise it and measure its latency under load. Then add monitoring and a safe rollout.

When you are ready, browse machine learning engineering and MLOps roles that mention deployment and inference, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: data scientist moving to ML engineering) Should I start with batch or online serving?
Start with batch. It is simpler, cheaper and sufficient for many use cases. Learn online serving when a use case needs fresh predictions at request time.

### (Scenario: candidate preparing for system design) What do interviewers look for in a model serving design?
A clear choice between batch and online, a latency budget, scaling, safe rollout, monitoring of inputs and predictions, fallbacks and cost awareness.

### (Scenario: engineer choosing tools) Do I need KServe or Triton to serve models?
Not always. A simple FastAPI service in containers is enough for many models. Dedicated servers help with high throughput, GPUs and many models.

### (Scenario: engineer after a bad release) How can I deploy new models more safely?
Use shadow deployments or canary releases with clear success metrics, and make rollback quick and rehearsed.

### (Scenario: candidate without production experience) How can I show model serving skills?
Build a containerised model API, deploy it on a local cluster, load test it, add monitoring and demonstrate a canary rollout and rollback.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Should I start with batch or online serving?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Start with batch. It is simpler, cheaper and sufficient for many use cases. Learn online serving when a use case needs fresh predictions at request time."
      }
    },
    {
      "@type": "Question",
      "name": "What do interviewers look for in a model serving design?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A clear choice between batch and online, a latency budget, scaling, safe rollout, monitoring of inputs and predictions, fallbacks and cost awareness."
      }
    },
    {
      "@type": "Question",
      "name": "Do I need KServe or Triton to serve models?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Not always. A simple FastAPI service in containers is enough for many models. Dedicated servers help with high throughput, GPUs and many models."
      }
    },
    {
      "@type": "Question",
      "name": "How can I deploy new models more safely?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Use shadow deployments or canary releases with clear success metrics, and make rollback quick and rehearsed."
      }
    },
    {
      "@type": "Question",
      "name": "How can I show model serving skills?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Build a containerised model API, deploy it on a local cluster, load test it, add monitoring and demonstrate a canary rollout and rollback."
      }
    }
  ]
}
</script>
