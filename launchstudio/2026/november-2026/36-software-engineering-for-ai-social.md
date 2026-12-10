One prompt tweak, thousands of wrong ledger entries. LedgerAI, in numbers.

1 AI engine
At the heart of LedgerAI, a London fintech automating accounts payable, built quickly with Bolt: ingest PDF invoices in many languages, extract line items, map them to accounting codes.

2 months
Of magic.

1 prompt tweak
A junior developer adjusted the core system prompt for a French VAT edge case.

3 test invoices
Run locally before pushing to production. All passed.

200 OK
All the unit tests checked, plus valid JSON. So CI/CD passed, while German invoices started showing hallucinated supplier names and swapped billing addresses.

4 days
Until customers noticed. The team then had to reverse thousands of incorrect ledger entries by hand, and developers became afraid to touch the prompt.

400 invoices
The Golden Dataset LaunchStudio assembled, covering every language, edge case and format the system had seen.

1 Judge LLM
An LLM-as-a-Judge evaluation script in LangSmith. Every prompt change now runs all 400 invoices; if French accuracy rises but German drops by even 1%, the merge is blocked and the failing invoices highlighted.

15 business days
To replace the CI/CD pipeline with Evaluation-Driven Development. €12,500 with the Launch & Grow Package plus Enterprise MLOps & EDD Add-on.

0.1%
Production hallucination rate afterwards.

50,000
Invoices a month now processed for major European enterprises.

"We were trying to manage a neural network using the same tools we used to manage a basic database. It was a disaster waiting to happen. LaunchStudio didn't just fix our code; they re-educated our entire engineering department on how to actually build software in the AI era. The evaluation pipeline they built is the most valuable piece of infrastructure we own." - Marcus Sterling, CTO, LedgerAI

What tells you a prompt change broke something you didn't test?

https://launchstudio.eu/en/blog/software-engineering-for-ai

#SoftwareEngineering #AI #TDD #Agile #MachineLearning #TechStartups #LaunchStudio
