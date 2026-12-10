In the run-up to Black Friday, Martin Fischer's merchants started uploading thousands of products at once.

Martin runs a software company in Berlin that makes Shopify plugins. In Lovable he built ProductGenius: a merchant uploads a raw supplier spreadsheet, and the AI writes SEO-rich product descriptions. The first rollout went well.

His architecture was a basic synchronous loop. The frontend sent the spreadsheet to a Next.js backend, which called OpenAI in a for loop. With big spreadsheets, requests took several minutes, and Vercel killed them after 15 seconds. The UI froze. Merchants refreshed, which started the same doomed process again, burning through Martin's API quota with nothing to show for it.

In the busiest week of the year, furious merchants were demanding refunds. Martin brought in LaunchStudio.

The team rebuilt the architecture in 7 business days. The for loop was gone. Now an uploaded spreadsheet lands in an AWS S3 bucket, and a job goes onto an Upstash Redis queue. A dedicated background worker processes products one by one, handling rate limits intelligently, while the frontend shows a progress bar: "Generated 45 / 1,000 descriptions..." €4,900 with the Launch & Grow Package plus Async Queue Add-on.

The timeouts disappeared. Merchants can upload 10,000-row spreadsheets, close their laptops, and get an email when the job is finished. The plugin earned a 5-star rating on the Shopify App Store, and Martin's MRR settled at €18,500.

"I thought integrating AI just meant making a standard API call. I didn't realize that doing it at scale requires an entirely different server architecture. LaunchStudio tore out my fragile script and built a heavy-duty engine that actually handles enterprise workloads." - Martin Fischer

What happens when your biggest customer uploads everything at once?

https://launchstudio.eu/en/blog/api-in-ai

#SoftwareEngineering #API #AITools #TechStartups #B2BSaaS #BackendDevelopment #LaunchStudio
