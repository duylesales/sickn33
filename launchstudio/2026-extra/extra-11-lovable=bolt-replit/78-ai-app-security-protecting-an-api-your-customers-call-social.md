Type an order number, get a competitor's order. Bezorgtijd, step by step.

STEP 1: The service
Tim Roozendaal built Bezorgtijd with Lovable, a delivery-slot and route-capacity service for 34 Dutch webshops around Tilburg and Breda, mostly furniture, garden and appliance retailers. Their shops call his API to show delivery windows at checkout.

STEP 2: The flaw
Endpoints verified the webshop's key, then trusted the identifiers in the request. Ask for order 88,412, and you got it, whoever it belonged to.

STEP 3: The discovery
A developer at one webshop typed an order number from a paper note into a test request, and recognised a competitor's name in the delivery address.

STEP 4: The wider audit
- Seven internal endpoints his own frontend used had become public the moment the API launched, one listing every capacity record.
- Update endpoints let a caller set the owning webshop on an order.
- One integration polling every two seconds, around the clock.
- An endpoint returning 40,000 capacity rows at once.
- Error responses quoting column names.
- Two webshops calling the API from browser JavaScript, with the key visible to every visitor.

STEP 5: The fix
Per-object authorisation on all 23 endpoints. Defined field lists on updates. Per-key rate limits with retry headers. Enforced pagination. Generic outward errors. Versioning, with current behaviour frozen as version one. Documentation with key-safety guidance. Both exposed keys rotated, with those integrations moved server-side. Everything tested from a second account.

STEP 6: The outcome
The reporting developer's employer expanded to three sister companies. Tim's per-key usage view now catches polling misconfigurations within a day. €4,400, completed in 8 business days.

"Seven endpoints my own website used quietly became public the day I published an API, and one of them listed every delivery slot for every retailer I had." - Tim Roozendaal

Does your API check who owns the record, or just that the key is valid?

https://launchstudio.eu/en/blog/ai-app-security-protecting-an-api-your-customers-call

#APISecurity #Ecommerce #Lovable #B2B #LaunchStudio #Manifera
