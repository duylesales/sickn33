---
Title: "NLP Interview Questions: Core Concepts, Transformers, LLMs and Practical Scenarios"
Keywords: nlp interview questions, natural language processing interview, transformer interview questions, nlp engineer interview prep, text classification interview
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# NLP Interview Questions: Core Concepts, Transformers, LLMs and Practical Scenarios

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "NLP Interview Questions: Core Concepts, Transformers, LLMs and Practical Scenarios",
  "description": "A guide to NLP interview questions for data scientists and ML engineers: text preprocessing and representation, classical methods, embeddings, transformers and attention, pre-training and fine-tuning, evaluation, language models and retrieval, multilingual NLP including Dutch, deployment and practical scenario questions, with guidance on strong answers.",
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
  "datePublished": "2028-05-07",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/nlp-interview-questions"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Natural language processing"
    },
    {
      "@type": "Thing",
      "name": "Transformer models"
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
      "name": "Stanford CS224N",
      "url": "https://web.stanford.edu/class/cs224n/"
    },
    {
      "@type": "CreativeWork",
      "name": "Hugging Face Documentation",
      "url": "https://huggingface.co/docs"
    },
    {
      "@type": "CreativeWork",
      "name": "spaCy documentation",
      "url": "https://spacy.io/usage"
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
      "name": "Retrieval-Augmented Generation (arXiv)",
      "url": "https://arxiv.org/abs/2005.11401"
    },
    {
      "@type": "CreativeWork",
      "name": "LLM evaluation HELM",
      "url": "https://crfm.stanford.edu/helm/"
    },
    {
      "@type": "CreativeWork",
      "name": "scikit-learn documentation",
      "url": "https://scikit-learn.org/stable/"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Tokenisation"
    },
    {
      "@type": "Thing",
      "name": "Word embeddings"
    },
    {
      "@type": "Thing",
      "name": "Attention mechanism"
    },
    {
      "@type": "Thing",
      "name": "BERT"
    },
    {
      "@type": "Thing",
      "name": "Fine-tuning"
    },
    {
      "@type": "Thing",
      "name": "Retrieval-augmented generation"
    }
  ]
}
</script>

Natural language processing has gone through a transformation in the past decade. Classical pipelines based on hand-crafted features gave way to word embeddings, then to transformer models pre-trained on large text collections, and now to large language models that can perform many tasks with little task-specific training. Yet NLP interviews still cover the full range, because real systems use all of these tools and because fundamentals explain why modern methods work.

NLP interview questions appear in hiring for NLP engineers, ML engineers working with text, data scientists in domains such as customer service, legal, healthcare and finance, and increasingly LLM engineers. Interviewers want to see that you understand text representation, model architectures, training and evaluation, and that you can make sound practical decisions: when a simple classifier is enough, when to fine-tune, when to use a language model with retrieval, and how to evaluate the result.

This guide covers common NLP interview questions by topic, with guidance on strong answers and practical scenarios. Stanford's CS224N course materials on NLP with deep learning are a widely used preparation resource for many of these topics.

## Text Preprocessing and Tokenisation

**What is tokenisation, and why does it matter?** Tokenisation splits text into units that a model processes. Classical approaches used words or characters. Modern models use subword tokenisation, such as byte-pair encoding or WordPiece, which splits rare words into frequent pieces, balancing vocabulary size and coverage. Tokenisation affects model performance, sequence length, cost and how well models handle rare words, typos and languages with compound words, such as Dutch, where words like "arbeidsmarktonderzoek" are common.

**What preprocessing steps are common, and when are they harmful?** Lowercasing, removing punctuation, stop word removal, stemming and lemmatisation were common in classical pipelines. With transformer models, heavy preprocessing is usually unnecessary and can remove useful information, such as capitalisation or negation words. The right steps depend on the model and task. Libraries such as spaCy provide tokenisation, lemmatisation and other linguistic processing for many languages, including Dutch.

## Classical NLP Methods

**How does a bag-of-words or TF-IDF representation work?** Bag-of-words represents text as counts of words, ignoring order. TF-IDF weights words by frequency in a document and rarity across documents, reducing the weight of common words. Combined with linear models such as logistic regression, these representations make strong baselines for text classification, and are easy to implement with scikit-learn.

**When would you still use classical methods?** When data is limited and the task is simple, when interpretability matters, when compute or latency constraints are strict, or as a baseline to compare against. A good interview answer shows that you would start with a simple baseline before using large models.

**What are n-grams, and what are their limitations?** N-grams are sequences of n consecutive words. They capture some local word order, but the number of possible n-grams grows rapidly, leading to sparse representations, and they cannot capture long-range dependencies.

## Embeddings

**What are word embeddings?** Dense vector representations of words learned from large text collections, such that words used in similar contexts have similar vectors. Methods such as word2vec and GloVe produced static embeddings, with one vector per word regardless of context.

**What is the limitation of static embeddings?** They cannot distinguish different meanings of the same word, such as "bank" as a financial institution or a river bank. Contextual embeddings from models such as BERT produce different vectors depending on context, which solved this problem and improved performance on many tasks.

**What are sentence embeddings, and how are they used?** Vector representations of whole sentences or passages, used for semantic search, clustering, deduplication and retrieval. They are typically produced by transformer models trained so that semantically similar texts have similar vectors. They are central to retrieval-augmented generation.

## Transformers and Attention

**Explain the attention mechanism.** Attention lets a model weigh the relevance of each token to every other token when computing representations. In self-attention, each token is projected into query, key and value vectors; attention weights are computed from the similarity between queries and keys, scaled and normalised with softmax, and used to combine values. The transformer architecture introduced in "Attention Is All You Need" relies on self-attention instead of recurrence.

**Why did transformers replace recurrent neural networks for most NLP tasks?** Transformers process tokens in parallel rather than sequentially, making training much faster on modern hardware, and attention captures long-range dependencies more effectively. They also scale well with data and parameters.

**What is multi-head attention?** Multiple attention mechanisms run in parallel, each with its own projections, allowing the model to attend to different types of relationships simultaneously. Their outputs are concatenated and projected.

**What are positional encodings, and why are they needed?** Self-attention by itself does not consider token order. Positional encodings, either fixed functions or learned embeddings, or relative position methods in newer models, add information about position.

**What is the computational complexity of self-attention?** Quadratic in sequence length, because every token attends to every other token. This limits context length and has motivated efficient attention variants and other architectural innovations.

**What is the difference between encoder, decoder and encoder-decoder models?** Encoder models, such as BERT, read the whole input bidirectionally and are suited to understanding tasks such as classification. Decoder models, such as GPT-style language models, generate text left to right and are suited to generation. Encoder-decoder models, such as those used for translation or summarisation, encode input and decode output.


## Pre-Training and Fine-Tuning

**What is masked language modelling?** A pre-training objective in which some tokens are masked and the model learns to predict them from context. It is used to train encoder models such as BERT, producing bidirectional representations.

**What is causal language modelling?** A pre-training objective in which the model predicts the next token given previous tokens. It is used to train decoder models, which can then generate text.

**How does fine-tuning work, and what are the risks?** A pre-trained model is trained further on task-specific labelled data, adapting its parameters to the task. Risks include overfitting on small datasets, catastrophic forgetting of general knowledge and instability with poor hyperparameters. Techniques include lower learning rates, early stopping and freezing some layers.

**What is parameter-efficient fine-tuning, and why is LoRA popular?** Parameter-efficient methods adapt large models by training a small number of additional parameters instead of all weights. LoRA, low-rank adaptation, adds trainable low-rank matrices to selected weight matrices while keeping the original weights frozen, greatly reducing memory and storage requirements and making it feasible to fine-tune large models on modest hardware.

**What is knowledge distillation?** Training a smaller student model to mimic a larger teacher model's outputs. DistilBERT is a well-known example, retaining much of BERT's performance with a smaller, faster model. Distillation is useful when latency or cost constraints matter.

## Evaluation

**Which metrics do you use for text classification?** Accuracy, precision, recall and F1-score, per class and aggregated with macro or weighted averages. For imbalanced classes, accuracy can be misleading; per-class metrics and confusion matrices are more informative.

**How do you evaluate generated text?** Automatic metrics such as BLEU and ROUGE compare outputs with references based on n-gram overlap, but correlate imperfectly with human judgement, especially for open-ended generation. Embedding-based metrics capture semantic similarity. Human evaluation remains important. For language models, evaluation increasingly uses task-specific test sets, model-based judges and human review. Holistic benchmarks such as HELM evaluate language models across many scenarios and metrics, including accuracy, robustness, fairness and efficiency.

**How do you evaluate a named entity recognition system?** Usually with entity-level precision, recall and F1, where an entity counts as correct only if both boundaries and type match. Partial matches may be reported separately.

**What is data leakage in NLP, and how can it occur?** Leakage happens when information from the test set influences training, for example through duplicate or near-duplicate texts across splits, or when pre-trained models have seen benchmark data during pre-training. Deduplication and careful split design reduce leakage.

## Language Models and Retrieval

**What are the limitations of large language models?** They can generate plausible but incorrect information, lack up-to-date or private knowledge, may reproduce biases from training data, are sensitive to prompt wording, can be manipulated by adversarial inputs and are expensive to run at scale.

**What is retrieval-augmented generation, and why use it?** RAG combines a retriever that finds relevant documents with a generator that uses them as context, an approach described in research literature. It grounds answers in specific sources, allows the use of private or recent information without retraining, and enables citations. Key design choices include chunking, embedding models, retrieval method, re-ranking and prompt design.

**How do you evaluate a RAG system?** Evaluate retrieval separately, with metrics such as recall at k on questions with known relevant passages, and generation for correctness, faithfulness to retrieved sources and completeness. Human review of samples and automated checks with model-based judges are both common. Track failures by type: retrieval misses, wrong use of sources, or unsupported claims.

**How do you reduce hallucinations?** Ground answers in retrieved sources, instruct the model to answer only from context and to say when it does not know, use structured outputs and validation, prefer extractive answers for factual questions, and evaluate faithfulness systematically.

## Multilingual NLP and Dutch

**What challenges arise with non-English languages?** Less training data, different morphology, compound words, different scripts and dialects. Multilingual models share representations across languages but may perform worse on lower-resource languages. Evaluation on in-language data is essential.

**How would you approach an NLP task in Dutch?** Check available Dutch or multilingual pre-trained models, for example on the Hugging Face model hub, compare them on a Dutch evaluation set, consider tokenisation behaviour with compound words, and collect domain-specific Dutch data for fine-tuning where needed. Large language models often handle Dutch well, but evaluate carefully, especially for domain terminology and formal versus informal register.

## Deployment and Efficiency

**How would you make a transformer model faster in production?** Options include using smaller or distilled models, quantisation to lower precision, optimised inference runtimes, batching requests, caching results, limiting input length and using GPUs or specialised hardware where cost-effective. Measure latency and throughput under realistic load.

**How do you monitor an NLP model in production?** Track input distribution changes, such as new topics, vocabulary or languages, prediction distributions, confidence scores and, where labels become available, performance. Collect user feedback and sample outputs for human review. Text data drifts as products, customers and language change.

## Practical Scenario Questions

**"Design a system to route customer support emails to the right team."** Clarify categories, volume, languages and how errors affect customers. Collect and label historical emails, checking label consistency. Start with a TF-IDF and logistic regression baseline, then compare a fine-tuned transformer and a language model with instructions. Evaluate per class, focusing on costly errors. Route low-confidence predictions to humans. Monitor drift as products and issues change. Consider privacy, because emails contain personal data.

**"Build a search feature over internal documents."** Discuss document parsing, chunking, embeddings, a vector index combined with keyword search, re-ranking and possibly an LLM to generate answers with citations. Respect document permissions. Evaluate with a set of real queries and relevance judgements.

**"Detect toxic comments on a platform."** Discuss definitions and policy, labelling guidelines, class imbalance, multilingual content, adversarial spelling, fairness across dialects and groups, human review for borderline cases, and measuring both false positives and false negatives.

**"Extract structured information from contracts."** Compare rule-based extraction, named entity recognition models and language models with structured outputs. Discuss evaluation per field, handling of long documents, validation rules and human review for critical fields.

## Bias and Fairness in NLP

Language models learn from text that reflects societal biases. They may associate professions with genders, produce stereotyped outputs or perform worse on dialects and non-standard language. Interviewers may ask how you would detect and mitigate bias: evaluating performance across groups and language varieties, using balanced evaluation sets, reviewing outputs for stereotypes, adjusting training data and including human review for sensitive applications. In applications affecting people, such as recruitment or content moderation, these considerations are especially important.

## How to Prepare

Review fundamentals using course materials such as Stanford CS224N, and read key papers, including "Attention Is All You Need." Implement small projects: a TF-IDF classifier, a fine-tuned transformer with the Hugging Face libraries, a simple RAG system with evaluation. Practise explaining concepts aloud, such as attention, tokenisation and evaluation metrics, in a few sentences. Prepare one or two NLP projects you can discuss in depth, including decisions, failures and results.

Keep up with developments, but focus on understanding principles rather than memorising the latest model names. Interviewers value candidates who can reason about trade-offs, such as accuracy versus latency, or fine-tuning versus prompting, more than those who list buzzwords.

## Questions on Classical Sequence Models

Some interviewers still ask about pre-transformer methods to test foundations. **What problem did recurrent neural networks solve, and what were their limitations?** RNNs process sequences token by token, maintaining a hidden state, which lets them handle variable-length input. They suffered from vanishing and exploding gradients, making long-range dependencies hard to learn, and their sequential nature limited parallel training. **How did LSTMs and GRUs help?** Gating mechanisms control what information is kept or forgotten, improving learning of longer dependencies. **What is a conditional random field used for?** Sequence labelling tasks such as named entity recognition, where it models dependencies between adjacent labels. Knowing these methods helps you explain why transformers were such a step forward.

## Questions on Data and Labelling

**How would you create a labelled dataset for a new text classification task?** Define categories with clear guidelines and examples, pilot labelling to refine guidelines, use multiple annotators on a sample to measure agreement, resolve disagreements and track label quality. Consider active learning to select informative examples and reduce labelling cost. **What do you do when labels are noisy?** Measure agreement, review confusing categories, clean the most impactful errors and use methods robust to label noise. Data quality often matters more than model choice in practical NLP.

## Questions on Prompting and Structured Outputs

**What makes a good prompt for a production task?** Clear instructions, a defined role and scope, relevant context, examples of desired outputs, explicit constraints such as format and length, and instructions for what to do when information is missing. Prompts should be versioned and tested on an evaluation set, because small wording changes can shift behaviour.

**How do you get reliable structured output from a language model?** Define a schema, use the model's structured output or tool-calling features where available, validate the output programmatically, and retry or route to human review when validation fails. Keep fields simple and well described.

**How would you defend against prompt injection in an NLP application?** Treat user input and retrieved documents as untrusted, separate them clearly from instructions, limit what the model can do with tools, validate outputs before actions, and test with adversarial examples. No single technique is sufficient, so layered defences are needed.

## Questions on Cost and Model Selection

**How do you choose between a large hosted model and a smaller self-hosted model?** Compare quality on your evaluation set, latency, cost per request at expected volume, data protection requirements, operational effort and the need for customisation. For many narrow tasks, a fine-tuned smaller model can match a large model at a fraction of the cost, while complex reasoning tasks may need larger models. Interviewers like candidates who frame this as an empirical decision rather than a matter of preference.

## Key Takeaways

- NLP interview questions span tokenisation, classical methods, embeddings, transformers, pre-training, fine-tuning, evaluation, language models, retrieval and deployment.
- Explain attention, encoder versus decoder models and parameter-efficient fine-tuning such as LoRA clearly and concisely.
- Start with simple baselines and justify when to fine-tune or use language models with retrieval.
- Evaluation, data quality, bias and multilingual challenges, including Dutch, distinguish strong candidates.
- Prepare with course materials, key papers, hands-on projects and practice explaining concepts aloud.

## Where to Start

Build a small text classifier with TF-IDF and logistic regression, compare it with a fine-tuned transformer on the same data, and write down how you would explain the difference in an interview.

When you are ready, browse NLP, ML engineering and LLM roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: ML engineer preparing for an NLP role) Which NLP topics are asked most in interviews?
Tokenisation, embeddings, attention and transformer architecture, pre-training and fine-tuning, evaluation metrics, language models with retrieval, and practical scenarios on choosing between simple baselines, fine-tuned models and LLMs.

### (Scenario: candidate explaining attention) How should I explain self-attention concisely?
Each token creates query, key and value vectors; similarities between queries and keys determine weights; values are combined with those weights, letting each token's representation draw on all other tokens.

### (Scenario: candidate asked about model choice) When should I fine-tune instead of prompting a large language model?
When you have labelled data, need consistent behaviour, lower latency or cost, or a specialised task. Prompting suits rapid prototyping and tasks where general knowledge suffices. Compare both on an evaluation set.

### (Scenario: candidate working on Dutch text) What challenges does Dutch pose for NLP?
Compound words, smaller training corpora than English, dialects and code-switching with English. Multilingual or Dutch-specific models, appropriate tokenisation and evaluation on Dutch data help.

### (Scenario: candidate facing a scenario question) How would you build a customer email classifier?
Clarify categories and volumes, label data, start with a TF-IDF and logistic regression baseline, try a fine-tuned transformer or LLM approach, evaluate per class, handle uncertain cases with human review and monitor drift.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Which NLP topics are asked most in interviews?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Tokenisation, embeddings, attention and transformer architecture, pre-training and fine-tuning, evaluation metrics, language models with retrieval, and practical scenarios on choosing between simple baselines, fine-tuned models and LLMs."
      }
    },
    {
      "@type": "Question",
      "name": "How should I explain self-attention concisely?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Each token creates query, key and value vectors; similarities between queries and keys determine weights; values are combined with those weights, letting each token's representation draw on all other tokens."
      }
    },
    {
      "@type": "Question",
      "name": "When should I fine-tune instead of prompting a large language model?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "When you have labelled data, need consistent behaviour, lower latency or cost, or a specialised task. Prompting suits rapid prototyping and tasks where general knowledge suffices. Compare both on an evaluation set."
      }
    },
    {
      "@type": "Question",
      "name": "What challenges does Dutch pose for NLP?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Compound words, smaller training corpora than English, dialects and code-switching with English. Multilingual or Dutch-specific models, appropriate tokenisation and evaluation on Dutch data help."
      }
    },
    {
      "@type": "Question",
      "name": "How would you build a customer email classifier?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Clarify categories and volumes, label data, start with a TF-IDF and logistic regression baseline, try a fine-tuned transformer or LLM approach, evaluate per class, handle uncertain cases with human review and monitor drift."
      }
    }
  ]
}
</script>
