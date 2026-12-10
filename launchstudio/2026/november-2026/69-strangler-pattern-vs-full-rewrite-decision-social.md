An agency told Jonas Petrauskas his app needed a €55,000 rewrite. A second opinion said it needed two fixes.

Jonas had grown InvoiceLoop, an invoice-reconciliation SaaS built with Lovable, to 60 paying customers over a year. Then a large development agency reviewed the code and recommended starting over: a new stack, four months, €55,000. The AI-generated codebase, they said, was "not built to scale".

He nearly agreed. Then LaunchStudio's engineers looked, and found the opposite. The core reconciliation logic and the UI were genuinely well structured. The real problems were narrow. The Supabase database was unscoped, so any authenticated user could query other customers' invoices. And a synchronous reconciliation job froze the interface on large uploads.

So instead of a rewrite, LaunchStudio proposed a strangler-pattern engagement. Row Level Security scoped to auth.uid() went onto every customer-facing table, without touching the reconciliation UI. Large-file reconciliation moved into an asynchronous background job with a progress indicator. The interface his customers knew stayed exactly the same, while the two real bottlenecks were replaced underneath it. €2,900 with the Launch & Grow Package, modernised and deployed in 9 business days.

Data isolation was fully closed. Large reconciliation jobs that used to freeze the browser for up to 90 seconds now run in the background without blocking. And Jonas kept his whole product, spending a fraction of the €55,000 rebuild budget.

Before you approve a rewrite, has someone told you exactly which parts are broken?

https://launchstudio.eu/en/blog/strangler-pattern-vs-full-rewrite-decision

#LaunchStudio #Manifera #AISaaS #StranglerPattern #TechFounders
