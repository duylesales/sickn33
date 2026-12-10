Got an AI endpoint behind a login? Tick what's true:

☐ Creating an account takes seconds
☐ There's no email verification
☐ There's no limit on requests per account
☐ No spending cap is set at the model provider
☐ No alert fires on unusual usage

How many did you tick? Nadia el Amrani's app ticked all five.

Nadia built Taalmaatje in Lovable, a conversation-practice app for people learning Dutch, using a commercial language model for exercises and corrections. 340 users, mostly around Eindhoven, on a modest subscription. She reasonably assumed a required login was protection.

What happened:
✔ Someone registered and extracted the request format
✔ They used the endpoint as a free translation service
✔ Roughly 60,000 calls over nine days, from a handful of scripted accounts
✔ The model provider's invoice arrived before any alert did

Four business days fixed it: per-account rate limits scaled to subscription tier, email verification before the endpoint becomes available, provider-level bot protection, a hard monthly spending cap at the model provider, progressive delays on repeated signups from one address, and an alert when usage passes twice the daily average.

Model costs fell to roughly 4% of the peak month and have tracked subscriber numbers since. The alert has fired twice, both for legitimate exam-season spikes, which Nadia calls reassuring rather than annoying. Rate limiting, verification, bot protection, spending caps and alerting: €1,750.

"I thought requiring a login was the limit. It turned out the login took fifteen seconds to get and nothing happened after that." - Nadia el Amrani

How many requests can one fresh account make to your AI endpoint today?

https://launchstudio.eu/en/blog/rate-limiting-and-abuse-protection-for-ai-apps

#Cybersecurity #RateLimiting #AIAppSecurity #CloudCosts #LaunchStudio #Manifera
