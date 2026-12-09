CASE FILE: The double tap that became a double charge

SUBJECT: CheckoutSnel, a checkout flow for a niche e-commerce brand, built with Lovable by Britt Hofman, a founder in Alphen aan den Rijn. In every test: click pay, charged once, confirmation received.

INCIDENT: A customer on a weak mobile connection tapped "pay", saw no immediate response, and tapped again a few seconds later.

EVIDENCE:
- No idempotency key attached to the payment request.
- The second tap fired as an entirely separate charge.
- Both went through. The customer was billed twice for one order.
- Support caught it only when reconciling the day's transactions against order counts.
- Britt had never tested a slow network combined with a frustrated customer.

REMEDY (LaunchStudio, idempotency key implementation, frontend double-submit protection and server-side dedup, 4 business days, €700):
- Idempotency keys generated per checkout attempt and preserved through any retry.
- The pay button disabled after the first tap while a request is in flight.
- Server-side deduplication as a second layer for anything that slips past the frontend.

VERDICT: Not a single duplicate-charge support ticket since the fix. Payment retries now resolve safely.

STATEMENT: "I didn't even know 'idempotency key' was a real term until this happened. Now it's the one thing I check first in any payment code." - Britt Hofman

What happens in your checkout when a customer taps "pay" twice?

https://launchstudio.eu/en/blog/idempotency-keys-ai-payment-flows

#AINativeFounder #LaunchStudio #Manifera #PaymentReliability #NoDoubleCharge
