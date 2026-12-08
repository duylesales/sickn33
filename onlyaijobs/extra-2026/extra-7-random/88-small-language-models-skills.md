---
Title: "Small Language Models Skills: How to Build, Fine-Tune and Deploy Efficient Language Models"
Keywords: small language models skills, small language models jobs, fine-tuning small language models, slm deployment skills, efficient llm engineering
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# Small Language Models Skills: How to Build, Fine-Tune and Deploy Efficient Language Models

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Small Language Models Skills: How to Build, Fine-Tune and Deploy Efficient Language Models",
  "description": "A skills guide to small language models: what they are, why organisations use them, when to choose small versus large models, core skills in model selection, distillation, fine-tuning with LoRA and QLoRA, quantisation, evaluation, on-device and edge deployment, serving, retrieval, privacy and EU context, roles and how to build and demonstrate SLM skills.",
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
  "datePublished": "2028-06-05",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/small-language-models-skills"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Small language models"
    },
    {
      "@type": "Thing",
      "name": "Model efficiency"
    },
    {
      "@type": "Thing",
      "name": "AI engineering"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Phi-3 Technical Report (arXiv)",
      "url": "https://arxiv.org/abs/2404.14219"
    },
    {
      "@type": "CreativeWork",
      "name": "DistilBERT (arXiv)",
      "url": "https://arxiv.org/abs/1910.01108"
    },
    {
      "@type": "CreativeWork",
      "name": "LoRA paper (arXiv)",
      "url": "https://arxiv.org/abs/2106.09685"
    },
    {
      "@type": "CreativeWork",
      "name": "QLoRA (arXiv)",
      "url": "https://arxiv.org/abs/2305.14314"
    },
    {
      "@type": "CreativeWork",
      "name": "Llama.cpp",
      "url": "https://github.com/ggml-org/llama.cpp"
    },
    {
      "@type": "CreativeWork",
      "name": "ONNX Runtime",
      "url": "https://onnxruntime.ai/docs/"
    },
    {
      "@type": "CreativeWork",
      "name": "Hugging Face Documentation",
      "url": "https://huggingface.co/docs"
    },
    {
      "@type": "CreativeWork",
      "name": "vLLM documentation",
      "url": "https://docs.vllm.ai/"
    },
    {
      "@type": "CreativeWork",
      "name": "Llama 2 paper (arXiv)",
      "url": "https://arxiv.org/abs/2307.09288"
    },
    {
      "@type": "CreativeWork",
      "name": "NVIDIA TensorRT documentation",
      "url": "https://docs.nvidia.com/deeplearning/tensorrt/latest/index.html"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Knowledge distillation"
    },
    {
      "@type": "Thing",
      "name": "LoRA"
    },
    {
      "@type": "Thing",
      "name": "Quantisation"
    },
    {
      "@type": "Thing",
      "name": "Edge AI"
    },
    {
      "@type": "Thing",
      "name": "Model serving"
    },
    {
      "@type": "Thing",
      "name": "Retrieval-augmented generation"
    }
  ]
}
</script>

Much public attention in AI goes to the largest language models, with hundreds of billions of parameters and impressive general capabilities. But many organisations are discovering that for specific tasks, smaller models can be cheaper, faster, more private and easier to control, while performing well enough or even better after targeted fine-tuning. Small language models, often abbreviated SLMs, can run on a single GPU, a laptop, a phone or an industrial edge device. They make AI feasible where large models are too expensive, too slow or impossible to use because data cannot leave a device or a company's infrastructure.

As a result, skills in selecting, adapting, optimising and deploying small language models are increasingly valuable for AI engineers and ML engineers. This guide explains what small language models are, why organisations use them, which skills matter, how to evaluate and deploy them, and how to build and demonstrate expertise.

## What Small Language Models Are

There is no strict definition of "small". In practice, the term usually refers to language models that are much smaller than frontier models, often ranging from tens of millions to several billion parameters, and that can run on modest hardware. Examples include compact encoder models used for classification and retrieval, distilled versions of larger models, and families of small decoder models released by research labs and companies. Microsoft's Phi-3 technical report, for example, described small models trained with carefully curated data that perform well on many benchmarks relative to their size. Earlier work such as DistilBERT showed that knowledge distillation can produce much smaller models that retain much of the performance of their larger teachers.

Open model families often include several sizes, allowing practitioners to choose the right trade-off between capability and cost. Meta's Llama 2 paper, for instance, described models of different sizes released for research and commercial use under specific licence terms.

## Why Organisations Use Small Language Models

**Cost.** Smaller models require less compute for inference, which matters at high volumes. Serving a small model for millions of requests can be far cheaper than calling a large model API.

**Latency.** Small models respond faster, which is important for interactive applications, real-time processing and agent workflows with many model calls.

**Privacy and data sovereignty.** Small models can run on an organisation's own infrastructure or on devices, so sensitive data does not need to be sent to external providers. This is attractive for organisations subject to strict data protection requirements under the GDPR or sector rules.

**Control.** Organisations can fine-tune, version and audit small models more easily than proprietary large models accessed via APIs.

**Edge and offline use.** Small models can run on phones, laptops, vehicles, industrial equipment and other devices without reliable internet connectivity.

**Sustainability.** Smaller models generally consume less energy per request.

**Specialisation.** A small model fine-tuned for a specific task, such as classifying support tickets or extracting fields from invoices, can match or outperform a general large model on that task.

## When to Choose Small Versus Large Models

Small models are not always the right choice. Large models are better for open-ended tasks requiring broad knowledge and complex reasoning, for tasks with little training data where strong zero-shot or few-shot performance is needed, and for rapid prototyping.

Small models shine for well-defined tasks with clear inputs and outputs, such as classification, extraction, routing, summarisation of specific document types and domain-specific question answering; for high-volume or latency-sensitive applications; where data must stay on premises or on device; and where training data or a larger model can be used to teach the small model.

A common pattern is to prototype with a large model, collect examples and evaluate quality, then use the data and possibly the large model's outputs to fine-tune or distil a small model for production. Another pattern is routing: a small model handles most requests, and difficult cases are escalated to a large model.


## Core Skills

**Model selection.** Knowing the landscape of small models, their architectures, sizes, training data, languages supported and licences. For applications in the Netherlands, support for Dutch can be an important criterion, and performance in Dutch may differ substantially between models. Licences vary, and some impose restrictions on commercial use, so reading them carefully is part of the job.

**Knowledge distillation.** Training a small student model to imitate a larger teacher, using the teacher's outputs or internal representations. Distillation can transfer much of the teacher's capability for specific tasks.

**Fine-tuning.** Adapting a pre-trained model to a task or domain. Full fine-tuning updates all parameters; parameter-efficient fine-tuning updates a small number. LoRA, low-rank adaptation, introduced by Hu and colleagues, adds small trainable matrices to model layers and dramatically reduces memory requirements. QLoRA, introduced by Dettmers and colleagues, combines LoRA with quantisation of the base model, making it possible to fine-tune relatively large models on a single GPU. Understanding these methods, their hyperparameters and their trade-offs is essential.

**Data preparation.** Fine-tuning quality depends heavily on data. Skills include collecting and cleaning task examples, generating synthetic training data with larger models while checking quality and licence terms, formatting instruction data, and avoiding leakage between training and evaluation sets.

**Quantisation.** Reducing the precision of model weights, for example from 16-bit to 8-bit or 4-bit, to reduce memory and speed up inference. Different methods exist for post-training quantisation and quantisation-aware training, with varying effects on quality.

**Pruning and other compression.** Removing less important weights or components to reduce model size.

**Efficient inference and serving.** Using optimised runtimes and serving frameworks. For local and edge deployment, llama.cpp is a widely used C and C++ implementation for running language models efficiently on CPUs and various hardware, and ONNX Runtime provides cross-platform inference acceleration. For server deployments, serving engines such as vLLM offer high-throughput inference with techniques such as efficient memory management for attention, and NVIDIA's TensorRT provides optimisation for NVIDIA GPUs.

**Evaluation.** Building task-specific evaluation sets and comparing small models with larger baselines on quality, latency, memory, cost and robustness.

## Evaluation: The Most Important Skill

Choosing and optimising small models is only as good as the evaluation behind it. Public benchmarks give a rough indication but often do not reflect your task, domain or language. Build an evaluation set from real or realistic examples, with expected outputs or quality criteria. Measure task metrics such as accuracy, F1 or exact match for extraction, and human or model-based ratings for generation. Measure latency, throughput and memory on the target hardware. Test robustness with unusual inputs, long documents, typos and adversarial prompts. Compare against a large model baseline and a simple non-LLM baseline where applicable. Evaluate after each change: fine-tuning, quantisation and runtime changes can all affect quality.

Document results in a way that decision-makers understand: "The fine-tuned 3-billion-parameter model achieves extraction accuracy within two percentage points of the large API model, at a fraction of the cost per thousand documents, and runs on our own servers."

## Deployment Patterns

**On-device.** Models run on phones, laptops or embedded devices. Challenges include memory limits, battery use, heat and model updates. Quantisation and efficient runtimes are essential.

**Edge servers.** Models run on local servers in factories, hospitals, stores or vehicles, close to where data is generated, reducing latency and data transfer.

**Private cloud or on-premises.** Models run in an organisation's own data centre or private cloud, keeping data within its control. Serving engines and GPU optimisation matter here.

**Hybrid routing.** A small model handles most requests locally or cheaply, and complex cases are routed to a larger model. Designing the routing logic and fallback requires careful evaluation.

Each pattern requires MLOps practices: versioning, monitoring, updates, rollback and security.

## Small Models With Retrieval

Small models have limited knowledge stored in their parameters. Combining them with retrieval, providing relevant documents in the prompt, can compensate for this and keep answers grounded in up-to-date information. Retrieval-augmented generation with small models is a powerful pattern for domain-specific assistants that must run on private infrastructure. Skills include building good retrieval pipelines, chunking documents, choosing embedding models, which are often small models themselves, and evaluating retrieval and generation separately.

Small models have shorter effective context windows and weaker reasoning over long contexts than large models, so retrieval quality and concise context become even more important.

## Privacy, Licensing and EU Context

Running small models on your own infrastructure can simplify data protection compliance, since personal data does not need to be sent to external providers. However, the GDPR still applies to processing on your own systems, and training or fine-tuning on personal data requires a lawful basis, minimisation and security.

Model licences deserve attention. Open model licences vary widely, from permissive licences to licences with restrictions on use cases, user numbers or redistribution. Engineers should check licences before using models commercially and involve legal colleagues where needed. Under the EU AI Act, providers of general-purpose AI models have specific obligations, and organisations that fine-tune or integrate models should understand how their role is defined.

## Roles That Use Small Language Model Skills

- **AI engineers** building cost-efficient or private LLM applications.
- **ML engineers** responsible for fine-tuning, optimisation and serving.
- **Edge AI and embedded engineers** deploying models on devices and industrial equipment.
- **MLOps and platform engineers** running model serving infrastructure.
- **Research engineers** working on efficient models, distillation and compression.

Sectors with strong interest include healthcare, finance, government, legal services, manufacturing, automotive and consumer electronics, all of which have privacy, latency or cost constraints that favour small models. The Netherlands has a strong high-tech and semiconductor sector, where efficient AI on specialised hardware is a growing topic.

## Building Your Skills

1. **Foundations:** transformers, tokenisation, training and evaluation of language models.
2. **Hands-on with small models:** run several small models locally and compare their behaviour on your tasks, including in Dutch if relevant.
3. **Fine-tuning:** fine-tune a small model on a task dataset using LoRA or QLoRA, with tools from the Hugging Face ecosystem.
4. **Distillation:** generate training data with a larger model and distil it into a smaller one, evaluating the result carefully.
5. **Quantisation and runtimes:** quantise a model and run it with llama.cpp or ONNX Runtime, measuring quality, speed and memory.
6. **Serving:** deploy a model with a serving engine such as vLLM and load test it.
7. **Evaluation discipline:** build robust evaluation sets and report trade-offs clearly.

## Portfolio Project Ideas

- **Task-specific SLM:** fine-tune a small model to classify or extract information from a type of document, such as invoices or support tickets, and compare with a large model on accuracy, latency and cost.
- **Dutch-language SLM evaluation:** compare several small models on a Dutch task, analyse strengths and weaknesses, and fine-tune the most promising one.
- **On-device assistant:** quantise a small model and run a simple assistant on a laptop or single-board computer, documenting performance.
- **Hybrid routing system:** build a router that sends easy requests to a small model and hard ones to a large model, and measure cost savings and quality.

Document your methodology, evaluation and trade-offs clearly, and publish code where possible.

## Interview Preparation

Expect questions such as "When would you choose a small model over a large one?", "How does LoRA work, and why is it efficient?", "What happens to model quality when you quantise to 4 bits?", "How would you evaluate whether a fine-tuned small model is ready for production?" or "How would you serve a model to thousands of users with low latency?". Strong answers combine technical understanding with cost, latency, privacy and evaluation considerations.

## Common Mistakes

- **Trusting public benchmarks** without task-specific evaluation.
- **Ignoring licences** of open models.
- **Fine-tuning on poor-quality data,** including unchecked synthetic data.
- **Evaluating before quantisation only,** missing quality loss after optimisation.
- **Underestimating serving complexity:** throughput, memory and monitoring.
- **Using a small model where a large one is clearly needed,** or vice versa.
- **Forgetting language coverage,** for example poor performance in Dutch.

## A Worked Example: Document Classification at an Insurer

Consider a Dutch insurer that receives large volumes of emails and documents from customers, which must be classified and routed to the right department. The team prototypes with a large language model via an external API. Quality is good, but costs at full volume would be high, and the privacy officer has concerns about sending customer documents to an external provider.

An AI engineer collects several thousand historical documents with their correct categories, after checking the legal basis and removing unnecessary personal data. They use the large model to label additional ambiguous examples, which domain experts review. They then fine-tune a small multilingual model with LoRA on the combined dataset. On a held-out test set reviewed by experts, the fine-tuned small model reaches accuracy close to the large model and handles Dutch-language documents well. After quantisation, it runs on the insurer's own GPU servers with low latency.

The team adds a confidence threshold: documents with low confidence are sent to human reviewers. They monitor accuracy weekly using a sample of human-reviewed documents and retrain periodically. The result is a system that is cheaper, faster and keeps data within the insurer's infrastructure.

This example shows the typical workflow: prototype with a large model, collect and review data, fine-tune and evaluate a small model, optimise for deployment, and add human oversight and monitoring.

## Keeping Up With a Fast-Moving Field

New small models, fine-tuning methods and runtimes appear frequently. Follow model releases and technical reports, read papers on efficient training and inference, and test new models on your own evaluation sets rather than relying on announcements. Hugging Face's model hub and documentation are a practical starting point for exploring available models and tools. Keep your evaluation sets and pipelines reusable, so that you can quickly compare new models when they appear.

## Cost Estimation Skills

Decisions about small versus large models often come down to cost, so the ability to estimate costs credibly is valuable. For API-based large models, cost depends on the number of requests, input and output tokens per request and the provider's prices. For self-hosted small models, cost depends on hardware or cloud GPU prices, utilisation, throughput per GPU, engineering effort for deployment and maintenance, and energy. A fair comparison includes all of these, plus the cost of fine-tuning and evaluation. Engineers who can build a simple, transparent cost model, test its assumptions with load tests and explain the results to finance and product colleagues are well placed to influence architecture decisions.

## Security Considerations

Self-hosting small models moves security responsibility to your organisation. Engineers need to secure model files and serving endpoints, control access, keep runtimes and dependencies updated, and protect against prompt injection and data leakage in applications. Downloaded model weights should come from trusted sources and be verified, since compromised files are a supply chain risk.

## Key Takeaways

- Small language models skills help organisations build AI that is cheaper, faster, more private and easier to control for specific tasks.
- Learn model selection, distillation, fine-tuning with LoRA and QLoRA, quantisation and efficient serving with tools such as llama.cpp, ONNX Runtime and vLLM.
- Task-specific evaluation on quality, latency, memory and cost is the most important skill, especially after each optimisation step.
- Combine small models with retrieval and hybrid routing, and pay attention to licences, Dutch language coverage, the GDPR and the AI Act.
- Demonstrate skills with projects that compare small and large models and document trade-offs clearly.

## Where to Start

Pick a well-defined text task you know, evaluate a large model and two small models on 100 labelled examples, then fine-tune the most promising small model with LoRA and compare again.

To see which employers in the Netherlands look for efficient LLM and edge AI skills, browse [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs), free and without an account.

## Frequently Asked Questions

### (Scenario: AI engineer comparing options) When should I use a small language model instead of a large one?
For well-defined, high-volume or latency-sensitive tasks, when data must stay on your infrastructure or device, or when cost matters, provided that a fine-tuned small model meets your quality requirements on a realistic evaluation set.

### (Scenario: ML engineer learning fine-tuning) Which fine-tuning methods should I learn for small language models?
Start with full fine-tuning on small models to understand the basics, then parameter-efficient methods such as LoRA and QLoRA, plus instruction tuning and distillation from larger models.

### (Scenario: team deploying on edge devices) How do we make a language model run on a laptop or edge device?
Choose a small model, apply quantisation, use an efficient runtime such as llama.cpp or ONNX Runtime, and measure latency, memory use and quality on the target hardware.

### (Scenario: product manager worried about quality) Do small language models give worse answers?
On broad, open-ended tasks they usually do. On specific, well-defined tasks, a fine-tuned small model can match or exceed general large models. Always compare on your own evaluation set.

### (Scenario: candidate building a portfolio) How can I show small language model skills?
Fine-tune a small model for a specific task, compare it with a larger model on quality, latency and cost, quantise and deploy it, and document trade-offs and evaluation clearly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "When should I use a small language model instead of a large one?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "For well-defined, high-volume or latency-sensitive tasks, when data must stay on your infrastructure or device, or when cost matters, provided that a fine-tuned small model meets your quality requirements on a realistic evaluation set."
      }
    },
    {
      "@type": "Question",
      "name": "Which fine-tuning methods should I learn for small language models?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Start with full fine-tuning on small models to understand the basics, then parameter-efficient methods such as LoRA and QLoRA, plus instruction tuning and distillation from larger models."
      }
    },
    {
      "@type": "Question",
      "name": "How do we make a language model run on a laptop or edge device?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Choose a small model, apply quantisation, use an efficient runtime such as llama.cpp or ONNX Runtime, and measure latency, memory use and quality on the target hardware."
      }
    },
    {
      "@type": "Question",
      "name": "Do small language models give worse answers?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "On broad, open-ended tasks they usually do. On specific, well-defined tasks, a fine-tuned small model can match or exceed general large models. Always compare on your own evaluation set."
      }
    },
    {
      "@type": "Question",
      "name": "How can I show small language model skills?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Fine-tune a small model for a specific task, compare it with a larger model on quality, latency and cost, quantise and deploy it, and document trade-offs and evaluation clearly."
      }
    }
  ]
}
</script>
