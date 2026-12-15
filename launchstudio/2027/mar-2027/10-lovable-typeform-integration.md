---
Title: "Lovable Typeform Integration: Signed Webhooks, Hidden Fields and Clean Response Data"
Keywords: lovable typeform integration, typeform webhook signature, typeform hidden fields, typeform responses api, typeform supabase edge function, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Lovable Typeform Integration: Signed Webhooks, Hidden Fields and Clean Response Data

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lovable Typeform Integration: Signed Webhooks, Hidden Fields and Clean Response Data",
  "description": "A production guide to a Lovable Typeform integration: embedding forms, linking responses to users with hidden fields, receiving responses through webhooks verified with the Typeform-Signature header, understanding Typeform's timeout and retry rules, backfilling with the Responses API and handling personal data responsibly.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-05",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/lovable-typeform-integration" },
  "citation": [
    { "@type": "CreativeWork", "name": "Typeform Developers: Webhooks API", "url": "https://www.typeform.com/developers/webhooks/" },
    { "@type": "CreativeWork", "name": "Typeform Developers: Secure Your Webhooks", "url": "https://www.typeform.com/developers/webhooks/secure-your-webhooks/" },
    { "@type": "CreativeWork", "name": "Typeform Developers: Responses API", "url": "https://www.typeform.com/developers/responses/" },
    { "@type": "CreativeWork", "name": "Typeform Developers: Embed SDK", "url": "https://www.typeform.com/developers/embed/" },
    { "@type": "CreativeWork", "name": "Node.js Docs: Crypto", "url": "https://nodejs.org/api/crypto.html" }
  ]
}
</script>

A Lovable Typeform integration is a popular shortcut for onboarding questionnaires, intake forms, quote requests and customer surveys. Typeform handles the conversational design, logic jumps and mobile layout; your Lovable app shows the form and does something with the answers. Ask the AI to connect them and it will usually embed the form and add a webhook. In the demo, answers appear in Supabase within seconds.

What the demo does not show is whether those answers can be trusted. Anyone who finds your webhook URL can post fake responses. Answers arrive without any link to the logged-in user, so the AI matches them on email addresses people type differently. A temporary outage silently loses submissions, or Typeform disables the webhook entirely. This guide explains how to build a Typeform integration that holds up when real customers depend on it.

## Key Takeaways

- **Verify every webhook** with the `Typeform-Signature` header: an HMAC-SHA256 of the raw body, base64 encoded, prefixed with `sha256=`.
- **Use hidden fields** to pass your own user or account ID into the form, rather than matching responses by email.
- **Respond within 30 seconds** with a 2xx status. Typeform marks slower deliveries as failed and retries.
- **Never return 404 or 410 by accident.** Typeform disables the webhook immediately on those codes.
- **Make processing idempotent** using the response token, so retries do not create duplicates.
- **Backfill with the Responses API** after outages, and store only the answers you actually need.

## How Lovable Usually Connects Typeform

There are three common patterns in AI-generated code. The first embeds the form and, on the embed's "submit" callback in the browser, writes a row to Supabase saying the user completed onboarding. Like any browser event, that can be faked, and it contains no answers. The second calls the Typeform Responses API from the frontend with a personal access token, which exposes a credential that can read all your forms' responses. The third, the right starting point, sends Typeform webhooks to a Supabase Edge Function. Even that version usually skips signature checks and identity linking.

The goal is simple: the browser shows the form, Typeform sends the answers to your server with a signature, your server verifies, links and stores them.

## Step 1: Embed the Form With Hidden Fields

Typeform's Embed SDK offers inline, popup and slider embeds, and a React library. Whichever you choose, pass hidden fields. Hidden fields are values you put into the form's URL or embed configuration that the respondent does not see, but that come back with the response.

Typical hidden fields:

- `user_id`: the ID of the logged-in user in your app.
- `account_id`: the organisation or workspace, for multi-tenant products.
- `source`: where the form was opened, such as onboarding or settings.
- `form_version`: an internal label so you know which version of your questions was answered.

Hidden fields solve the "whose answers are these?" problem without asking people to type their email again. They are not secret, though: a technically curious user can change them in the URL. Treat them as a strong hint, and verify on the server that the `user_id` exists and that this user was expected to fill in this form. For sensitive cases, pass a short-lived, signed token instead of a raw ID and verify it when the response arrives.

## Step 2: Configure the Webhook With a Secret

Create the webhook in Typeform pointing to an Edge Function over HTTPS. Typeform's documentation states that new webhooks require HTTPS with a validated certificate; self-signed certificates do not work.

Then set a secret on the webhook. Typeform's guide on securing webhooks recommends generating a random string and saving it as the webhook secret through the API or dashboard. Store the same value as a Supabase Edge Function secret. From then on, every delivery is signed.

Keep separate forms or webhooks for staging and production, each with its own secret, so tests never write to your live database.

## Step 3: Verify the Typeform-Signature Header

Typeform sends the signature in the `Typeform-Signature` header. According to its documentation, you verify it by computing an HMAC-SHA256 of the raw request body using your secret, encoding the binary hash in base64, adding the prefix `sha256=` and comparing the result to the header.

In practice:

1. Read the raw body as bytes or text before parsing JSON.
2. Compute the HMAC with the webhook secret.
3. Base64 encode it and prepend `sha256=`.
4. Compare with the header using a constant-time comparison such as `crypto.timingSafeEqual` in Node or the Web Crypto equivalent in Deno.
5. If it does not match, return 401 or 403 and log the attempt.

The most common bug is computing the HMAC over parsed and re-serialised JSON. Even a different spacing or key order produces a different hash, and verification fails for genuine requests. Another is comparing strings with `===`, which can leak timing information.

## Step 4: Respond Fast and Process Later

Typeform's webhook documentation sets clear rules. Your endpoint must return a 2xx status to confirm receipt, and if it does not respond within 30 seconds, the delivery is marked as failed. The retry policy depends on the status code:

| Your response | What Typeform does |
| --- | --- |
| 2xx within 30 seconds | Delivery succeeded |
| 404 Not Found or 410 Gone | No retry; the webhook is disabled immediately |
| 429, 408 or similar temporary errors | Retries every few minutes for an extended period |
| Other error codes | Retries several times with increasing delays |

Two lessons follow. First, verify, store the raw response and return 200 quickly; do slow work such as sending emails, generating PDFs or calling AI models afterwards. Second, be careful with error handling. If your Edge Function returns 404 because a route changed during a deployment, Typeform switches the webhook off and new responses stop arriving until someone notices.

## Step 5: Make Processing Idempotent

Retries mean the same response may arrive more than once. Each Typeform response has a unique token. Store it in a column with a unique constraint, so the second insert is ignored or treated as an update. Do the same for side effects: if a response triggers a welcome email or a CRM update, record that the action was done for this token and skip it on repeats.

## Step 6: Map Answers to a Clean Data Model

Typeform responses contain answers keyed by field IDs and references, with types such as text, choice, number, date, email and file upload. Storing the raw JSON is fine for an audit trail, but your app should not depend on parsing it everywhere.

A clean structure:

- **`form_responses_raw`**: verified payloads with response token, form ID and received time. Access restricted to admins and server functions.
- **`onboarding_profiles`** or another domain table: the specific answers your product uses, in typed columns, linked to the user.

Use field references, which you can set in Typeform, rather than question titles to map answers. Titles change when someone improves the wording; references stay stable. When you change the form significantly, update the `form_version` hidden field so you can interpret older responses correctly.

## Step 7: Backfill With the Responses API

Even with a good setup, something will eventually go wrong: an outage, a deployment bug, a webhook disabled by an unexpected 404. Typeform's Responses API lets you retrieve submitted responses programmatically, so you can recover.

Build a small admin-only Edge Function, run manually or on a schedule, that fetches responses submitted since the last stored one and processes any missing tokens through the same idempotent pipeline. Keep the personal access token for this API in Edge Function secrets with only the scopes needed to read responses.

A daily reconciliation, comparing the number of responses in Typeform with the number in your database, is a cheap way to detect problems before customers do.

## Scores and Logic: Where Should Calculations Live?

Typeform can calculate scores, branch with logic jumps and show different endings. Founders often use this to qualify leads, recommend a plan or decide whether a client is a good fit. That works well for the respondent's experience, but be careful about where the decision that matters is made.

If a score only changes the thank-you message, keep it in Typeform. If it decides a price, unlocks a feature, assigns a coach or rejects an applicant, recalculate it on the server from the raw answers. Typeform's calculated variables arrive in the webhook and can be useful, yet your app should not rely on values it cannot check, and a teammate editing the form could change the formula without anyone noticing. Keep the business rule in code, with a test, and treat Typeform's score as a convenience.

Also record which form version produced which outcome. When a customer asks months later why they were placed in a certain plan, you want to show the answers and the rule that applied at that time.

## File Uploads in Forms

If your form includes file upload questions, the webhook contains links to the files rather than the files themselves. Decide whether your app needs copies. If it does, download them on the server and store them in a private Supabase Storage bucket with proper access rules, and check file type and size before processing. Never show uploaded files to other users without checking permissions, and do not render them inline without care, because uploaded documents and images can contain unexpected content.

## Privacy and Data Minimisation

Typeform makes it easy to ask many questions. Each answer is data you are responsible for.

- Ask only what you will use. Every optional question is a liability as well as an insight.
- Tell respondents why you ask, especially for sensitive topics such as health, finances or family situations.
- Keep Typeform in your privacy notice and records of processing as a processor.
- Set a retention period for responses in Typeform itself; once answers are stored in your database, you may not need them to stay in Typeform indefinitely.
- Restrict who on your team can see raw responses.

## Testing Before Launch

- Submit the form as a logged-in user and confirm the response links to the right account.
- Send a webhook with a wrong signature and confirm it is rejected.
- Replay a valid webhook and confirm no duplicate rows or emails.
- Make the Edge Function slow on purpose and check Typeform's delivery log.
- Temporarily return an error, then run the backfill and confirm missing responses are recovered.
- Change a question title and confirm your mapping still works through references.

## Common Mistakes in AI-Built Typeform Integrations

- Marking forms as completed based on the browser submit event.
- Personal access tokens in frontend code.
- No webhook secret, or signatures computed over parsed JSON.
- Matching responses to users by typed email addresses.
- Slow handlers that exceed 30 seconds and trigger retries.
- Returning 404 or 410 during deployments, which disables the webhook.
- No unique constraint on the response token.

## How LaunchStudio Helps

In a Launch Ready project, we set up hidden fields or signed tokens for identity, add a webhook secret and verification, build fast and idempotent processing, map answers to clean tables and add a backfill and reconciliation job. You keep your Typeform design and Lovable screens.

LaunchStudio is powered by Manifera, a software development company with more than 11 years of experience. Our engineers have shipped 160+ projects for clients, and now they help founders launch theirs. Meet us at Herengracht 420 in Amsterdam; development happens at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Onboarding Answers That Went Missing

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Tilburg runs a nutrition coaching app built with Lovable, where new clients complete an intake questionnaire in Typeform before their first session. Coaches report that some intake answers never appear, and a few clients see someone else's dietary preferences in their profile.

The review finds that responses are matched to users by the email typed in the form, which fails for typos and links shared family addresses to the wrong person. The webhook has no secret, the handler calls an AI summary step inline and regularly exceeds 30 seconds, and a route rename during a deployment returned 404, which disabled the webhook for two days.

The fix adds signed tokens as hidden fields, signature verification, a fast handler that stores raw responses and processes them in the background, a unique constraint on response tokens and a nightly backfill through the Responses API.

**Result:** every intake links to the right client, missing responses are recovered automatically and the webhook stays enabled through deployments.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically about one week.

## Frequently Asked Questions

### (Scenario: an onboarding questionnaire) How do I link Typeform responses to the logged-in user?

Pass the user ID, or better a short-lived signed token, as a hidden field in the embed. Verify it on the server when the webhook arrives instead of matching responses by typed email addresses.

### (Scenario: a public webhook endpoint) How do I verify a Typeform webhook?

Set a secret on the webhook, compute an HMAC-SHA256 of the raw body with that secret, base64 encode it, prefix it with sha256= and compare it to the Typeform-Signature header in constant time.

### (Scenario: a webhook that stopped working) Why did Typeform disable my webhook?

Typeform disables a webhook immediately when your endpoint returns 404 or 410. Avoid those codes during deployments and use the Responses API to backfill missed responses.

### (Scenario: forms feeding a larger platform) How does Manifera build form and data integrations?

Manifera's engineers verify every incoming payload, link data to users with signed identifiers, process asynchronously and reconcile regularly. LaunchStudio applies the same approach to Lovable apps.

### (Scenario: slow processing with AI summaries) What happens if my webhook takes too long?

Typeform marks deliveries that take longer than 30 seconds as failed and retries them. Store the response and return 200 quickly, then do slow work in the background.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How do I link Typeform responses to the logged-in user?",
      "acceptedAnswer": { "@type": "Answer", "text": "Pass a user ID or signed token as a hidden field and verify it on the server." }
    },
    {
      "@type": "Question",
      "name": "How do I verify a Typeform webhook?",
      "acceptedAnswer": { "@type": "Answer", "text": "Compare a base64 HMAC-SHA256 of the raw body, prefixed with sha256=, to the Typeform-Signature header." }
    },
    {
      "@type": "Question",
      "name": "Why did Typeform disable my webhook?",
      "acceptedAnswer": { "@type": "Answer", "text": "It was disabled after a 404 or 410 response; avoid those codes and backfill via the Responses API." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build form and data integrations?",
      "acceptedAnswer": { "@type": "Answer", "text": "Verified payloads, signed identifiers, asynchronous processing and reconciliation, applied by LaunchStudio." }
    },
    {
      "@type": "Question",
      "name": "What happens if my webhook takes too long?",
      "acceptedAnswer": { "@type": "Answer", "text": "After 30 seconds Typeform marks it failed and retries; respond fast and process later." }
    }
  ]
}
</script>
