A letter to the founder still tweaking a 1,500-word prompt

Dear founder,

Capital letters won't make a model reliable. Structure will.

Sarah Müller, a founder in Munich, built ClauseCheck in Cursor: real estate agents upload commercial leases, and the AI pulls out key terms like rent, duration and break clauses into a clean dashboard. It ran on one Mega-Prompt that began "You are an expert German real estate lawyer..." and went on for 1,500 words describing 20 data points and a JSON format.

What happened in beta:
- it worked 80% of the time,
- the rest of the time, a missing comma in the JSON crashed the frontend parser,
- on long leases, the AI drifted into writing a summary instead of extracting data,
- she added "YOU MUST ONLY OUTPUT JSON", and it didn't help,
- too unreliable to sell to enterprise real estate firms.

What LaunchStudio diagnosed: attention dilution and no deterministic parsing.

What was rebuilt in 12 business days:
- the Mega-Prompt removed and replaced with a modular pipeline,
- an inexpensive model chunking each document into sections,
- a specialised extraction model using OpenAI's Structured Outputs against a strict Zod schema,
- DSPy compiling the extraction instructions from a dataset of 50 successful leases.

€7,200 with the Launch & Grow Package plus AI Pipeline Modularization Add-on.

JSON parsing errors fell to 0%. Extraction accuracy rose from 80% to 99.5%. API costs dropped 40%. Sarah sold the enterprise version to three major Munich real estate agencies, for €11,000 MRR.

"I was treating the AI like a human employee, begging it in the prompt to do a good job. LaunchStudio taught me to treat the AI like a compiler. They stripped away the 'prompt engineering' magic and replaced it with hardcore software engineering. That was the difference between a prototype and a product." - Sarah Müller

Schemas over pleading,
The LaunchStudio team

P.S. How long is your longest prompt, and how often does it fail?

https://launchstudio.eu/en/blog/build-ai-software

#SoftwareEngineering #AIEngineering #TechStartups #B2BSaaS #DSPy #MachineLearning #LaunchStudio
