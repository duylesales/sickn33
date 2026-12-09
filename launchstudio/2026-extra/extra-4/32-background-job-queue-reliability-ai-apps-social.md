A customer called Femke Bruins to ask why their invoice hadn't shown up in their bookkeeping software. Days had passed.

Femke had no idea anything was wrong.

She'd built FactuurVerwerker with Bolt: invoice-processing SaaS for small businesses in the Ede region. Uploaded invoices go through a parsing job, and the extracted data is pushed into the customer's bookkeeping system. It worked in every test she ran.

Then a batch of invoices hit a parsing edge case that made the job fail consistently. The background job retried exactly three times, seconds apart, then marked itself failed and moved on. There was no dead-letter queue to catch it. No alert. The whole batch sat permanently unprocessed, invisible in the app's interface, until that phone call.

LaunchStudio rebuilt the job processing layer:
- exponential backoff instead of rapid-fire retries,
- a proper dead-letter queue table,
- a threshold-based alert that pings Femke the moment more than a handful of jobs land in that queue within an hour,
- failed invoices flagged for one-click reprocessing instead of disappearing.

Retry logic overhaul, dead-letter queue and alerting across all background jobs: 5 business days, €850. Femke now hears about a stuck batch in minutes, not days later from a customer.

"The scariest part wasn't that jobs failed - it's that I had genuinely no idea they were failing. Now I get a message before a customer even notices." - Femke Bruins

If a background job failed tonight, who would find out first: you or your customer?

https://launchstudio.eu/en/blog/background-job-queue-reliability-ai-apps

#AINativeFounder #LaunchStudio #Manifera #BackgroundJobs #ReliabilityEngineering
