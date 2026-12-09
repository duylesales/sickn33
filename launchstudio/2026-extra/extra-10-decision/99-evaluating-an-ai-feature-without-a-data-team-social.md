Daria Ivanova tested her prompt fix on four cases. It worked on all four, and quietly broke everything else.

Daria runs Klachtclassificatie, a complaint-triage tool for utility companies, built in Lovable. It sorts incoming complaints into eight types and routes them to the right team.

A customer complained that billing disputes were being miscategorised. So she rewrote the instructions to describe the billing category more precisely. She tested it on four billing complaints. All four came out right. It went live.

Over the next fortnight, mis-routed complaints rose sharply. Just not in billing.

The extra emphasis had taught the model to call anything mentioning an amount a billing issue. Service complaints. Meter disputes. Connection requests where a figure came up in passing.

Accuracy on the largest category fell from around 91% to 63%. Billing improved by a few points.

Nobody noticed for two weeks, because nothing was being measured. The only signal was complaints from teams receiving work that wasn't theirs.

The fix was a test set of 45 real complaints across all eight categories, including 12 that had been misclassified before, scored automatically. Every prompt change now runs against it, before and after. And changes roll out behind a flag to 10% of volume, with routing accuracy monitored.

The billing problem was then fixed properly, with no loss elsewhere, verified against the set before deployment. Evaluation set and comparison workflow: 2 business days.

"I tested my fix on the four cases it was meant to fix. It worked on all four and quietly ruined the category that carried most of the volume." - Daria Ivanova

What do you test a prompt change against, besides the cases it's meant to fix?

https://launchstudio.eu/en/blog/evaluating-an-ai-feature-without-a-data-team

#AIEval #PromptEngineering #SaaS #IndieHacker #LaunchStudio #Manifera
