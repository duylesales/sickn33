---
Title: "Computer Vision Interview Questions: Fundamentals, Architectures and Real-World Scenarios"
Keywords: computer vision interview questions, cv engineer interview, image classification interview questions, object detection interview, deep learning vision interview prep
Buyer Stage: Consideration
Target Persona: B (Experienced AI or ML engineer)
Content Format: Skills Guide
---

# Computer Vision Interview Questions: Fundamentals, Architectures and Real-World Scenarios

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Computer Vision Interview Questions: Fundamentals, Architectures and Real-World Scenarios",
  "description": "A guide to computer vision interview questions for ML engineers and data scientists: image fundamentals, convolutional networks, classification, detection and segmentation, vision transformers, training techniques, evaluation metrics, data and labelling, deployment and edge inference, 3D vision and practical scenarios, with guidance on strong answers.",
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
  "datePublished": "2028-05-08",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://onlyaijobs.eu/blog/computer-vision-interview-questions"
  },
  "inLanguage": "en",
  "about": [
    {
      "@type": "Thing",
      "name": "Computer vision"
    },
    {
      "@type": "Thing",
      "name": "Deep learning"
    },
    {
      "@type": "Thing",
      "name": "Machine learning interviews"
    }
  ],
  "citation": [
    {
      "@type": "CreativeWork",
      "name": "Stanford CS231n",
      "url": "https://cs231n.stanford.edu/"
    },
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
      "name": "U-Net (arXiv)",
      "url": "https://arxiv.org/abs/1505.04597"
    },
    {
      "@type": "CreativeWork",
      "name": "PointNet (arXiv)",
      "url": "https://arxiv.org/abs/1612.00593"
    },
    {
      "@type": "CreativeWork",
      "name": "Papers with Code",
      "url": "https://paperswithcode.com/"
    },
    {
      "@type": "CreativeWork",
      "name": "Hugging Face Documentation",
      "url": "https://huggingface.co/docs"
    },
    {
      "@type": "CreativeWork",
      "name": "ONNX Runtime",
      "url": "https://onnxruntime.ai/docs/"
    },
    {
      "@type": "CreativeWork",
      "name": "NVIDIA TensorRT documentation",
      "url": "https://docs.nvidia.com/deeplearning/tensorrt/latest/index.html"
    },
    {
      "@type": "CreativeWork",
      "name": "Datasheets for Datasets (arXiv)",
      "url": "https://arxiv.org/abs/1803.09010"
    }
  ],
  "mentions": [
    {
      "@type": "Organization",
      "name": "OnlyAIJobs"
    },
    {
      "@type": "Thing",
      "name": "Convolutional neural networks"
    },
    {
      "@type": "Thing",
      "name": "Object detection"
    },
    {
      "@type": "Thing",
      "name": "Image segmentation"
    },
    {
      "@type": "Thing",
      "name": "Vision transformers"
    },
    {
      "@type": "Thing",
      "name": "Data augmentation"
    },
    {
      "@type": "Thing",
      "name": "Edge inference"
    }
  ]
}
</script>

Computer vision is one of the most mature and widely deployed areas of AI. It powers quality inspection in factories, medical image analysis, autonomous vehicles and robots, document processing, retail analytics, agriculture, security and many consumer applications. Companies hiring computer vision engineers want people who understand both the theory of visual models and the practicalities of data, training, evaluation and deployment.

Computer vision interview questions typically cover image fundamentals, convolutional neural networks, modern architectures including vision transformers, tasks such as classification, detection and segmentation, training techniques, evaluation metrics, data and labelling, deployment constraints and practical system design. Interviewers often combine conceptual questions with scenarios drawn from their own products.

This guide covers common computer vision interview questions by topic, with guidance on strong answers. Stanford's CS231n course on convolutional neural networks for visual recognition, the Deep Learning book by Goodfellow, Bengio and Courville, and the interactive Dive into Deep Learning book are widely used preparation resources.

## Image Fundamentals

**How is an image represented digitally?** As a grid of pixels, each with intensity values per channel, such as red, green and blue for colour images, typically stored as integers from 0 to 255 and converted to floating point for models. Images may also have more channels, such as depth, infrared or multispectral bands in satellite and industrial imaging.

**Why normalise images before training?** Scaling pixel values and standardising channels, often using dataset statistics, stabilises training and helps optimisation converge. Pre-trained models expect the same normalisation used during their training.

**What are classical computer vision techniques, and are they still relevant?** Edge detection, filtering, thresholding, morphological operations, feature descriptors and geometric transformations. They remain useful for preprocessing, simple tasks with controlled conditions, camera calibration and explaining what learned filters do. In industrial settings with fixed lighting and cameras, classical methods sometimes outperform deep learning in simplicity and robustness.

## Convolutional Neural Networks

**What is a convolution, and why is it suited to images?** A convolution applies a small learnable filter across the image, computing weighted sums of local neighbourhoods. It exploits local spatial structure and shares weights across positions, which greatly reduces parameters compared with fully connected layers and provides a degree of translation equivariance.

**What do stride, padding and kernel size control?** Kernel size determines the neighbourhood each filter sees. Stride determines how far the filter moves at each step, affecting output size. Padding adds borders to control output size and preserve edge information.

**What is the receptive field?** The region of the input that affects a particular output unit. Deeper layers have larger receptive fields, capturing more global context. Pooling, strides and dilated convolutions increase receptive fields.

**What is pooling, and why is it used?** Pooling, such as max or average pooling, downsamples feature maps, reducing computation and providing some invariance to small shifts. Many modern architectures use strided convolutions instead.

**What problem do residual connections solve?** Very deep networks are hard to train because gradients degrade. Residual connections add the input of a block to its output, allowing gradients to flow directly and enabling the training of much deeper networks. Residual architectures became a standard backbone for vision.

**What is batch normalisation, and what are its effects?** It normalises activations within a mini-batch, then applies learned scale and shift. It stabilises and speeds up training and has a regularising effect, but it depends on batch statistics, which can be problematic with very small batches.

## Vision Transformers

**How does a vision transformer work?** It splits an image into fixed-size patches, embeds each patch as a token, adds positional embeddings and processes the sequence with transformer layers using self-attention. A classification token or pooling produces the final representation.

**How do vision transformers compare with CNNs?** Transformers have fewer built-in assumptions about locality, which makes them data-hungry when trained from scratch but very powerful when pre-trained on large datasets. CNNs have stronger inductive biases and often perform well with less data. Hybrid architectures combine both. In practice, the choice depends on data, compute and task, and pre-trained models from repositories such as the Hugging Face model hub make both easy to use.

## Image Classification

**How would you approach an image classification task with limited data?** Use transfer learning: start from a model pre-trained on a large dataset, replace the classification head, and fine-tune, possibly freezing early layers. Apply data augmentation, use appropriate regularisation, and evaluate carefully with a held-out set. Consider few-shot approaches or foundation models with image embeddings.

**What is data augmentation, and which augmentations are appropriate?** Augmentation creates modified versions of training images, such as flips, rotations, crops, colour changes and noise, to improve generalisation. Augmentations must preserve the label: horizontal flips are fine for many natural images but wrong for text or for tasks where orientation matters, such as distinguishing left from right in medical images.

**How do you handle class imbalance?** Resampling, class weights in the loss, focal loss, targeted data collection and threshold tuning. Evaluate with per-class metrics rather than overall accuracy.

## Object Detection

**What is object detection, and how does it differ from classification?** Detection identifies and localises multiple objects in an image with bounding boxes and class labels. Classification assigns a label to the whole image.

**What is the difference between two-stage and one-stage detectors?** Two-stage detectors first propose candidate regions, then classify and refine them, typically achieving high accuracy. One-stage detectors predict boxes and classes directly in a single pass, typically faster and suited to real-time applications. Transformer-based detectors frame detection as set prediction.

**What is intersection over union?** The area of overlap between a predicted and a ground-truth box divided by the area of their union. It measures localisation quality and is used to decide whether a detection counts as correct.

**What is non-maximum suppression?** A post-processing step that removes duplicate detections of the same object by keeping the highest-scoring box and suppressing overlapping boxes above an IoU threshold.

**What is mean average precision?** For each class, average precision summarises the precision-recall curve; mean average precision averages across classes, often across multiple IoU thresholds. It is the standard detection metric on benchmarks, many of which are tracked on resources such as Papers with Code.


## Image Segmentation

**What is the difference between semantic, instance and panoptic segmentation?** Semantic segmentation assigns a class to every pixel without distinguishing objects of the same class. Instance segmentation identifies individual objects and their pixel masks. Panoptic segmentation combines both, labelling every pixel with a class and, for countable objects, an instance.

**How does an encoder-decoder segmentation network such as U-Net work?** The encoder progressively downsamples the image to capture context, and the decoder upsamples to recover spatial resolution. Skip connections pass high-resolution features from encoder to decoder, preserving fine details. U-Net was introduced for biomedical image segmentation and remains widely used, especially when training data is limited.

**Which metrics are used for segmentation?** Intersection over union per class and averaged across classes, Dice coefficient, which is common in medical imaging, and pixel accuracy, which can be misleading with imbalanced classes.

**Which loss functions suit segmentation with imbalanced classes?** Weighted cross-entropy, Dice loss and focal loss, or combinations, help when the target region is small relative to the background.

## Training Techniques

**How do you choose a learning rate, and what are learning rate schedules?** Start with values known to work for similar models, use a learning rate finder or small sweeps, and apply schedules such as warm-up followed by cosine decay or step decay. Too high a rate causes divergence; too low slows training.

**How do you detect and address overfitting?** Monitor training and validation loss and metrics. Address overfitting with more data, augmentation, regularisation such as weight decay and dropout, early stopping and smaller models.

**What is mixed precision training?** Training with lower precision for parts of the computation, with safeguards such as loss scaling, to reduce memory usage and speed up training on supported hardware, usually without loss of accuracy.

**What is self-supervised learning in vision?** Learning representations from unlabelled images through pretext tasks, such as contrastive learning between augmented views of the same image or predicting masked patches. These representations transfer well to downstream tasks with limited labels.

## Data and Labelling

**How do you build a high-quality labelled vision dataset?** Define label guidelines with examples, especially for ambiguous cases. Train annotators, measure agreement on overlapping samples, review difficult cases and iterate on guidelines. Track label quality, because noisy labels limit model performance.

**What biases can affect vision datasets?** Datasets may under-represent certain conditions, such as lighting, weather, camera types, geographic regions or skin tones, leading to poor performance in those conditions. Documenting datasets, for example following the Datasheets for Datasets approach, helps make composition, collection and limitations explicit.

**What is domain shift, and how do you handle it?** Domain shift occurs when deployment images differ from training images, such as a new camera, different lighting or a new factory. Handle it by collecting data from target conditions, augmentation that simulates variation, domain adaptation techniques and monitoring in production.

**How do you split data to avoid leakage?** Ensure that near-identical images, such as consecutive video frames, images of the same object or the same patient, do not appear in both training and test sets. Split by video, object, site or patient as appropriate.

## Deployment and Efficiency

**How do you optimise a vision model for real-time inference?** Choose efficient architectures, reduce input resolution if accuracy allows, apply quantisation and pruning, export models to optimised formats and runtimes such as ONNX Runtime or NVIDIA TensorRT, batch requests where latency allows, and profile the whole pipeline including preprocessing and postprocessing, which can be bottlenecks.

**What is the difference between cloud and edge inference?** Cloud inference runs models on servers, offering more compute but adding network latency, bandwidth costs and privacy considerations. Edge inference runs on devices such as cameras, phones or industrial PCs, offering low latency and keeping data local, but with limited compute and memory.

**How do you monitor a vision model in production?** Track input image statistics, such as brightness, blur and resolution, prediction distributions and confidence, and sample images for human review. Detect camera faults and environmental changes. When labels become available, track performance by condition and site.

## 3D Vision and Point Clouds

**How do you process 3D point clouds?** Point clouds from LiDAR or depth sensors are unordered sets of points. Approaches include converting to voxels or projections and applying convolutional networks, or using architectures designed for point sets, such as PointNet, which processes points with shared functions and symmetric aggregation to achieve invariance to point order.

**Where is 3D vision used?** Autonomous vehicles, robotics, mapping, construction, industrial inspection and augmented reality. Combining camera images with depth or LiDAR data, known as sensor fusion, improves robustness.

## Practical Scenario Questions

**"Design a defect detection system for a production line."** Clarify defect types, frequency, cost of missed defects versus false rejects, line speed and available hardware. Propose controlled imaging with fixed lighting and camera placement. Collect images, label defects with production experts and consider anomaly detection if defects are rare and varied. Choose classification, detection or segmentation based on what operators need. Evaluate on images from different days and batches. Deploy close to the line with latency constraints, define how rejected items are handled and monitor for drift when products or materials change.

**"Build a system to count people in a shop."** Discuss detection and tracking, camera placement, occlusion, privacy by design such as processing on the device and storing only counts, accuracy evaluation against manual counts, and compliance with privacy rules for video data.

**"Classify medical images to support radiologists."** Discuss data access and privacy, labelling by experts, class imbalance, splitting by patient, evaluation with sensitivity and specificity at clinically relevant thresholds, interpretability, validation across hospitals and scanners, and regulatory requirements for medical devices in the EU.

**"Your model works well in testing but poorly after deployment. What do you do?"** Compare production images with training images: lighting, camera, resolution, compression, angles. Check preprocessing consistency between training and production. Sample failures and label them. Retrain with production-like data and set up monitoring.

## Ethics and Privacy in Vision

Computer vision often processes images of people, which raises privacy and ethical questions. Face recognition and biometric identification are particularly sensitive, and the EU AI Act prohibits certain uses, such as untargeted scraping of facial images to build recognition databases, and classifies many biometric systems as high-risk. Strong candidates mention privacy by design, such as blurring faces, processing on devices and minimising retention, and evaluate fairness across groups where people are involved.

## How to Prepare

Review fundamentals with course materials such as Stanford CS231n and Dive into Deep Learning. Implement projects: fine-tune a classifier with transfer learning, train or fine-tune a detector, build a segmentation model on a public dataset, and optimise a model for inference with ONNX Runtime. Prepare to discuss one or two vision projects in depth, including data challenges, failures and trade-offs.

Practise explaining concepts concisely: convolutions, receptive fields, residual connections, IoU, mAP and the differences between architectures. Interviewers value clear explanations and practical judgement more than memorised details of the latest models.

## Questions on Foundation Models for Vision

Large pre-trained vision and vision-language models have changed how many vision problems are approached. **What are vision-language models, and how are they used?** Models trained on paired images and text learn shared representations, enabling zero-shot classification by comparing image embeddings with text descriptions, image search with natural language queries and captioning. **When would you use a foundation model instead of training a task-specific model?** For rapid prototyping, tasks with little labelled data, or broad categories that the foundation model already understands. Task-specific models are often better for narrow industrial tasks with specific defect types, strict latency constraints or unusual imaging conditions. **How do you evaluate a foundation model for your task?** On a representative labelled test set from your domain, comparing against a fine-tuned baseline, and checking performance across conditions that matter in production.

## Questions on Video

**How does video analysis differ from image analysis?** Video adds a time dimension, enabling motion analysis, tracking and action recognition, but increases data volume and compute. Approaches include processing frames independently with tracking, 3D convolutions over space and time, and transformer models over frame sequences. **What is multi-object tracking?** Detecting objects in each frame and associating them across frames to maintain identities, using motion models and appearance features. Practical challenges include occlusion, identity switches and real-time constraints.

## Questions on Explainability in Vision

**How can you explain what a vision model is looking at?** Saliency methods, such as gradient-based maps and class activation maps, highlight image regions that influenced a prediction. Occlusion tests, where parts of the image are masked to see how predictions change, provide a model-agnostic check. These tools help detect shortcut learning, for example a model that recognises a hospital's scanner marker rather than a disease, or a defect classifier that relies on background features. **What are the limitations of saliency maps?** They can be noisy, sensitive to implementation choices and do not prove causal reasoning. Use them as diagnostic aids alongside careful evaluation on varied data, not as guarantees of correct behaviour.

## Key Takeaways

- Computer vision interview questions span image fundamentals, CNNs, vision transformers, classification, detection, segmentation, training, data, deployment and 3D vision.
- Be ready to explain convolutions, receptive fields, residual connections, IoU, non-maximum suppression and mAP concisely.
- Transfer learning, label-preserving augmentation and leakage-free data splits are core practical skills.
- Deployment questions focus on latency, edge hardware, optimised runtimes and monitoring for domain shift.
- Scenario questions reward clarifying requirements, realistic evaluation and attention to privacy and fairness.

## Where to Start

Fine-tune a pre-trained image classifier on a small public dataset, evaluate it per class, export it to ONNX and measure inference speed, then practise explaining each step aloud.

When you are ready, browse computer vision and ML engineering roles across the Netherlands, filtered by city and distance, free and without an account, at [onlyaijobs.eu/jobs](https://onlyaijobs.eu/jobs).

## Frequently Asked Questions

### (Scenario: ML engineer preparing for a vision role) Which computer vision topics come up most in interviews?
Convolutions and CNN architecture, transfer learning, augmentation, detection metrics such as IoU and mAP, segmentation, vision transformers, data and labelling quality, and deployment constraints such as latency on edge devices.

### (Scenario: candidate asked about small datasets) How do you train a vision model with little labelled data?
Use transfer learning from pre-trained models, appropriate augmentation, regularisation, careful validation, and consider active learning, semi-supervised methods or foundation model embeddings.

### (Scenario: candidate explaining detection metrics) What is the difference between IoU and mAP?
IoU measures overlap between one predicted box and a ground-truth box. mAP summarises precision and recall across all detections and classes, using IoU thresholds to decide which detections are correct.

### (Scenario: engineer working on edge devices) How do you make a vision model run fast on limited hardware?
Choose efficient architectures, apply quantisation and pruning, use optimised runtimes such as ONNX Runtime or TensorRT, reduce input resolution where acceptable and benchmark on the target device.

### (Scenario: candidate facing a scenario question) How would you build a defect detection system for a factory?
Clarify defect types and costs of errors, control imaging conditions, collect and label data with production staff, choose classification, detection or anomaly detection, evaluate on realistic data, deploy at the line and monitor drift.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Which computer vision topics come up most in interviews?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Convolutions and CNN architecture, transfer learning, augmentation, detection metrics such as IoU and mAP, segmentation, vision transformers, data and labelling quality, and deployment constraints such as latency on edge devices."
      }
    },
    {
      "@type": "Question",
      "name": "How do you train a vision model with little labelled data?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Use transfer learning from pre-trained models, appropriate augmentation, regularisation, careful validation, and consider active learning, semi-supervised methods or foundation model embeddings."
      }
    },
    {
      "@type": "Question",
      "name": "What is the difference between IoU and mAP?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "IoU measures overlap between one predicted box and a ground-truth box. mAP summarises precision and recall across all detections and classes, using IoU thresholds to decide which detections are correct."
      }
    },
    {
      "@type": "Question",
      "name": "How do you make a vision model run fast on limited hardware?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Choose efficient architectures, apply quantisation and pruning, use optimised runtimes such as ONNX Runtime or TensorRT, reduce input resolution where acceptable and benchmark on the target device."
      }
    },
    {
      "@type": "Question",
      "name": "How would you build a defect detection system for a factory?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Clarify defect types and costs of errors, control imaging conditions, collect and label data with production staff, choose classification, detection or anomaly detection, evaluate on realistic data, deploy at the line and monitor drift."
      }
    }
  ]
}
</script>
