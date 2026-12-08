---
Title: "Deep Learning Interview Questions: Fundamentals Every Graduate Should Master"
Keywords: deep learning interview questions, neural network interview questions, backpropagation interview, deep learning fundamentals interview, junior ml interview prep
Buyer Stage: Consideration
Target Persona: A (Student or recent graduate)
Content Format: Skills Guide
---

# Deep Learning Interview Questions: Fundamentals Every Graduate Should Master

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Deep Learning Interview Questions: Fundamentals Every Graduate Should Master",
  "description": "A guide to deep learning interview questions for students and graduates: neural network basics, backpropagation, activation and loss functions, optimisation, regularisation, normalisation, architectures from CNNs to transformers, training diagnostics, hyperparameter tuning, practical scenarios and how to prepare.",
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
  "datePublished": "2028-05-09",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/deep-learning-interview-questions"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Deep learning"
    },
    {
      "@type": "Thing",
      "name": "Neural networks"
    },
    {
      "@type": "Thing",
      "name": "Machine learning interviews"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Deep Learning book (Goodfellow, Bengio, Courville)",
      "url": "https://www.deeplearningbook.org/"
    },
    {
      "@type": "CreativeWork",
      "name": "Dive into Deep Learning",
      "url": "https://d2l.ai/"
    },
    {
      "@type": "CreativeWork",
      "name": "fast.ai",
      "url": "https://www.fast.ai/"
    },
    {
      "@type": "CreativeWork",
      "name": "Stanford CS231n",
      "url": "https://cs231n.stanford.edu/"
    },
    {
      "@type": "CreativeWork",
      "name": "Stanford CS224N",
      "url": "https://web.stanford.edu/class/cs224n/"
    },
    {
      "@type": "CreativeWork",
      "name": "Attention Is All You Need (arXiv)",
      "url": "https://arxiv.org/abs/1706.03762"
    },
    {
      "@type": "CreativeWork",
      "name": "Optuna documentation",
      "url": "https://optuna.readthedocs.io/"
    },
    {
      "@type": "CreativeWork",
      "name": "Weights & Biases documentation",
      "url": "https://docs.wandb.ai/"
    },
    {
      "@type": "CreativeWork",
      "name": "Papers with Code",
      "url": "https://paperswithcode.com/"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Backpropagation"
    },
    {
      "@type": "Thing",
      "name": "Gradient descent"
    },
    {
      "@type": "Thing",
      "name": "Overfitting"
    },
    {
      "@type": "Thing",
      "name": "Batch normalisation"
    },
    {
      "@type": "Thing",
      "name": "Transformers"
    },
    {
      "@type": "Thing",
      "name": "Hyperparameter tuning"
    }
  ]
}
</script>

Deep learning sits at the heart of modern AI, from image recognition and speech to language models and recommendation systems. For students and recent graduates applying to machine learning, data science and AI engineering roles, deep learning interview questions are almost certain. Interviewers want to know whether you understand how neural networks learn, why training sometimes fails, and how to make sensible choices about architectures, losses, optimisers and regularisation.

Many graduates can train a model using a high-level library but struggle to explain what happens underneath. Interviews expose this gap quickly. The good news is that the core concepts are a finite set, well covered by standard resources such as the Deep Learning book by Goodfellow, Bengio and Courville, the interactive Dive into Deep Learning, Stanford's CS231n and CS224N course materials, and the practical fast.ai course. Mastering these fundamentals, and being able to explain them simply, puts you ahead of many candidates.

This guide covers common deep learning interview questions by topic, with guidance on strong answers, practical scenarios and preparation tips.

## Neural Network Basics

**What is a neural network?** A function composed of layers of simple units. Each unit computes a weighted sum of its inputs plus a bias, followed by a non-linear activation function. Stacking layers allows networks to represent complex functions. Training adjusts weights and biases to minimise a loss on data.

**Why are non-linear activation functions necessary?** Without non-linearities, a stack of linear layers is equivalent to a single linear transformation, so the network could only represent linear functions. Non-linear activations allow networks to model complex relationships.

**What is the universal approximation theorem, and what does it not say?** A network with a single hidden layer and enough units can approximate any continuous function on a bounded domain to arbitrary accuracy. It does not say how many units are needed, whether such a network can be found by training, or whether it generalises. In practice, depth makes learning more efficient.

## Backpropagation and Gradients

**Explain backpropagation.** Backpropagation computes gradients of the loss with respect to all parameters by applying the chain rule from the output layer backwards. In the forward pass, the network computes outputs and stores intermediate values; in the backward pass, it propagates gradients layer by layer. Modern frameworks implement this through automatic differentiation.

**What are vanishing and exploding gradients?** In deep networks, gradients are products of many terms. If these are mostly smaller than one, gradients shrink exponentially and early layers learn very slowly; if larger than one, gradients grow and training becomes unstable. Remedies include suitable activations such as ReLU, careful weight initialisation, normalisation layers, residual connections and gradient clipping.

**Why does weight initialisation matter?** Poor initialisation can cause vanishing or exploding activations and gradients from the start, or symmetry where units learn the same features. Schemes such as Xavier or He initialisation scale initial weights according to layer sizes to keep signals stable.

## Activation Functions

**Compare sigmoid, tanh and ReLU.** Sigmoid maps inputs to between zero and one but saturates for large values, causing vanishing gradients, and its outputs are not centred on zero. Tanh maps to between minus one and one, centred on zero, but also saturates. ReLU outputs zero for negative inputs and the input itself for positive inputs; it is cheap and reduces vanishing gradients but can cause "dead" units that never activate. Variants such as Leaky ReLU and GELU address some issues; GELU is common in transformers.

**When would you use softmax?** In the output layer for multi-class classification, to convert raw scores into probabilities that sum to one.

## Loss Functions

**Which loss would you use for regression and classification?** Mean squared error or mean absolute error for regression, depending on sensitivity to outliers; Huber loss combines both. Cross-entropy for classification, binary cross-entropy for two classes or multi-label problems.

**Why is cross-entropy preferred over mean squared error for classification?** Cross-entropy combined with softmax or sigmoid gives well-behaved gradients that do not vanish when predictions are confidently wrong, and it corresponds to maximum likelihood estimation for categorical outcomes.

**How do you handle class imbalance in the loss?** Class weights, focal loss, which down-weights easy examples, or resampling. Evaluate with metrics suited to imbalance.

## Optimisation

**Explain gradient descent and its variants.** Gradient descent updates parameters in the direction opposite to the gradient of the loss. Batch gradient descent uses all data per step; stochastic gradient descent uses one example; mini-batch gradient descent uses small batches, balancing noise and efficiency.

**What do momentum and Adam do?** Momentum accumulates a moving average of past gradients, smoothing updates and speeding progress along consistent directions. Adam combines momentum with per-parameter adaptive learning rates based on estimates of gradient magnitudes. Adam often converges quickly with little tuning; well-tuned SGD with momentum sometimes generalises better. AdamW decouples weight decay from the adaptive update and is widely used for transformers.

**How do you choose a learning rate?** Start with known defaults for the model and optimiser, try a small range or use a learning rate finder, and use schedules such as warm-up and cosine decay. Monitor training curves; a loss that diverges suggests a learning rate that is too high.

**What is the effect of batch size?** Larger batches give more accurate gradient estimates and better hardware utilisation, but may require learning rate adjustments and can generalise slightly differently. Smaller batches add noise that can help escape poor regions. Memory often limits batch size.


## Regularisation and Generalisation

**What is overfitting, and how do you detect it?** Overfitting occurs when a model fits training data well but performs poorly on new data. You detect it when training loss keeps decreasing while validation loss stops improving or increases.

**Which regularisation techniques do you know?** Weight decay, which penalises large weights; dropout, which randomly deactivates units during training so the network cannot rely on specific units; data augmentation; early stopping; smaller models; and adding more data. Label smoothing, which softens one-hot targets, can also improve generalisation.

**How does dropout behave at inference time?** Dropout is disabled at inference. Implementations scale activations during training so that expected outputs match at inference.

**What is the bias-variance trade-off in deep learning?** Simple models may underfit, with high bias; complex models may overfit, with high variance. Deep learning often uses large models with regularisation and lots of data. Interestingly, very large models can generalise well even when they could fit noise, a phenomenon studied under topics such as double descent.

## Normalisation

**What is batch normalisation, and why does it help?** It normalises activations using mini-batch statistics, then applies learned scale and shift. It stabilises training, allows higher learning rates and has a regularising effect. At inference, running averages of statistics are used.

**What is layer normalisation, and where is it used?** It normalises across features for each example rather than across the batch. It does not depend on batch size and is standard in transformers and recurrent networks.

## Architectures

**Why are convolutional networks effective for images?** Convolutions exploit local spatial patterns and share weights across positions, reducing parameters and capturing features such as edges and textures in early layers and more complex patterns in deeper layers. Stanford's CS231n materials explain these ideas in depth.

**What are residual connections?** Shortcuts that add a block's input to its output, letting gradients flow directly and enabling very deep networks to train.

**What are recurrent networks, and why were they largely replaced?** RNNs process sequences step by step with a hidden state. LSTMs and GRUs add gates to handle longer dependencies. Their sequential nature limits parallel training, and transformers, which use attention to relate all positions directly, now dominate most sequence tasks.

**Explain the transformer architecture.** Introduced in "Attention Is All You Need," transformers use self-attention to compute representations of each token based on all others, combined with feed-forward layers, residual connections, layer normalisation and positional information. Encoder models suit understanding tasks; decoder models suit generation. Stanford's CS224N covers transformers in the context of language.

**What is an autoencoder?** A network trained to reconstruct its input through a bottleneck, learning compressed representations. Variants are used for denoising, anomaly detection and generative modelling.

**What are generative models in deep learning?** Models that learn to generate data, such as variational autoencoders, generative adversarial networks, autoregressive models and diffusion models. Diffusion models, which learn to reverse a gradual noising process, are widely used for image generation.

## Training Diagnostics

**How do you debug a model that does not learn?** Check the data pipeline, labels and preprocessing. Verify that the loss and output layer match the task. Try to overfit a tiny subset; if the model cannot, something is broken. Inspect gradients for vanishing or exploding values. Adjust the learning rate. Simplify the model to find the problem.

**How do you read learning curves?** Training and validation curves that both decrease indicate learning. A gap where validation worsens suggests overfitting. Both high and flat suggest underfitting or optimisation problems. Noisy curves may indicate a learning rate that is too high or a batch size that is too small.

**Why track experiments?** Deep learning involves many runs with different settings. Experiment tracking tools, such as Weights & Biases, record configurations, metrics and artefacts, making results reproducible and comparisons reliable.

## Hyperparameter Tuning

**Which hyperparameters matter most?** Usually the learning rate, followed by batch size, weight decay, schedule, model size and dropout. Start with the learning rate.

**How do you tune hyperparameters efficiently?** Random search is often more efficient than grid search. Bayesian optimisation and early-stopping methods, implemented in libraries such as Optuna, can find good settings with fewer trials. Always use a validation set separate from the test set.

## Transfer Learning and Fine-Tuning

**What is transfer learning, and why is it so common?** Using a model pre-trained on a large dataset as a starting point for a new task. Pre-trained models have learned general features, so fine-tuning requires far less data and compute than training from scratch. It is the default approach for most practical vision and language tasks.

**How do you decide which layers to fine-tune?** With little data or a task similar to pre-training, freeze most layers and train the head. With more data or a different domain, fine-tune more layers, often with lower learning rates for earlier layers.

## Practical Scenario Questions

**"Your model has ninety-nine percent accuracy on a fraud dataset. Is it good?"** Probably not informative: if fraud is one percent of cases, predicting "no fraud" always gives ninety-nine percent. Use precision, recall, PR curves and business costs.

**"Validation accuracy is much higher than test accuracy. What could explain it?"** Leakage between training and validation, tuning too many choices on the validation set, or distribution differences between validation and test data. Check splits and data sources.

**"Training is very slow. How would you speed it up?"** Profile to find bottlenecks: data loading, preprocessing or computation. Use more efficient data pipelines, mixed precision training, larger batches if memory allows, a smaller model or lower resolution for experiments, and distributed training if justified.

**"You have only five hundred labelled images. What do you do?"** Transfer learning from a pre-trained model, strong but label-preserving augmentation, careful validation such as cross-validation, and possibly active learning to label the most informative additional images.

## How to Prepare

Study the core concepts from one or two main resources rather than many. Implement a small neural network from scratch with NumPy, including the forward pass, backpropagation and gradient descent; this deepens understanding more than any reading. Then train models with a framework, such as a CNN on an image dataset and a small transformer or fine-tuned model on text. Track experiments and analyse learning curves.

Practise explaining concepts aloud in two or three sentences, then in more depth if asked. Interviewers often start broad and drill down. Review recent work on resources such as Papers with Code to see how methods are compared on benchmarks, but focus on fundamentals.

## Questions on Embeddings and Representations

**What is an embedding?** A learned dense vector representation of a discrete item, such as a word, product or user, where similar items have similar vectors. Embedding layers map indices to vectors and are trained along with the rest of the network. **Why are embeddings useful?** They capture relationships that one-hot encodings cannot, reduce dimensionality and can be reused across tasks, for example for search, recommendation and clustering.

## Questions on Compute and Hardware

**Why are GPUs used for deep learning?** Neural network training consists largely of matrix multiplications that can be parallelised across thousands of cores. GPUs and specialised accelerators perform these operations far faster than general-purpose CPUs. **What limits the size of a model you can train on one GPU?** Memory for parameters, gradients, optimiser states and activations. Techniques such as mixed precision, gradient accumulation, gradient checkpointing and parameter-efficient fine-tuning help fit larger models.

## Questions on Evaluation

**How should you split data for deep learning projects?** Use separate training, validation and test sets. Tune on validation, report on test once. For time-dependent data, split by time. For grouped data, such as multiple images per patient, split by group to avoid leakage. **Why should the test set be used only once?** Repeatedly checking the test set while making decisions turns it into another validation set, making reported performance optimistic.

## Common Mistakes in Deep Learning Interviews

- Explaining concepts only through library function names, without understanding what they do.
- Confusing training, validation and test sets, or tuning on the test set.
- Reporting accuracy on imbalanced data without other metrics.
- Proposing very large models for small datasets without considering transfer learning or simpler methods.
- Being unable to describe how to debug a model that does not learn.
- Ignoring compute, latency and data constraints in scenario questions.

## Questions on Attention and Sequence Length

**Why is attention expensive for long sequences?** Self-attention compares every token with every other token, so computation and memory grow quadratically with sequence length. Doubling the input length roughly quadruples the cost of attention. **How do practitioners handle long inputs?** By truncating or chunking inputs, using models with efficient attention variants, retrieving only relevant passages instead of feeding whole documents, and using architectures designed for long contexts. Being able to discuss these trade-offs shows that you understand transformers beyond the diagram.

## Questions on Reproducibility

**Why can two training runs with the same code give different results?** Random initialisation, data shuffling, dropout, non-deterministic GPU operations and different library versions all introduce variation. **How do you make experiments reproducible?** Fix random seeds, record library versions and hardware, version data and code, log configurations and metrics, and report results over several seeds with their variation. Interviewers value candidates who report a range of outcomes rather than a single lucky run, because small differences between models are often within run-to-run noise.

## Questions on Interpretability

**How can you understand what a deep learning model has learned?** Visualise learned filters and activations for vision models, examine attention patterns cautiously for transformers, use attribution methods that highlight input features influencing predictions, and analyse errors by category. **Why is interpretability important?** It helps detect shortcut learning, where a model relies on spurious cues, builds trust with users and supports compliance in regulated domains. Interpretability tools have limitations, so combine them with careful evaluation on varied data.

## Key Takeaways

- Deep learning interview questions focus on fundamentals: neural network basics, backpropagation, activations, losses, optimisation, regularisation and normalisation.
- Be able to explain architectures from CNNs and residual networks to transformers, and when to use transfer learning.
- Training diagnostics, learning curves and debugging a model that does not learn are frequently tested.
- Hyperparameter tuning, evaluation discipline and awareness of compute constraints show practical maturity.
- Implementing a small network from scratch and training real models are the best preparation.

## Where to Start

Implement a two-layer neural network with NumPy this week, including backpropagation, then train the same model in a framework and compare the learning curves.

When you are ready, browse junior machine learning, AI engineering and data science roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: graduate preparing for a first ML interview) Which deep learning topics should I master first?
Backpropagation, activation and loss functions, gradient descent and Adam, overfitting and regularisation, batch normalisation, CNNs and transformers, and how to diagnose training problems.

### (Scenario: candidate asked to explain backpropagation) How detailed should my answer be?
Explain the forward pass, the chain rule applied backwards through layers, and automatic differentiation in frameworks. Be ready to compute a gradient for a tiny network on paper.

### (Scenario: candidate whose model does not learn) What would you check if training loss does not decrease?
Data loading and labels, preprocessing, the learning rate, loss and output layer compatibility, gradient flow, initialisation, and whether the model can overfit a tiny subset of data.

### (Scenario: candidate comparing optimisers) Should I use Adam or SGD?
Adam usually converges quickly with little tuning and is a strong default, with AdamW common for transformers. Well-tuned SGD with momentum is still used for some vision tasks. Compare on your problem.

### (Scenario: student choosing study resources) What are good resources for deep learning interview preparation?
The Deep Learning book by Goodfellow, Bengio and Courville, Dive into Deep Learning, Stanford CS231n and CS224N materials, and the practical fast.ai course, combined with your own projects.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Which deep learning topics should I master first?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Backpropagation, activation and loss functions, gradient descent and Adam, overfitting and regularisation, batch normalisation, CNNs and transformers, and how to diagnose training problems."
      }
    },
    {
      "@type": "Question",
      "name": "How detailed should my answer be?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Explain the forward pass, the chain rule applied backwards through layers, and automatic differentiation in frameworks. Be ready to compute a gradient for a tiny network on paper."
      }
    },
    {
      "@type": "Question",
      "name": "What would you check if training loss does not decrease?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Data loading and labels, preprocessing, the learning rate, loss and output layer compatibility, gradient flow, initialisation, and whether the model can overfit a tiny subset of data."
      }
    },
    {
      "@type": "Question",
      "name": "Should I use Adam or SGD?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Adam usually converges quickly with little tuning and is a strong default, with AdamW common for transformers. Well-tuned SGD with momentum is still used for some vision tasks. Compare on your problem."
      }
    },
    {
      "@type": "Question",
      "name": "What are good resources for deep learning interview preparation?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The Deep Learning book by Goodfellow, Bengio and Courville, Dive into Deep Learning, Stanford CS231n and CS224N materials, and the practical fast.ai course, combined with your own projects."
      }
    }
  ]
}
</script>
