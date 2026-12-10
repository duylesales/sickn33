PulseHR before and after it could bill its own customers.

Eva Martens, an HR consultant in Tilburg, built an AI tool in Lovable that analyses anonymous employee survey responses, finding sentiment and themes and writing executive summaries. After a single demo, three enterprise HR directors asked to pilot it. She couldn't onboard them.

BEFORE ➜ AFTER

All companies' survey data mixed in one database ➜ Multi-tenant architecture with strict company-level isolation, each company in a separate Supabase schema partition
AI summaries occasionally drawing on other companies' surveys ➜ Tenant isolation that makes that impossible
Manual invoicing by email ➜ Stripe subscriptions with per-employee pricing
No usage limits: one pilot uploaded 2,000 responses in a week, costing €340 in OpenAI fees ➜ OpenAI calls through a server-side proxy with company-level caching and usage metering
Reports assembled by hand ➜ Automated PDF reports with company branding, delivered by SendGrid

LaunchStudio rebuilt the backend in 15 business days. €6,800 with the Launch & Grow Package including multi-tenant architecture.

PulseHR launched with 5 enterprise clients in its first quarter, paying between €399 a month for 50 employees and €1,299 a month for 500. Recurring revenue reached €3,795 a month within 90 days, with AI costs settling at 12% of revenue thanks to aggressive caching.

"I had enterprise clients ready to pay but no way to separate their data or charge them. LaunchStudio turned my single-user prototype into a multi-tenant SaaS in two weeks. The billing infrastructure alone would have taken me months." - Eva Martens

Could you onboard three enterprise customers tomorrow without mixing their data?

https://launchstudio.eu/en/blog/ai-saas

#SaaS #TechFounders #SoftwareArchitecture #AISaaS #LaunchStudio #IndieHackers
