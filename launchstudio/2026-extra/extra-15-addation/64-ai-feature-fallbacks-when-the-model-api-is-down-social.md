CASE FILE: The Monday morning failures

SUBJECT: Bonnetjesbot, built by Maarten Oosterhuis with Bolt and Supabase. Employees photograph receipts, and an AI model extracts supplier, date, amount and VAT for expense claims. Usage peaks on Monday mornings, when the previous week's receipts come in.

INCIDENTS: On several Mondays, the provider rate-limited the account. Once, there was a two-hour partial outage. Each time, uploads failed with an error, employees had to retake photos later, and some gave up.

EVIDENCE:
- The model was called synchronously during upload.
- No timeout, no retries, no alternative.
- Failed extractions discarded the uploaded image.
- No record of which receipts were waiting.
- Support learned about problems from customers.

REMEDY (LaunchStudio, 9 business days, €3,500):
- Upload separated from extraction: receipts saved to private storage immediately with a pending status, extraction run from a queue.
- Timeouts and retries with exponential backoff and jitter, respecting rate limit headers.
- A circuit breaker switching to a secondary model from another provider, processed in the EU under the same data commitments.
- If both are unavailable, jobs stay queued and process automatically on recovery.
- Schema validation, one retry, then manual entry with prefilled fields.
- A clear status per receipt, a notification on completion, and monitoring alerts when error rates or queue length rise.

VERDICT: On the next provider incident, a Monday morning rate-limit episode, employees noticed nothing beyond receipts taking a minute longer. Over the following quarter, no receipt was lost, and support tickets about failed uploads dropped to zero.

STATEMENT: "I used to dread Monday mornings. Now the queue absorbs the peak and the fallback absorbs the outages." - Maarten Oosterhuis

What happens to your users' uploads when your model API goes down?

https://launchstudio.eu/en/blog/ai-feature-fallbacks-when-the-model-api-is-down

#AIReliability #LLM #Resilience #FinTech #AIFounder #LaunchStudio #Manifera
