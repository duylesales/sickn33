---
Title: "Denial of Wallet in LLM Apps: Capping AI Costs Before Someone Else Spends Your Budget"
Keywords: denial of wallet in llm apps, llm cost control, owasp llm10 unbounded consumption, ai api rate limiting per user, openai spending limits, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# Denial of Wallet in LLM Apps: Capping AI Costs Before Someone Else Spends Your Budget

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Denial of Wallet in LLM Apps: Capping AI Costs Before Someone Else Spends Your Budget",
  "description": "How denial of wallet attacks hit LLM apps built with Lovable, Bolt, v0 or Cursor, as described under OWASP LLM10 Unbounded Consumption: exposed endpoints, unlimited prompts and context, agent loops and free tiers, and how to cap costs with authentication, quotas, rate limits, token limits, caching, budgets and monitoring.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-13",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/denial-of-wallet-llm-apps" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP GenAI Security Project: LLM10:2025 Unbounded Consumption", "url": "https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/" },
    { "@type": "CreativeWork", "name": "OpenAI API Docs: Rate Limits", "url": "https://developers.openai.com/api/docs/guides/rate-limits" },
    { "@type": "CreativeWork", "name": "Claude API Docs: Rate Limits", "url": "https://platform.claude.com/docs/en/api/rate-limits" },
    { "@type": "CreativeWork", "name": "Upstash Docs: Ratelimit Overview", "url": "https://upstash.com/docs/redis/sdks/ratelimit-ts/overview" },
    { "@type": "CreativeWork", "name": "OWASP API Security 2023: API4 Unrestricted Resource Consumption", "url": "https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/" }
  ]
}
</script>

Denial of wallet in LLM apps is the AI-era version of a familiar problem: someone uses your service in a way that costs you money faster than you earn it. In a classic denial of service, attackers try to make your app unavailable. In a denial of wallet, the app may keep working perfectly, while every request quietly adds to your bill from OpenAI, Anthropic, Google or another model provider. The first sign is often an invoice, or a provider account that hits its limit and stops your AI features for every customer.

The OWASP Top 10 for LLM Applications names this risk explicitly. Under LLM10:2025, Unbounded Consumption, OWASP describes denial of wallet as attackers exploiting the cost-per-use model of cloud AI services by initiating a high volume of operations, leading to unsustainable costs. Apps built quickly with Lovable, Bolt, v0 or Cursor are particularly exposed, because the generated AI endpoint is usually open, unlimited and invisible in your monitoring. This guide shows where the money leaks and how to cap it.

## Key Takeaways

- **Every AI endpoint is a spending endpoint.** Treat it like a payment action, not like a normal page.
- **Require authentication** for AI features, except carefully limited public demos.
- **Set quotas per user, per organisation and per plan**, measured in tokens or credits, and enforce them before calling the model.
- **Limit input and output size:** maximum prompt length, context size and `max_tokens` on every request.
- **Stop loops:** cap agent steps, tool calls and retries.
- **Use provider budgets and alerts as a last line**, not the main control.

## How Denial of Wallet Happens in AI-Built Apps

OWASP's description of unbounded consumption lists several patterns, including high volumes of requests, continuously sending inputs that exceed the context window and resource-intensive queries. In founder apps, they appear in very practical forms:

| Pattern | How it happens | Cost effect |
| --- | --- | --- |
| Open AI endpoint | Edge Function calls the model for any request, logged in or not | Anyone with a script can generate unlimited usage |
| Free tier without limits | Every sign-up gets unlimited "try it" usage | Automated account creation farms your free usage |
| Huge inputs | Users paste entire books or upload large documents into prompts | Each request costs many times the expected amount |
| Long outputs | No `max_tokens`, model writes until its limit | Output tokens are usually priced higher than input |
| Agent loops | An agent calls tools and the model repeatedly without a step limit | One request turns into hundreds of model calls |
| Retries on errors | Client or server retries failed calls aggressively | Costs multiply during provider incidents |
| Expensive model by default | Every task uses the largest model | Simple tasks cost far more than necessary |

There is also a direct-theft variant: if the provider API key is in frontend code, attackers do not need your app at all. They use your key for their own projects until you notice.

## Step 1: Keep Keys Server-Side and Endpoints Authenticated

All model calls should go through your server, such as a Supabase Edge Function, with API keys stored as secrets. Each AI function should verify the user's session before doing anything else. If you offer a public demo for visitors, give it a separate, heavily limited endpoint with bot protection, a small model, short outputs and a global daily cap.

Check your live bundle and network requests for provider keys. If one is exposed, rotate it immediately and review the provider's usage dashboard for unknown traffic.

## Step 2: Quotas Before the Call

The key principle is enforcing limits before you spend money, not after. Track usage per user and per organisation in your database, in tokens or in your own credit unit, and check the remaining balance before each model call.

A simple design:

- A `usage` table recording user, organisation, model, input tokens, output tokens, estimated cost and time.
- Plan-based limits, such as daily and monthly tokens or credits per user and per organisation.
- A pre-check that estimates the cost of the request from the input size and the maximum output, and refuses if the remaining quota is insufficient.
- A post-call update with the actual usage returned by the provider.

Show users their remaining usage in the interface. Visible limits feel fair; invisible ones feel broken.

## Step 3: Rate Limits Against Bursts

Quotas control the total; rate limits control the speed. A user who sends 200 requests in a minute is either a script or a bug. OWASP's API Security Top 10 lists unrestricted resource consumption as API4, and rate limiting is the standard response.

For serverless apps, a hosted Redis-based limiter such as Upstash Ratelimit, described in Upstash's documentation, is a common choice because it works across many function instances. Limit per user, per organisation and per IP address, and return a clear 429 response with retry information.

Be aware of provider rate limits too. OpenAI's and Anthropic's documentation describe limits on requests and tokens per minute that depend on your account tier. If your own limits are higher than the provider's, one heavy user can exhaust your shared provider capacity and cause errors for everyone. Your per-user limits should keep total usage well below provider limits.

## Step 4: Limit Input and Output Size

Every request should have explicit size limits:

- **Input:** maximum characters or tokens for user prompts and uploaded content. For documents, process only what the feature needs, for example the first pages or chunks retrieved by search, rather than the whole file.
- **Context:** cap conversation history. Long chats that resend the entire history with every message grow more expensive with each turn. Summarise or truncate older messages.
- **Output:** set `max_tokens` on every call to a value that fits the feature. A product description does not need 4,000 tokens.

Size limits also improve speed and often quality, because focused prompts produce focused answers.

## Step 5: Cap Agents and Retries

AI agents that call tools and the model repeatedly are powerful and risky. Put hard limits on them:

- Maximum number of steps or tool calls per task.
- Maximum total tokens per task.
- Timeouts for the whole task.
- Detection of repeated identical tool calls, which indicate a loop.

For retries, use exponential backoff with a small maximum number of attempts, and do not retry errors that will not succeed on repetition, such as invalid requests or exceeded quotas. During provider outages, fail gracefully instead of hammering the API.

## Step 6: Choose Models and Cache Deliberately

Cost control is also a design question:

- Use smaller, cheaper models for classification, extraction and short tasks, and reserve larger models for work that needs them.
- Cache results for identical requests, such as summaries of the same public document or answers to common questions.
- Use provider features that reduce cost for repeated content, such as prompt caching for long, stable system prompts, where available.
- Batch non-urgent work, where the provider offers discounted batch processing.

## Step 7: Budgets, Alerts and Monitoring

Provider dashboards let you set budgets, usage limits or notifications, depending on the provider and plan. Configure them, but treat them as a safety net. A provider-level hard cap that stops all AI usage protects your bank account but also stops your product for every customer.

Your own monitoring should answer, at any time:

- What did AI usage cost today, and how does it compare with yesterday and last week?
- Which users and organisations used the most?
- Which features and models drive cost?
- Did any user hit limits or trigger unusual patterns?

Alert on sudden changes, such as daily cost three times above the average, or one account consuming a large share of usage. A short daily email with these numbers catches most problems within hours.

## Retrieval and Embedding Costs Are Easy to Miss

Many AI features use retrieval: documents are split into chunks, turned into embeddings and stored for semantic search, and relevant chunks are added to the prompt. Each step has a cost that founders often overlook. Uploading a large archive can trigger thousands of embedding calls at once. Re-embedding every document after a small change multiplies that. And retrieving too many chunks per question inflates every prompt.

Apply the same discipline here as for chat. Limit upload sizes and the number of documents per plan, embed in the background with a queue that respects quotas, only re-embed chunks that actually changed, and cap the number and size of chunks added to each prompt. Record embedding usage in the same usage table, so your cost reports show the full picture rather than only chat completions.

## Free Tiers and Public Demos

Free usage is where most denial of wallet starts, because it is open to anyone who can create an account or visit a page. A few rules keep it under control. Give free users a small allowance that resets daily or monthly rather than a large one-time grant. Unlock more only after email confirmation, and expensive features only after payment details. Use cheaper models for free usage where quality allows. And put a global daily cap on all free usage combined, so that even a large wave of sign-ups cannot cost more than you decided in advance.

## Pricing That Matches Costs

Many founders discover denial of wallet from their own customers, not attackers: a plan with "unlimited AI" priced at a flat monthly fee attracts exactly the users who will use it most. Align pricing with usage. Include a generous but finite allowance per plan, offer top-ups or higher tiers and make heavy usage profitable rather than a loss. Your usage table from Step 2 gives you the data to set those numbers.

## Testing Your Controls

- Call your AI endpoint without a session and confirm it is rejected.
- Send a prompt larger than your limit and confirm it is refused before any model call.
- Exhaust a test user's quota and check the message and that no further provider calls happen.
- Fire many requests in parallel and confirm rate limiting.
- Run an agent task designed to loop and confirm the step limit stops it.
- Check that usage records match the provider's dashboard for a test day.

## Common Mistakes in AI-Built LLM Features

- Provider API keys in frontend code.
- Unauthenticated AI endpoints.
- No per-user quotas, only a provider-level budget.
- No `max_tokens` or input limits.
- Agents without step limits.
- Unlimited AI in flat-priced plans.
- No daily view of AI costs.

## How LaunchStudio Helps

In a Launch Ready or Launch & Grow project, we move model calls server-side, add authentication, quotas, rate limits, size limits and agent caps, set up usage tracking and cost alerts and help you align plan limits with real costs. Your Lovable, Bolt or v0 AI features keep their behaviour for normal users.

LaunchStudio is backed by Manifera's 120+ engineers, who build AI features into production systems for clients. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: A Weekend That Cost a Month of Revenue

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Almere runs an AI writing assistant for real estate agents, built with Bolt and Supabase. On Monday morning, the provider dashboard shows a weekend bill higher than the product's monthly revenue, and the account has hit its usage limit, so the assistant is down for paying customers.

The review finds an Edge Function that calls the model for any request without checking the session, no `max_tokens`, a "rewrite" feature that resends the entire conversation each time and a retry loop that triggers five retries on any error. Logs show a script calling the endpoint thousands of times from a few IP addresses.

The fix requires authentication, adds per-user daily and monthly token quotas by plan, per-user and per-IP rate limits, input and output limits, conversation truncation, a retry policy with backoff and a daily cost report with alerts.

**Result:** abusive traffic is rejected before reaching the model, AI cost per paying user becomes predictable and the assistant stays available.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically about one week.

## Frequently Asked Questions

### (Scenario: an AI feature on a public site) What is denial of wallet?

It is an attack or misuse pattern where someone triggers so many paid operations, such as LLM calls, that costs become unsustainable. OWASP lists it under LLM10:2025 Unbounded Consumption.

### (Scenario: a provider budget is already set) Is a spending limit at my AI provider enough?

No. A provider cap protects your bank account but stops AI for all customers when reached. Add per-user quotas, rate limits and size limits in your app so one user cannot exhaust the budget.

### (Scenario: chat features) Why do long conversations cost so much?

Many chat implementations resend the whole history with every message, so each turn costs more than the previous one. Truncate or summarise older messages and set output limits.

### (Scenario: an AI product preparing to scale) How does Manifera control AI costs for clients?

Manifera's engineers keep model calls server-side, enforce quotas and rate limits, choose models per task, cache results and monitor cost per customer and feature. LaunchStudio applies the same approach to AI-built apps.

### (Scenario: an agent that uses tools) How do I stop AI agents from running up costs?

Limit steps, tool calls, total tokens and time per task, detect repeated calls and stop tasks that exceed the limits with a clear message.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is denial of wallet?",
      "acceptedAnswer": { "@type": "Answer", "text": "Triggering so many paid operations that costs become unsustainable, listed by OWASP under LLM10:2025." }
    },
    {
      "@type": "Question",
      "name": "Is a spending limit at my AI provider enough?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, add per-user quotas, rate limits and size limits in your app." }
    },
    {
      "@type": "Question",
      "name": "Why do long conversations cost so much?",
      "acceptedAnswer": { "@type": "Answer", "text": "History is resent each turn; truncate or summarise and limit output." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera control AI costs for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Server-side calls, quotas, rate limits, model choice, caching and cost monitoring." }
    },
    {
      "@type": "Question",
      "name": "How do I stop AI agents from running up costs?",
      "acceptedAnswer": { "@type": "Answer", "text": "Cap steps, tool calls, tokens and time, and detect loops." }
    }
  ]
}
</script>
