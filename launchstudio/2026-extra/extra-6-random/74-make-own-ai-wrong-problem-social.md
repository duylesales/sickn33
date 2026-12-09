Lisanne Beumer spent six weeks trying to train her own AI model. The problem it was meant to solve didn't need one.

Lisanne, a founder in Sliedrecht, was building EigenModel: a customer-support triage tool to route incoming tickets to the right team automatically. She was convinced accurate routing needed a model trained specifically on her domain. So, with limited machine learning experience of her own, she gathered historical ticket data, tried to label it, and iterated on training run after training run.

Six weeks in, her custom model still wasn't performing better than a well-configured off-the-shelf option.

The actual problem was much smaller. Tickets weren't being routed correctly because the prompts given to an off-the-shelf model lacked the specific categories, edge cases and examples it needed to route accurately out of the box. Not a knowledge gap that required training data. A prompt-design and context problem.

She brought the project to LaunchStudio. Engineers built a proper prompt and context pipeline on an existing capable model:
- structured examples of past correctly-routed tickets,
- clear categorical definitions,
- replacing the entire custom-training effort.

Prompt pipeline and routing logic build: 4 business days, €900. EigenModel's routing reached higher accuracy than the custom training attempts had achieved, built in days instead of weeks. But the detour had already pushed her launch back by over a month.

"I thought training my own model would make the product more mine. It just made it later." - Lisanne Beumer

Is the problem you're about to train a model for really a prompt and context problem?

https://launchstudio.eu/en/blog/make-own-ai-wrong-problem

#AINativeFounder #LaunchStudio #Manifera #PromptEngineering #AIStrategy
