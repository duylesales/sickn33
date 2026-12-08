---
Title: "LLM Inference Optimisation Skills: Making Large Language Models Fast and Affordable"
Keywords: llm inference optimisation, llm serving skills, quantisation, vllm, ai engineer jobs
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# LLM Inference Optimisation Skills: Making Large Language Models Fast and Affordable

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "LLM Inference Optimisation Skills: Making Large Language Models Fast and Affordable",
  "description": "A practical guide to LLM inference optimisation skills for AI and ML engineers: how generation works, latency and throughput metrics, KV cache, batching, quantisation, smaller models, serving engines, cost management and how employers test this expertise.",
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
  "datePublished": "2028-03-18",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/llm-inference-optimisation-skills"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Large language model inference"
    },
    {
      "@type": "Thing",
      "name": "Model optimisation"
    },
    {
      "@type": "Thing",
      "name": "AI engineering"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "vLLM documentation",
      "url": "https://docs.vllm.ai/"
    },
    {
      "@type": "CreativeWork",
      "name": "Hugging Face Text Generation Inference",
      "url": "https://huggingface.co/docs/text-generation-inference/index"
    },
    {
      "@type": "CreativeWork",
      "name": "NVIDIA TensorRT documentation",
      "url": "https://docs.nvidia.com/deeplearning/tensorrt/latest/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Llama.cpp",
      "url": "https://github.com/ggml-org/llama.cpp"
    },
    {
      "@type": "CreativeWork",
      "name": "QLoRA (arXiv)",
      "url": "https://arxiv.org/abs/2305.14314"
    },
    {
      "@type": "CreativeWork",
      "name": "LoRA paper (arXiv)",
      "url": "https://arxiv.org/abs/2106.09685"
    },
    {
      "@type": "CreativeWork",
      "name": "DistilBERT (arXiv)",
      "url": "https://arxiv.org/abs/1910.01108"
    },
    {
      "@type": "CreativeWork",
      "name": "Attention Is All You Need (arXiv)",
      "url": "https://arxiv.org/abs/1706.03762"
    },
    {
      "@type": "CreativeWork",
      "name": "FinOps Foundation",
      "url": "https://www.finops.org/"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "vLLM"
    },
    {
      "@type": "Thing",
      "name": "Text Generation Inference"
    },
    {
      "@type": "Thing",
      "name": "TensorRT"
    },
    {
      "@type": "Thing",
      "name": "llama.cpp"
    },
    {
      "@type": "Thing",
      "name": "Quantisation"
    },
    {
      "@type": "Thing",
      "name": "LoRA"
    },
    {
      "@type": "Organization",
      "name": "Hugging Face"
    }
  ]
}
</script>

Large language models have moved from research demos into products across Europe: customer service assistants, document search, coding tools, summarisation in hospitals and law firms, and internal knowledge assistants in banks and government agencies. Once a model is in production, a new set of questions appears. Why does each answer take several seconds? Why is the cloud bill so high? How many users can one GPU serve? Can we run a smaller model on our own infrastructure for data protection reasons?

Answering these questions is the work of LLM inference optimisation. Job descriptions for AI engineers, ML engineers and ML platform engineers increasingly mention it directly, with phrases such as "optimise LLM serving", "experience with vLLM or TGI", "quantisation" or "reduce inference costs". This guide explains the concepts and skills behind those phrases, the trade-offs involved, and how to demonstrate this expertise to employers.

## How LLM Generation Works

To optimise inference, you need to understand what happens during generation. The Transformer architecture, introduced in the paper "Attention Is All You Need", processes tokens using attention over previous tokens. Text generation with a decoder model happens in two phases.

**Prefill.** The model processes the entire prompt at once, computing internal representations for every prompt token. This phase is compute-heavy and parallelisable.

**Decode.** The model generates output tokens one at a time. Each new token depends on all previous tokens. This phase is typically limited by memory bandwidth rather than raw compute, because the model's weights must be read for every token generated.

To avoid recomputing attention over all previous tokens at each step, models store intermediate results in a key-value cache, usually called the KV cache. The KV cache grows with the length of the prompt and output and with the number of concurrent requests. Managing it efficiently is central to LLM serving performance.

## The Metrics That Matter

LLM inference performance is described with several metrics, and employers expect you to know them.

**Time to first token.** How long the user waits before the first output appears. This is dominated by prefill and queueing, and matters greatly for interactive applications.

**Time per output token, or inter-token latency.** How quickly subsequent tokens appear. This determines how fast text streams to the user.

**End-to-end latency.** Total time to produce a complete response.

**Throughput.** Total tokens generated per second across all requests, which determines how many users a given hardware setup can serve.

**Cost per token or per request.** The practical bottom line for most organisations.

These metrics trade off against each other. Batching many requests increases throughput but can increase latency for individual users. A good engineer understands which metric matters most for a given application: a chat assistant needs fast first tokens; a nightly batch summarisation job cares mainly about throughput and cost.

## Batching and Scheduling

Because the decode phase is limited by memory bandwidth, processing many requests together uses hardware much more efficiently than processing them one at a time. Simple static batching waits for a batch to fill and processes it together, but requests finish at different times, wasting capacity.

Continuous batching, implemented by modern serving engines, adds new requests to the batch as others finish, keeping the hardware busy. The vLLM documentation and the Hugging Face Text Generation Inference documentation both describe continuous batching as a core feature. Understanding why it helps, and how it interacts with latency, is a common interview topic.

Scheduling policies also matter: how requests are prioritised, how long prompts are handled, and how to prevent one very long request from slowing others. Some systems separate prefill and decode work to manage these interactions.

## Memory Management and the KV Cache

The KV cache can consume a large share of GPU memory, limiting how many requests can be processed concurrently. Techniques to manage it include:

- **Paged memory management.** Allocating the KV cache in small blocks rather than large contiguous chunks, which reduces waste. vLLM's PagedAttention is the best-known implementation.
- **Prefix caching.** Reusing KV cache entries for shared prompt prefixes, such as a long system prompt used by every request. This can greatly reduce prefill work for applications with standard instructions or shared documents.
- **Limiting context length.** Setting sensible maximum prompt and output lengths for the application.
- **Cache quantisation.** Storing the KV cache in lower precision to save memory.

Engineers who can explain how prompt design affects KV cache use, for example by placing stable instructions at the start of the prompt to benefit from prefix caching, connect application design with infrastructure performance.

## Quantisation

Quantisation reduces the numerical precision of model weights, and sometimes activations, from 16-bit floating point to 8-bit or 4-bit formats. This shrinks memory requirements, allows larger models to fit on smaller hardware, and often speeds up inference because less data must be read from memory.

The trade-off is potential quality loss. Modern quantisation methods often preserve quality well, but the impact varies by model, method and task. The QLoRA paper, for example, showed that 4-bit quantised base models could be fine-tuned effectively with low-rank adapters, which contributed to wider use of low-precision models.

The key skill is not knowing every quantisation format but evaluating the trade-off: measuring quality on your own task-specific evaluation set before and after quantisation, rather than assuming that general benchmarks transfer.

## Smaller and Specialised Models

Often the most effective optimisation is using a smaller model. Many tasks, such as classification, extraction, routing or summarisation of a specific document type, can be handled by smaller models, especially when fine-tuned. Techniques include:

- **Distillation.** Training a smaller model to imitate a larger one. DistilBERT demonstrated this idea for encoder models, and similar approaches are used for generative models.
- **Fine-tuning with adapters.** Low-rank adaptation, described in the LoRA paper, lets teams specialise a model cheaply and serve multiple adapters on one base model.
- **Routing.** Sending simple requests to a small model and complex ones to a larger model.
- **Non-generative alternatives.** Using a classifier or retrieval system for parts of a task where generation is unnecessary.

Employers value engineers who ask, "Do we need the largest model for this?" and can back the answer with evaluation results.

## Speculative Decoding and Other Techniques

Speculative decoding uses a small draft model to propose several tokens, which the large model then verifies in one step. When the draft model's guesses are often correct, this speeds up generation without changing output quality. Other techniques include optimised attention kernels, tensor and pipeline parallelism for models too large for one GPU, and compiled inference engines such as those built with NVIDIA TensorRT.

You do not need to implement these techniques yourself, but you should understand what they do and when serving engines use them, so you can choose and configure the right tools.

## Serving Engines and Deployment Options

Several open-source serving engines are widely used:

- **vLLM**, known for PagedAttention and continuous batching.
- **Text Generation Inference** from Hugging Face, with support for many open models and production features.
- **TensorRT-based stacks** for highly optimised inference on NVIDIA hardware.
- **llama.cpp** and related tools for running quantised models efficiently on CPUs and consumer hardware.

Organisations also use hosted APIs from model providers and cloud platforms. The choice between self-hosting and APIs depends on data protection requirements, cost at scale, latency needs, model availability and team capacity. In Europe, data residency and GDPR considerations sometimes push organisations towards self-hosting or EU-hosted services, which increases demand for inference optimisation skills.

## Cost Management

LLM inference can be expensive. Cost management combines technical and organisational measures: choosing appropriately sized models, using quantisation, caching responses for repeated questions, using prefix caching, limiting output length, batching offline workloads, and monitoring cost per request by feature and team. The FinOps Foundation's practices of visibility, accountability and optimisation apply directly.

A practical habit is to estimate cost per thousand requests for each feature and compare alternatives. This turns abstract optimisation into decisions product teams can understand.

## Evaluation Before Optimisation

Every optimisation risks changing model behaviour. Before quantising, switching models or changing serving settings, teams need a reliable evaluation set that reflects real usage, with automatic metrics and, where needed, human review. Without this, an optimisation that saves money may quietly reduce answer quality.

Engineers who insist on evaluation before and after every change are valued highly, because they protect the product while improving efficiency.

## A Worked Example: An Internal Knowledge Assistant

Consider a Dutch insurer that has built an internal assistant answering employees' questions about policies, using retrieval-augmented generation with a hosted model. Usage has grown, costs are rising and some answers take too long. The team is asked to optimise.

They start by measuring: time to first token, total latency, tokens per request and cost per request, broken down by query type. They find that every request includes a long system prompt and several retrieved documents, and that many questions are simple lookups.

Their plan has several steps. Restructure prompts so the stable system prompt comes first and can benefit from prefix caching. Reduce the number and length of retrieved passages after testing that answer quality holds. Route simple lookup questions to a smaller self-hosted model served with vLLM on EU infrastructure, using a quantised version that performs well on their evaluation set. Keep the larger model for complex questions. Cap output length where long answers are not needed.

Each change is evaluated on a test set of real questions with expected answers, and rolled out gradually. The result is lower cost per request and faster responses, with quality monitored continuously. Describing an optimisation like this, step by step and with evaluation at each stage, is exactly what interviewers want to hear.

## How Employers Test These Skills

**Conceptual questions.** Explain prefill and decode, the KV cache, continuous batching, quantisation trade-offs, and time to first token versus throughput.

**Design questions.** Design the serving setup for a chat assistant with a given number of users and latency targets, or reduce the cost of an existing LLM feature.

**Practical exercises.** Deploy an open model with a serving engine, benchmark it, and try optimisations.

**Judgement questions.** When would you self-host rather than use an API? How would you decide whether a quantised model is good enough?

## Documentation Worth Studying

The vLLM documentation explains PagedAttention, continuous batching, prefix caching and deployment options.

The Hugging Face Text Generation Inference documentation describes a production-grade serving stack for open models.

The NVIDIA TensorRT documentation covers optimised inference on NVIDIA GPUs.

The llama.cpp repository shows how quantised models can run efficiently on CPUs and modest hardware.

The papers on the Transformer architecture, LoRA, QLoRA and DistilBERT explain the foundations of attention, adapter-based fine-tuning, low-precision training and distillation.

The FinOps Foundation describes practices for managing cloud costs that apply to GPU-heavy LLM workloads.

## Building Evidence

Choose a small open model. Serve it with two configurations, such as full precision and quantised, using a serving engine. Build a small evaluation set for a specific task and measure quality, time to first token, throughput and memory use for each configuration under simulated load. Experiment with prompt structure to benefit from prefix caching. Document the trade-offs in a short report with charts.

This kind of benchmark report is persuasive because it shows both technical skill and judgement about trade-offs.

## Hardware Choices and Their Trade-Offs

Hardware selection has a large effect on LLM inference cost and performance. GPUs with more memory can hold larger models and bigger KV caches, allowing more concurrent requests. Memory bandwidth strongly affects decode speed. For smaller or quantised models, CPUs or modest GPUs may be sufficient, particularly for batch workloads or low traffic.

Engineers should be able to reason about whether a model fits in memory at a given precision, how much memory remains for the KV cache, and what that implies for concurrency. A rough calculation, such as estimating weight memory from parameter count and bytes per parameter, helps decide whether a model needs one GPU, several GPUs with tensor parallelism, or can run quantised on smaller hardware. Interviewers sometimes ask candidates to do this calculation aloud.

Availability matters too. High-end GPUs can be scarce or expensive in some cloud regions, and European organisations with data residency requirements may have fewer options. Designing systems that can run on more than one hardware type gives organisations flexibility.

## Caching Beyond the KV Cache

Several other caching layers can reduce load. Response caching stores complete answers for frequently asked questions, which works well for internal assistants where many users ask similar things. Semantic caching retrieves a stored answer when a new question is sufficiently similar to a previous one, though it needs careful thresholds to avoid returning wrong answers. Embedding caches avoid recomputing embeddings for documents that have not changed in retrieval-augmented systems.

Each cache introduces questions about freshness and correctness. Cached answers can become outdated when underlying documents change, so invalidation must be designed alongside the cache. Engineers who consider these issues show production maturity.

## Observability for LLM Serving

Monitoring LLM serving combines classic service metrics with model-specific ones. Teams track request rates, error rates, time to first token, inter-token latency, tokens per request, queue lengths, GPU memory and utilisation, cache hit rates and cost. They also monitor quality signals, such as user feedback, automated evaluation scores on sampled traffic and rates of refusals or fallback answers.

Dashboards that combine these metrics let teams see the effect of each optimisation and catch regressions quickly. For example, a change that increases throughput but sharply increases time to first token for long prompts may be unacceptable for a chat product. Without observability, such trade-offs go unnoticed until users complain.

## The Role in the Job Market

Inference optimisation skills are in demand in several kinds of organisations: companies building AI products on open models, enterprises self-hosting models for data protection reasons, cloud and infrastructure providers, and research labs that need efficient evaluation at scale. In the Netherlands, such roles appear in Amsterdam's scale-ups, in large financial and public organisations building internal assistants, and in high-tech companies around Eindhoven. Titles vary: AI engineer, ML engineer, ML platform engineer, inference engineer or applied scientist. Reading the responsibilities is the best way to identify roles that involve this work.

## Common Mistakes in LLM Optimisation

Teams new to LLM serving often repeat the same mistakes. They optimise without a baseline, so they cannot tell whether a change helped. They focus on average latency while users suffer from slow tail requests. They quantise or switch models based on public benchmarks without testing on their own tasks. They send very long prompts with redundant context because nobody measured token counts. And they forget that output length drives decode time, so a model allowed to write long answers will always feel slow.

Avoiding these mistakes is simple in principle: measure first, change one thing at a time, evaluate quality on real tasks and watch the full latency distribution. Candidates who describe this disciplined approach stand out in interviews.

## Key Takeaways

- LLM inference optimisation starts with understanding prefill, decode and the KV cache.
- Know the key metrics: time to first token, inter-token latency, throughput and cost per request.
- Continuous batching, KV cache management, quantisation, smaller models and routing are the main levers.
- Always evaluate quality on task-specific data before and after optimisation.
- A benchmark report comparing configurations on quality, latency and cost is strong evidence for AI engineering roles.

## Where to Start

Deploy a small open model with a serving engine, measure its latency and throughput, and compare a quantised version on a task-specific evaluation set.

When you are ready, browse AI engineering, ML platform and LLM roles across the Netherlands and Europe, filtered by distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: AI engineer facing slow responses) What is the first thing to measure when an LLM feature is slow?
Measure time to first token, inter-token latency and total latency, and break them down by prompt length, output length and queueing, before changing anything.

### (Scenario: team worried about quality) Does quantisation always reduce quality?
Not always noticeably, but the impact varies by model, method and task. Measure on your own evaluation set before deploying.

### (Scenario: organisation weighing options) When should we self-host an LLM instead of using an API?
Consider self-hosting when data protection, cost at scale, latency or model control matter enough to justify the operational effort.

### (Scenario: candidate preparing for interviews) What is continuous batching?
It adds new requests to a running batch as others finish, keeping hardware busy and increasing throughput compared with static batching.

### (Scenario: engineer building a portfolio) How can I show LLM inference skills?
Benchmark a small open model in different configurations on quality, latency, throughput and memory, and write up the trade-offs.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the first thing to measure when an LLM feature is slow?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Measure time to first token, inter-token latency and total latency, and break them down by prompt length, output length and queueing, before changing anything."
      }
    },
    {
      "@type": "Question",
      "name": "Does quantisation always reduce quality?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Not always noticeably, but the impact varies by model, method and task. Measure on your own evaluation set before deploying."
      }
    },
    {
      "@type": "Question",
      "name": "When should we self-host an LLM instead of using an API?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Consider self-hosting when data protection, cost at scale, latency or model control matter enough to justify the operational effort."
      }
    },
    {
      "@type": "Question",
      "name": "What is continuous batching?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "It adds new requests to a running batch as others finish, keeping hardware busy and increasing throughput compared with static batching."
      }
    },
    {
      "@type": "Question",
      "name": "How can I show LLM inference skills?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Benchmark a small open model in different configurations on quality, latency, throughput and memory, and write up the trade-offs."
      }
    }
  ]
}
</script>
