CASE FILE: The receipt totals that were sometimes invented

SUBJECT: Bonnetjesbox, an expense-processing tool for small businesses, built in Lovable by Kasper Lund. Photographed receipts go to a model that extracts vendor, date, total and VAT, written straight into the customer's expense records.

PATTERN: Accurate on clear photos. Unreliable on creased receipts, faded thermal paper or awkward angles. The model returned a plausible total regardless, with no validation and no sign of uncertainty.

INCIDENT: A customer's bookkeeper found a €340 expense for a receipt that actually totalled €34.

EVIDENCE:
- A review of three months of data found 47 entries where the extracted total appeared nowhere in the receipt image.
- Some had already gone into VAT returns.

REMEDY (output validation and fallback handling, delivered in 3 business days):
- Structured output with schema validation.
- The extracted total checked against the text found in the image, and flagged when absent.
- One retry on invalid output, then a fallback to manual entry with the image shown.
- A visible marker on any entry needing review.
- Correction tracking.

MEASURE: The correction rate, 14% at first, became the yardstick for judging later changes.

FOLLOW-UP: The 47 historical entries were flagged for the affected customers to re-check.

STATEMENT: "It never said 'I could not read this'. It always returned a number, and thirty of those numbers went into someone's tax return." - Kasper Lund

What does your AI feature do when it can't actually read the input?

https://launchstudio.eu/en/blog/what-to-do-when-the-model-returns-nonsense

#AIReliability #SaaS #Fintech #IndieHacker #LaunchStudio #Manifera
