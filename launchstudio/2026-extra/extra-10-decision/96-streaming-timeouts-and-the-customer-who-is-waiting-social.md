"It doesn't work with big contracts." The real reason, step by step.

STEP 1: The product
Nora Bakkali runs Contractlens, a contract-review tool for small legal practices, built in Lovable. Uploaded contracts were analysed by a model and returned as a summary with flagged clauses.

STEP 2: The setup
The analysis ran inside a normal request on a serverless platform with a 30-second limit.

STEP 3: The failure
For anything over about fifteen pages, the call ran past 30 seconds and the platform killed the request, returning a generic error.

STEP 4: The hidden cost
The model call kept running and completed on the provider's side. She paid for every failed analysis.

STEP 5: The multiplier
Customers saw an error and uploaded again, often three or four times, multiplying the cost of a document that never succeeded.

STEP 6: The misreading
Roughly a fifth of uploads were failing. Customers reported "the product doesn't work with big contracts", and Nora took it as a model limitation, not a timeout.

STEP 7: The fix
Analysis moved to a background job with per-section progress. Results stored durably, so customers can close the tab. A shorter internal timeout with one retry on transient failures. Cancellation that actually stops the work. A clear expectation shown before starting.

STEP 8: The result
Long-contract failures went to zero, and the duplicate-upload spend disappeared. Background processing and progress reporting: 3 business days.

"I thought the model could not handle long contracts. The model handled them fine every single time - my hosting platform hung up before the answer came back." - Nora Bakkali

Is your slow AI call running inside a request with a timeout?

https://launchstudio.eu/en/blog/streaming-timeouts-and-the-customer-who-is-waiting

#AIUX #SaaS #LegalTech #IndieHacker #LaunchStudio #Manifera
