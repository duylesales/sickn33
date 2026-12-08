---
Title: "LLM Engineer Interview Questions: Prompting, RAG, Fine-Tuning, Evaluation and Serving"
Keywords: llm engineer interview questions, large language model interview, rag interview questions, genai engineer interview, llm system design interview
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# LLM Engineer Interview Questions: Prompting, RAG, Fine-Tuning, Evaluation and Serving

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "LLM Engineer Interview Questions: Prompting, RAG, Fine-Tuning, Evaluation and Serving",
  "description": "A guide to LLM engineer interview questions: language model fundamentals, prompting and structured outputs, retrieval-augmented generation, agents and tool use, fine-tuning including LoRA and QLoRA, evaluation, safety and security, serving and cost optimisation, and system design scenarios, with guidance on strong answers.",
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
  "datePublished": "2028-05-11",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/llm-engineer-interview-questions"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Large language models"
    },
    {
      "@type": "Thing",
      "name": "LLM engineering"
    },
    {
      "@type": "Thing",
      "name": "Machine learning interviews"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Attention Is All You Need (arXiv)",
      "url": "https://arxiv.org/abs/1706.03762"
    },
    {
      "@type": "CreativeWork",
      "name": "Retrieval-Augmented Generation (arXiv)",
      "url": "https://arxiv.org/abs/2005.11401"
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
      "name": "OWASP Top 10 for LLM Applications",
      "url": "https://owasp.org/www-project-top-10-for-large-language-model-applications/"
    },
    {
      "@type": "CreativeWork",
      "name": "LLM evaluation HELM",
      "url": "https://crfm.stanford.edu/helm/"
    },
    {
      "@type": "CreativeWork",
      "name": "OpenAI Evals",
      "url": "https://github.com/openai/evals"
    },
    {
      "@type": "CreativeWork",
      "name": "NeMo Guardrails",
      "url": "https://docs.nvidia.com/nemo/guardrails/latest/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Anthropic documentation",
      "url": "https://docs.anthropic.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Llama 2 paper (arXiv)",
      "url": "https://arxiv.org/abs/2307.09288"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Retrieval-augmented generation"
    },
    {
      "@type": "Thing",
      "name": "Prompt injection"
    },
    {
      "@type": "Thing",
      "name": "LoRA"
    },
    {
      "@type": "Thing",
      "name": "KV cache"
    },
    {
      "@type": "Thing",
      "name": "LLM evaluation"
    },
    {
      "@type": "Thing",
      "name": "Agents"
    }
  ]
}
</script>

LLM engineers build applications and systems on large language models: assistants, search and question answering, document processing, coding tools, agents and many domain-specific products. The role combines software engineering, machine learning and product thinking. Because the field is young and moves quickly, interviews vary widely between companies, but a common core of topics has emerged. Interviewers want to know whether you understand how language models work, how to build reliable systems around them, how to evaluate quality, how to manage cost and latency, and how to keep systems safe.

LLM engineer interview questions typically cover model fundamentals, prompting and structured outputs, retrieval-augmented generation, agents and tool use, fine-tuning, evaluation, safety and security, and serving and optimisation, plus system design scenarios. Strong candidates show practical judgement: they know when a simple prompt is enough, when retrieval or fine-tuning is needed, and how to measure whether a change actually helps.

This guide covers common questions by topic, with guidance on strong answers and practical scenarios.

## Model Fundamentals

**How does a decoder-only language model generate text?** It processes input tokens through transformer layers with causal self-attention, as introduced in "Attention Is All You Need," and outputs a probability distribution over the vocabulary for the next token. A token is selected according to a decoding strategy, appended to the input, and the process repeats until a stop condition is reached.

**What are tokens, and why do they matter for engineering?** Tokens are subword units that models process. Costs, context limits and latency are measured in tokens. Different languages and formats tokenise differently; for example, some languages and code may require more tokens for the same content, affecting cost and context usage.

**What do temperature, top-k and top-p control?** Temperature scales the probability distribution: lower values make outputs more deterministic, higher values more diverse. Top-k sampling restricts choices to the k most likely tokens; top-p, or nucleus sampling, restricts to the smallest set whose cumulative probability exceeds p. For extraction and classification, low temperature is usual; for creative tasks, higher.

**What is the context window, and what happens when content exceeds it?** The maximum number of tokens the model can process at once, including input and output. Content beyond the limit must be truncated, summarised, chunked or retrieved selectively. Even within the limit, models may use information in long contexts unevenly, so placement and relevance of information matter.

**What are pre-training, instruction tuning and preference tuning?** Pre-training teaches a model to predict text on large corpora. Instruction tuning trains it on examples of instructions and responses. Preference tuning, using methods such as reinforcement learning from human feedback or direct preference optimisation, aligns outputs with human preferences for helpfulness and safety. Papers such as the Llama 2 report describe these stages for open models.

## Prompting and Structured Outputs

**What makes a robust prompt for production?** Clear instructions, defined role and scope, relevant context, examples of desired outputs, explicit format requirements and instructions for handling missing information or out-of-scope requests. Prompts should be versioned and evaluated like code.

**What is few-shot prompting, and when does it help?** Including examples of inputs and desired outputs in the prompt. It helps when the task format or style is specific, but adds tokens and cost, and poorly chosen examples can bias outputs.

**How do you get reliable structured outputs?** Use the provider's structured output or tool-calling features where available, define a schema with clear field descriptions, validate outputs programmatically and handle failures with retries, repair or fallback to human review. Model providers' documentation, such as Anthropic's, describes these capabilities.

**What is chain-of-thought prompting, and what are its trade-offs?** Asking the model to reason step by step before answering, which can improve performance on complex tasks. It increases tokens, latency and cost, and reasoning text may need to be hidden from users or validated.

## Retrieval-Augmented Generation

**What is RAG, and when should you use it?** Retrieval-augmented generation, described in research literature, retrieves relevant documents and provides them to the model as context. Use it when answers depend on private, specialised or frequently changing information, and when you need citations. It is usually preferable to fine-tuning for adding knowledge.

**How do you design the retrieval part?** Decide how to parse and chunk documents, which embedding model to use, how to store and search vectors, whether to combine vector search with keyword search, whether to re-rank results, and how many chunks to include. Use metadata for filtering, such as document type, date or access rights.

**How do you choose chunk size?** Small chunks improve precision but may lose context; large chunks keep context but dilute relevance and consume tokens. Chunking by document structure, such as sections and paragraphs, with some overlap, often works well. Evaluate different settings on real queries.

**How do you handle permissions in RAG?** Filter retrieved documents by the user's access rights before they reach the model, ideally in the retrieval query itself. Never rely on the model to withhold information the user should not see.

**Why might a RAG system give wrong answers?** The retriever missed the relevant document, retrieved misleading documents, the chunk lacked context, the model ignored or misused the context, or the question was ambiguous. Diagnosing which component failed is key to improving the system.


## Agents and Tool Use

**What is tool use or function calling?** The model outputs a structured request to call a function, such as searching a database or calling an API. The application executes the function and returns results to the model, which continues. This lets models act on external systems and access current information.

**What is an agent, and what are the risks?** An agent lets a model decide which tools to call over multiple steps to achieve a goal. Risks include unpredictable actions, loops, high costs, errors compounding over steps, and manipulation through inputs. Mitigations include limiting available tools and permissions, setting step and cost limits, requiring human confirmation for consequential actions, logging every step and evaluating on realistic scenarios.

**When would you avoid an agent?** When the process can be expressed as a fixed workflow with model calls at defined steps. Fixed workflows are more predictable, easier to test and cheaper. Agents suit tasks where steps cannot be known in advance.

## Fine-Tuning

**When is fine-tuning worth it?** When prompting and retrieval do not achieve required quality, when you need consistent format or style, when latency and cost require a smaller specialised model, or when you have substantial high-quality task data.

**What is LoRA, and why is it popular?** Low-rank adaptation freezes the base model and trains small low-rank matrices added to selected layers, greatly reducing trainable parameters and memory. Adapters can be swapped for different tasks. QLoRA combines LoRA with quantisation of the base model to 4-bit precision, enabling fine-tuning of large models on a single GPU.

**What data do you need for fine-tuning, and what are common pitfalls?** High-quality examples representative of real inputs and desired outputs. Pitfalls include low-quality or inconsistent examples, data that leaks evaluation cases, overfitting to narrow formats, and degrading general capabilities. Evaluate the fine-tuned model against the base model with prompting on the same test set.

**What is distillation in the LLM context?** Using outputs of a larger model to train a smaller one for a specific task, reducing cost and latency. Check model licences and terms before using one model's outputs to train another.

## Evaluation

**Why is evaluating LLM applications hard?** Outputs are open-ended, quality is multidimensional, small changes can have unexpected effects, and many tasks lack single correct answers.

**How would you build an evaluation set?** Collect real or realistic inputs covering common cases, edge cases and known failure modes. Define expected outputs or grading criteria. Include adversarial cases for safety. Keep the set versioned and growing as new failures appear in production.

**What evaluation methods do you use?** Exact match or schema validation for structured tasks; reference-based metrics where references exist; model-based grading with a judge model and a clear rubric, validated against human ratings; human evaluation on samples; and online metrics such as user feedback, task completion and escalation rates. Frameworks such as OpenAI Evals provide tooling for running evaluations, and benchmarks such as HELM show how models can be assessed across many scenarios and metrics.

**What are the risks of using an LLM as a judge?** Judges can be biased towards longer or more confident answers, towards their own style, or towards the first option presented. Validate judge ratings against human judgements and use specific rubrics.

**How do you evaluate RAG specifically?** Separately evaluate retrieval, using recall on questions with known relevant passages, and generation, checking correctness, faithfulness to sources, citation accuracy and completeness.

## Safety and Security

**What is prompt injection?** Malicious instructions embedded in user input or external content, such as web pages, documents or emails, that try to make the model ignore its instructions or misuse tools. The OWASP Top 10 for Large Language Model Applications lists it as a primary risk, alongside sensitive information disclosure, insecure output handling and excessive agency.

**How do you prevent sensitive data leakage?** Do not include secrets in prompts, filter retrieved content by permissions, redact personal data where possible, restrict what the model can output, and monitor for leakage. Consider data protection rules for data sent to model providers.

**What are guardrails?** Controls around a model that check inputs and outputs for policy violations, topic boundaries or unsafe content, and enforce conversation flows. Toolkits such as NeMo Guardrails provide programmable guardrails. Guardrails complement, but do not replace, secure system design.

**How do you handle hallucinations in a customer-facing assistant?** Ground answers in retrieved sources, instruct the model to say when it does not know, show citations, restrict the assistant to its domain, validate critical facts, offer escalation to humans, and monitor failure cases.

## Serving and Optimisation

**What drives LLM inference latency?** The time to process the input, often called prefill, and the time to generate each output token, called decoding. Longer inputs increase prefill time; longer outputs increase decoding time. Network latency and queueing add more.

**What is the KV cache?** During generation, the model stores key and value tensors from previous tokens so they need not be recomputed at each step. It speeds up decoding but consumes memory that grows with sequence length and batch size, which limits throughput.

**How do inference servers improve throughput?** Techniques include continuous batching, which adds and removes requests from batches dynamically, efficient KV cache memory management, quantisation and optimised kernels. Open-source servers such as vLLM and Hugging Face Text Generation Inference implement many of these techniques.

**What is quantisation, and what are the trade-offs?** Representing weights, and sometimes activations, with lower precision, such as 8-bit or 4-bit integers, reducing memory and often increasing speed. Aggressive quantisation can reduce quality, so evaluate on your tasks.

**How do you choose between hosted APIs and self-hosted models?** Consider quality on your evaluation set, latency, cost at expected volume, data protection and residency requirements, customisation needs and operational capacity. Hosted APIs reduce operational burden; self-hosting offers control and can reduce costs at scale.

**What is streaming, and why use it?** Sending tokens to the client as they are generated, improving perceived latency for users even when total generation time is unchanged.

## System Design Scenarios

**"Design an assistant that answers employee questions about HR policies."** Clarify users, languages, policy sources and sensitivity. Build a RAG pipeline over policy documents with chunking by section, hybrid search and re-ranking. Filter by employee location or contract type where policies differ. Prompt the model to answer only from sources, with citations, and to escalate when unsure. Evaluate with a set of real questions graded by HR experts. Log interactions with privacy safeguards, monitor unanswered questions and update content. Consider multilingual support, for example Dutch and English.

**"Build a system to extract key terms from thousands of contracts."** Use document parsing, structured output schemas, validation rules and confidence handling. Route uncertain or high-value cases to human review. Evaluate per field on a labelled sample. Consider cost by using smaller models for simpler fields and batching. Track model and prompt versions for auditability.

**"Design a coding assistant for an internal codebase."** Discuss retrieval over code and documentation, permissions, context selection, latency requirements for inline suggestions, evaluation with real tasks and acceptance rates, and security against leaking secrets.

## How to Prepare

Build projects that cover the core topics: a RAG system with evaluation, a structured extraction pipeline with validation, a small agent with tool use and safeguards, and a LoRA fine-tuning experiment compared against prompting. Measure latency and cost. Read key papers and the documentation of model providers and inference servers. Practise explaining design decisions and trade-offs aloud, and prepare stories about failures you diagnosed and fixed.

## Monitoring LLM Applications in Production

**What would you monitor for an LLM application?** Latency per step, token usage and cost, error rates and timeouts, validation failures for structured outputs, retrieval hit rates, user feedback such as ratings and escalations, and samples of conversations for quality review. Track metrics by prompt and model version so that regressions can be traced. **How do you handle model updates from a provider?** Pin model versions where possible, re-run your evaluation set before switching, roll out gradually and compare live metrics. Even minor model updates can change behaviour on specific tasks.

## Data Protection and Compliance Questions

In Europe, interviewers may ask about compliance. **What should you consider when sending user data to a model provider?** Whether personal data is involved and on what legal basis it is processed, where data is processed and stored, whether the provider retains or trains on it, contractual safeguards and how users are informed. Minimise and redact data where possible. **How might the EU AI Act affect an LLM application?** Depending on use, transparency obligations may apply, such as informing users that they interact with an AI system, and some applications, for example in recruitment, may be high-risk with stricter requirements. Strong candidates know when to involve legal and privacy colleagues.

## Behavioural Questions for LLM Engineers

Expect questions such as: Tell me about an LLM feature you shipped and how you measured its quality. Describe a time a model behaved unexpectedly in production and how you handled it. How did you decide between prompting, retrieval and fine-tuning in a project? How do you keep up with the field without chasing every new release? Prepare concrete stories with measurable outcomes and lessons learned.

## Common Mistakes in LLM Interviews

- Proposing agents or fine-tuning for problems that a simple prompt or workflow would solve.
- Ignoring evaluation, or relying only on impressions from a few examples.
- Forgetting permissions and security in RAG and tool use.
- Ignoring cost and latency in system design.
- Listing model names and frameworks without explaining trade-offs.

## Key Takeaways

- LLM engineer interview questions span model fundamentals, prompting, structured outputs, RAG, agents, fine-tuning, evaluation, safety, serving and system design.
- Show judgement: use the simplest approach that works, and choose between prompting, retrieval and fine-tuning based on evidence.
- Evaluation sets, validated judges and separate retrieval and generation metrics are central to quality.
- Prompt injection, permissions, data protection and guardrails must be designed in from the start.
- Latency, KV cache, batching, quantisation and cost trade-offs are common serving topics.

## Where to Start

Build a small RAG system over public documents, create an evaluation set of fifty questions, measure retrieval and answer quality, and test it against a few prompt injection attempts.

When you are ready, browse LLM engineering, generative AI and ML engineering roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: ML engineer moving into LLM work) What are the most common LLM engineer interview topics?
Model fundamentals and decoding, prompting and structured outputs, RAG design and evaluation, agents and tool use, fine-tuning with methods such as LoRA, evaluation, safety and prompt injection, and serving, latency and cost optimisation.

### (Scenario: candidate asked RAG versus fine-tuning) When should I use RAG instead of fine-tuning?
Use RAG to add knowledge that is private, specialised or changing, especially when citations matter. Use fine-tuning to change behaviour, format, style or performance on narrow tasks. They are often combined.

### (Scenario: candidate in a system design round) How should I approach an LLM system design question?
Clarify users, tasks, data, quality requirements, latency, cost and risks; propose a simple architecture; explain retrieval, prompting, validation and human review; define evaluation; and discuss monitoring, security and scaling.

### (Scenario: candidate asked about safety) How do you defend an LLM application against prompt injection?
Treat external content as untrusted, separate it from instructions, limit tool permissions, validate outputs before actions, require confirmation for sensitive steps, monitor behaviour and test with adversarial examples.

### (Scenario: candidate asked about cost) How would you reduce the cost of an LLM application?
Use smaller models for simpler steps, cache responses and prompts, reduce context length with better retrieval, batch requests, limit output length, and consider fine-tuned smaller or self-hosted models at scale.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What are the most common LLM engineer interview topics?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Model fundamentals and decoding, prompting and structured outputs, RAG design and evaluation, agents and tool use, fine-tuning with methods such as LoRA, evaluation, safety and prompt injection, and serving, latency and cost optimisation."
      }
    },
    {
      "@type": "Question",
      "name": "When should I use RAG instead of fine-tuning?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Use RAG to add knowledge that is private, specialised or changing, especially when citations matter. Use fine-tuning to change behaviour, format, style or performance on narrow tasks. They are often combined."
      }
    },
    {
      "@type": "Question",
      "name": "How should I approach an LLM system design question?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Clarify users, tasks, data, quality requirements, latency, cost and risks; propose a simple architecture; explain retrieval, prompting, validation and human review; define evaluation; and discuss monitoring, security and scaling."
      }
    },
    {
      "@type": "Question",
      "name": "How do you defend an LLM application against prompt injection?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Treat external content as untrusted, separate it from instructions, limit tool permissions, validate outputs before actions, require confirmation for sensitive steps, monitor behaviour and test with adversarial examples."
      }
    },
    {
      "@type": "Question",
      "name": "How would you reduce the cost of an LLM application?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Use smaller models for simpler steps, cache responses and prompts, reduce context length with better retrieval, batch requests, limit output length, and consider fine-tuned smaller or self-hosted models at scale."
      }
    }
  ]
}
</script>
