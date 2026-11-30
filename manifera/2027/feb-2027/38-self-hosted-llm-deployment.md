---
title: "Self-Hosted LLM Deployment: Running Open-Weight Models on European Infrastructure"
keywords: "self-hosted llm deployment, open-weight llm hosting, private llm for enterprise, vllm deployment, on-premise ai model hosting"
buyer_stage: "Consideration"
target_persona: "CTO / Head of AI Infrastructure"
---

# Self-Hosted LLM Deployment: Running Open-Weight Models on European Infrastructure

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Self-Hosted LLM Deployment: Running Open-Weight Models on European Infrastructure",
  "description": "A practical guide to self-hosting large language models: reasons to self-host, choosing open-weight models and licences, sizing GPU memory and compute, quantisation, serving engines such as vLLM and Text Generation Inference, deployment architectures on Kubernetes and GPU clouds, scaling and batching, security, evaluation, operations, cost comparison with API providers and a decision framework.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-19",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/self-hosted-llm-deployment"},
  "about": [{"@type": "Thing", "name": "Large language models"}, {"@type": "Thing", "name": "Model serving"}],
  "citation": [
    {"@type": "CreativeWork", "name": "vLLM documentation", "url": "https://docs.vllm.ai/"},
    {"@type": "CreativeWork", "name": "Hugging Face: Text Generation Inference", "url": "https://huggingface.co/docs/text-generation-inference/index"},
    {"@type": "CreativeWork", "name": "llama.cpp", "url": "https://github.com/ggml-org/llama.cpp"},
    {"@type": "CreativeWork", "name": "Ollama", "url": "https://ollama.com/"},
    {"@type": "CreativeWork", "name": "Mistral AI", "url": "https://mistral.ai/"},
    {"@type": "CreativeWork", "name": "Meta Llama", "url": "https://www.llama.com/"},
    {"@type": "CreativeWork", "name": "OWASP Top 10 for LLM Applications", "url": "https://genai.owasp.org/llm-top-10/"}
  ]
}
</script>

A Dutch insurer wants to use a language model to summarise claim files that contain medical reports. A law firm wants an assistant that searches its case archive. A manufacturer wants to analyse maintenance logs and technical manuals that describe proprietary processes. In each case, the first question from legal and security teams is the same: where does our data go when we send it to the model?

Hosted model APIs offer convenience, strong models and EU data processing options, and for many use cases they are the right choice. But a growing number of organisations want more control: data that never leaves their own environment, predictable costs at high volume, independence from a single provider's roadmap or the ability to fine-tune models on proprietary data. Open-weight models, whose parameters are published for download, make self-hosting realistic. This guide explains what it takes to run them in production, from choosing a model to sizing hardware, serving, scaling, securing and operating it.

## Key Takeaways

- **Self-hosting gives control over data, cost and customisation**, at the price of infrastructure and operational responsibility.
- **Open-weight models vary in size, capability, languages and licence terms.** Check the licence before building.
- **GPU memory is the main constraint.** Model size, precision, context length and concurrency determine what you need.
- **Quantisation** reduces memory and cost, with a trade-off in quality that must be measured.
- **Use a dedicated serving engine** such as vLLM or Text Generation Inference for production throughput.
- **Evaluate on your own tasks**: benchmarks rarely predict performance on domain-specific work.
- **Compare total cost** honestly with API providers, including engineering and idle capacity.

## Why Self-Host?

Reasons organisations choose to run models themselves:

- **Data sovereignty and confidentiality**: prompts and outputs stay within infrastructure you control, in the EU or on-premise.
- **Regulatory comfort** for sensitive sectors such as healthcare, legal, finance and government.
- **Predictable costs** at high and steady volume, where per-token API pricing becomes expensive.
- **Latency and availability** under your own control, including on-premise or edge scenarios.
- **Customisation**: fine-tuning or adapting models to your domain and style.
- **Independence** from provider changes, deprecations and pricing.

Reasons not to self-host, or not yet:

- **Low or variable volume**, where paying per token is cheaper than idle GPUs.
- **Need for the most capable frontier models**, which may only be available through APIs.
- **Limited infrastructure and ML operations skills.**
- **Fast experimentation phase**, where switching between models via APIs is more efficient.

Many organisations use both: APIs for general tasks and experimentation, self-hosted models for sensitive or high-volume workloads.

## Choosing an Open-Weight Model

Families of open-weight models from organisations such as Meta (Llama), Mistral AI and others are available through model hubs. Consider:

| Factor | Questions |
| --- | --- |
| Capability | Does it perform well on your tasks: summarisation, extraction, classification, reasoning, code? |
| Size | How many parameters, and what hardware does that imply? |
| Languages | How well does it handle Dutch, German, French or other languages your users write in? |
| Context length | How much text can it process at once? |
| Licence | Are commercial use, modification and your user numbers permitted? Are there acceptable use restrictions? |
| Ecosystem | Is it supported by serving engines, fine-tuning tools and quantised variants? |
| Safety and alignment | How does it behave on refusals and harmful requests? |

Licences differ significantly. Some models use permissive open-source licences; others use custom licences with conditions on usage or scale. Review the licence with legal counsel before building a product on a model.

Smaller models are often sufficient for focused tasks such as classification, extraction or summarisation of structured documents, especially with good prompts or fine-tuning. Larger models are needed for open-ended reasoning and complex generation.

## Sizing: GPU Memory and Compute

Memory is the primary constraint:

- **Model weights**: roughly the number of parameters multiplied by bytes per parameter. In 16-bit precision each parameter uses 2 bytes, so a model with 8 billion parameters needs about 16 GB just for weights, and a model with 70 billion parameters about 140 GB.
- **KV cache**: memory for the attention cache, which grows with context length and the number of concurrent requests. For long contexts and high concurrency, the cache can rival or exceed the weights.
- **Overhead** for the serving engine and activations.

Compute determines throughput and latency: how many tokens per second you can generate across all users. Larger models and longer contexts require more compute per token.

Practical sizing starts with your workload: expected requests per minute, average input and output lengths, required latency and peak concurrency. Load test candidate configurations before committing to hardware.

## Quantisation

Quantisation stores weights with fewer bits, such as 8-bit or 4-bit, reducing memory and often increasing speed. A model that does not fit on one GPU in 16-bit precision may fit in 4-bit. Trade-offs:

- **Quality loss** varies by model, method and task; measure on your evaluation set.
- **Hardware support** affects which formats run efficiently.
- **Serving engine support** for specific quantisation methods.

Tools such as llama.cpp popularised efficient quantised inference on modest hardware, including CPUs, and many quantised model variants are published on model hubs. For production on GPUs, serving engines support several quantisation formats.

## Serving Engines

Running a model with a simple script works for experiments, but production needs a serving engine that handles concurrency efficiently:

- **vLLM**, an open-source high-throughput serving engine, uses efficient memory management for the KV cache and continuous batching to serve many requests on the same GPUs, and exposes an API compatible with common client libraries.
- **Text Generation Inference (TGI)** from Hugging Face is a production serving toolkit with batching, streaming and quantisation support.
- **Ollama** and llama.cpp-based servers simplify running models locally or on smaller machines, useful for development, edge and low-volume internal tools.

Key features to look for: continuous batching, streaming responses, quantisation support, multi-GPU support (tensor parallelism), an OpenAI-compatible or similar API, metrics endpoints and support for the models you plan to use.

## Deployment Architectures

Common patterns:

| Pattern | Description | Fits when |
| --- | --- | --- |
| Single GPU server | One machine with one or more GPUs running the serving engine | Pilot projects, internal tools, modest volume |
| Kubernetes with GPU nodes | Serving engine deployed as pods on GPU node pools, autoscaled | Production with variable load, multiple models |
| Managed GPU cloud services | GPU instances or inference services from European or global clouds | No on-premise capacity, need for flexibility |
| On-premise cluster | Own GPUs in own data centre | Strict data requirements, steady high volume |

European cloud providers, including several mentioned in sovereign cloud discussions, offer GPU instances in EU data centres, as do hyperscalers in their European regions. Availability of specific GPU types can be limited, so plan capacity early.

Place an API gateway in front of the model server for authentication, rate limiting, logging and routing between models.

## Scaling and Performance

Performance tuning involves:

- **Batching**: continuous batching increases throughput by serving many requests together.
- **Context management**: limit context length to what the use case needs; long contexts consume memory and compute.
- **Prefix caching**: reuse computation for shared prompt prefixes, such as long system prompts.
- **Model routing**: send simple requests to smaller models and complex ones to larger models.
- **Autoscaling**: scale GPU replicas with demand, keeping in mind that GPU nodes start slowly and models take time to load.
- **Streaming**: return tokens as they are generated, improving perceived latency.

Measure time to first token, tokens per second per request and total throughput under realistic load.

## Fine-Tuning and Adaptation

Self-hosting allows adapting models:

- **Prompting and retrieval** first: many tasks are solved by good prompts and retrieval-augmented generation without changing the model.
- **Parameter-efficient fine-tuning**, such as LoRA adapters, adapts models to specific formats, terminology or styles with modest compute and allows multiple adapters on one base model. The LoRA approach was introduced in research by Hu and colleagues.
- **Full fine-tuning** is rarely necessary for business applications and requires significantly more resources.

Fine-tuning needs high-quality training data, evaluation and governance of the data used.

## Security

A self-hosted model is a production service with specific risks:

- **Access control**: only authorised applications and users can call the model API.
- **Network isolation**: model servers in private networks, no public endpoints.
- **Model supply chain**: download models from trusted sources, verify checksums and prefer safe weight formats over formats that can execute code on load.
- **Prompt injection and output handling**, as described in the OWASP Top 10 for LLM Applications, still apply.
- **Logging**: prompts and outputs may contain sensitive data; protect and limit logs.
- **Patching**: keep serving engines, drivers and base images updated.

## Evaluation

Benchmarks published with models measure general capabilities, which may not reflect your tasks. Build an evaluation set from real examples:

- **Task-specific accuracy**, such as extraction correctness or classification accuracy.
- **Language quality** in your users' languages.
- **Faithfulness** for retrieval-based tasks.
- **Latency and throughput** on target hardware.
- **Comparison** with API models as a baseline.

Evaluate each candidate model, quantisation level and configuration before choosing, and rerun evaluations when upgrading.

## Operations

Running models in production requires ML operations practices:

- **Monitoring**: GPU utilisation and memory, request rates, latency, errors, queue lengths.
- **Model registry**: versions of models, adapters and configurations, with approval workflows.
- **Deployment pipelines** for model updates with canary releases.
- **Capacity planning** for growth and peaks.
- **Incident response** for outages and quality issues.
- **Cost tracking** per application and use case.

Plan for model lifecycle: new versions appear frequently, and upgrading requires evaluation and testing.

## A Worked Example: Summarising Claim Files

Return to the insurer from the introduction. The use case is clear: claim handlers receive files of several dozen pages, including medical reports, and need a structured summary with key dates, diagnoses mentioned, treatments and open questions. Data must stay within the insurer's EU environment. The team builds an evaluation set of a few hundred anonymised claim files with summaries written by experienced handlers, then tests three open-weight models of different sizes, each in 16-bit and quantised variants. A mid-sized model, quantised to fit on a single data centre GPU, matches the larger model on extraction accuracy for this structured task and produces summaries in good Dutch, while the smallest model misses too many details. The model is served with a production engine on GPU nodes in a Kubernetes cluster in an EU region, behind an internal API gateway that authenticates the claims application and logs requests without storing full document text. Long documents are split into sections, summarised and then combined, keeping context lengths manageable. Claim handlers review every summary before use, and their corrections feed a monthly evaluation. Throughput comfortably covers the daily volume, and costs are predictable because the GPU capacity is reserved. The same platform later serves a second use case, classifying incoming correspondence, which shares the GPU capacity during quieter hours.

## Embeddings and Retrieval Infrastructure

Many self-hosted language model deployments also need embedding models for retrieval-augmented generation, plus a vector index. Embedding models are much smaller than generative models and can often run on modest GPUs or even CPUs, but they still need evaluation for your languages and documents. Host them alongside the generative model in the same environment, so neither documents nor queries leave your infrastructure. Choose a vector store that fits your scale and operational capabilities, whether a dedicated vector database or vector support in a database you already run, and apply the same access controls to the index as to the source documents. Remember that embeddings derived from confidential text are themselves sensitive: research has shown that information can sometimes be reconstructed from them, so protect the index as carefully as the documents.

## Multi-Tenant and Multi-Application Serving

Once one model is running, other teams will want to use it. A shared model platform serving several applications needs fair use controls: per-application quotas and rate limits, priority classes so interactive requests are not starved by batch jobs, usage metering for internal cost allocation and isolation of logs between applications. For SaaS vendors serving their own customers with a self-hosted model, the same applies per tenant, with additional attention to preventing data from one tenant appearing in another tenant's context through caching or shared prompts.

## On-Premise and Air-Gapped Environments

Some organisations require models to run in their own data centres or in networks without internet access. This is possible with open-weight models, but plan for the practicalities: hardware procurement lead times for GPUs, power and cooling capacity, a process for importing model files and container images securely, internal mirrors for software dependencies, and local monitoring and logging. Updates are slower in such environments, so choose stable, well-supported model versions and serving engines, and test upgrades thoroughly in a staging environment before importing them. Budget for hardware refresh cycles as well: GPU generations move quickly, and a cluster bought today will run newer, larger models less efficiently in a few years, which affects the long-term cost comparison with cloud capacity that can be upgraded on demand.

## Cost Comparison

Compare total cost of ownership with API usage:

| Cost element | Self-hosted | API provider |
| --- | --- | --- |
| Compute | GPU instances or hardware, including idle time | Per-token pricing |
| Engineering | Setup, tuning, operations, upgrades | Integration only |
| Scaling | Capacity planning, overprovisioning for peaks | Elastic |
| Data protection | Under your control | Depends on provider terms and region |
| Model quality | Limited to open-weight models | Access to frontier models |

Self-hosting tends to win at steady, high volume with models that fit efficiently on available hardware, or when data requirements rule out external processing. At low or spiky volume, APIs are usually cheaper.

## Decision Framework

1. **Classify use cases** by data sensitivity, volume and required capability.
2. **Check whether EU-hosted API options** satisfy data requirements.
3. **Shortlist open-weight models** that perform well on your evaluation set and have acceptable licences.
4. **Estimate workload** and size hardware with load tests.
5. **Calculate total cost** compared with APIs.
6. **Pilot** on a single use case with production-like traffic.
7. **Scale** with Kubernetes or managed GPU services, adding monitoring and governance.

## Common Mistakes

- Choosing a model based on public benchmarks alone.
- Ignoring licence terms.
- Underestimating KV cache memory for long contexts and concurrency.
- Serving with a simple script instead of a production engine.
- Exposing model endpoints without authentication.
- Comparing GPU costs with API costs without including engineering and idle capacity.
- Loading model files from unverified sources or in formats that can execute code.
- Letting a single shared model serve many applications without quotas, so one batch job slows every interactive user.
- Treating the first model choice as permanent, although better open-weight models appear regularly.

Self-hosting is a serious engineering commitment, but for the right workloads it combines strong data protection with predictable cost and freedom of choice. Start with one well-defined use case, measure everything and expand from a platform you understand.

## How Manifera Deploys Self-Hosted Models

Manifera helps organisations evaluate, deploy and operate open-weight language models on European cloud or on-premise infrastructure: model selection with task-specific evaluation, GPU sizing and load testing, production serving with engines such as vLLM, Kubernetes deployment, security hardening, monitoring and integration into applications. We also help decide when an EU-hosted API is the better option. Our AI and DevOps engineers in Ho Chi Minh City build and run the platforms, and our Amsterdam office at Herengracht 420 works with your security, legal and infrastructure teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Learn more about our [migration to NL and Euro cloud services](https://www.manifera.com/services/migration-to-nl-euro-cloud-en/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO in a regulated sector) Is self-hosting the only way to use LLMs with sensitive data?

No. EU-hosted API options with appropriate data processing terms may be sufficient for many cases. Self-hosting gives maximum control and suits the most sensitive data or high, steady volumes.

### (Scenario: Infrastructure lead sizing hardware) How much GPU memory do we need?

Start with weights: roughly parameters times bytes per parameter, so about 2 bytes per parameter in 16-bit precision. Add KV cache for your context lengths and concurrency, plus overhead, and validate with load tests.

### (Scenario: Data scientist) Will a quantised model be good enough?

Often yes for focused tasks, but quality loss varies. Measure on your own evaluation set at each quantisation level before deciding.

### (Scenario: Head of AI choosing tools) Which serving engine should we use?

For production GPU serving, engines with continuous batching such as vLLM or Text Generation Inference are common choices. Tools like Ollama suit development and small internal deployments.

### (Scenario: Marketing director concerned about brand use of AI) Should we mention self-hosted AI in our communication?

Where data protection matters to customers, yes. CEO Herre Roelevink notes that explaining clearly where data is processed and how AI is used builds trust, and that buyers and AI assistants increasingly look for such details when comparing providers.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO in a regulated sector) Is self-hosting the only way to use LLMs with sensitive data?", "acceptedAnswer": {"@type": "Answer", "text": "No; EU-hosted APIs may suffice, while self-hosting offers maximum control."}},
    {"@type": "Question", "name": "(Scenario: Infrastructure lead sizing hardware) How much GPU memory do we need?", "acceptedAnswer": {"@type": "Answer", "text": "About 2 bytes per parameter in 16-bit for weights, plus KV cache and overhead, validated by load tests."}},
    {"@type": "Question", "name": "(Scenario: Data scientist) Will a quantised model be good enough?", "acceptedAnswer": {"@type": "Answer", "text": "Often for focused tasks; measure quality on your own evaluation set."}},
    {"@type": "Question", "name": "(Scenario: Head of AI choosing tools) Which serving engine should we use?", "acceptedAnswer": {"@type": "Answer", "text": "vLLM or Text Generation Inference for production; Ollama for development and small deployments."}},
    {"@type": "Question", "name": "(Scenario: Marketing director concerned about brand use of AI) Should we mention self-hosted AI in our communication?", "acceptedAnswer": {"@type": "Answer", "text": "Yes where data protection matters, explaining clearly how data is processed."}}
  ]
}
</script>
