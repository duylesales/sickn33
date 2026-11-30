---
title: "Product Configurator and CPQ Development: Selling Configurable Products Without Spreadsheet Chaos"
keywords: "product configurator development, cpq software development, configure price quote for manufacturers, 3d product configurator, rules engine for configurable products"
buyer_stage: "Consideration"
target_persona: "Commercial Director / CTO at a manufacturer"
---

# Product Configurator and CPQ Development: Selling Configurable Products Without Spreadsheet Chaos

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Product Configurator and CPQ Development: Selling Configurable Products Without Spreadsheet Chaos",
  "description": "A practical guide to developing product configurators and configure-price-quote (CPQ) software for manufacturers and wholesalers: why spreadsheet configurators fail, modelling products and rules, constraint solving, pricing logic, quote generation and approvals, 3D and visual configuration, integration with ERP, CRM and PLM, B2B portals and dealer channels, performance, governance of product knowledge, build versus buy, a worked example and a phased roadmap.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-02",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/product-configurator-cpq-development"},
  "about": [{"@type": "Thing", "name": "Configure price quote"}, {"@type": "Thing", "name": "Product configurator"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Google OR-Tools", "url": "https://developers.google.com/optimization"},
    {"@type": "CreativeWork", "name": "Google OR-Tools: CP-SAT solver", "url": "https://developers.google.com/optimization/cp/cp_solver"},
    {"@type": "CreativeWork", "name": "Khronos Group: glTF", "url": "https://www.khronos.org/gltf/"},
    {"@type": "CreativeWork", "name": "three.js", "url": "https://threejs.org/"},
    {"@type": "CreativeWork", "name": "web.dev: Web Vitals", "url": "https://web.dev/articles/vitals"},
    {"@type": "CreativeWork", "name": "Enterprise Integration Patterns", "url": "https://www.enterpriseintegrationpatterns.com/"}
  ]
}
</script>

A manufacturer of industrial doors sells products in thousands of possible variants: dimensions, materials, insulation values, colours, glazing, motorisation, safety options, mounting types. Only a few senior sales engineers know which combinations are technically possible, how they affect the price and which parts the factory needs. Their knowledge lives in a large spreadsheet with hidden tabs and macros. Quotes take days, errors reach production, and when two of those engineers retire next year, the company will lose much of its configuration knowledge.

Product configurators and configure-price-quote software, usually called CPQ, address exactly this problem. They capture product knowledge as structured rules, guide sales staff, dealers or customers through valid choices, calculate prices consistently and generate quotes, bills of materials and production data automatically. For manufacturers and wholesalers of configurable products, a configurator can shorten quote cycles, reduce errors and open new sales channels. This guide explains how to design and build one.

## Key Takeaways

- **A configurator turns tacit product knowledge into explicit, maintainable rules.** That is its most important long-term value.
- **Model products, options and constraints carefully**; the data model determines everything else.
- **Separate configuration rules, pricing rules and production rules**, each with clear owners.
- **Constraint solving** guarantees that only valid configurations can be created.
- **Integrate with ERP, CRM and product data systems** so quotes turn into orders and production data without retyping.
- **Visual and 3D configuration** helps customers and dealers, but the rules engine is the core.
- **Governance of product knowledge** is as important as the software.

## Why Spreadsheet Configurators Fail

Spreadsheets are a natural starting point, but they break down as products and teams grow:

- **Knowledge concentration** in a few people who understand the formulas.
- **Version chaos**, with sales staff using outdated copies.
- **No validation** of combinations beyond what the author anticipated.
- **Inconsistent pricing**, especially with discounts and regional price lists.
- **Manual transfer** of configurations into ERP orders and production documents.
- **No access for dealers or customers** without exposing the whole spreadsheet.
- **Hard to change** when products are updated.

## What a Configurator Does

| Capability | Description |
| --- | --- |
| Guided selling | Leads users through choices, showing only compatible options |
| Validation | Prevents or flags invalid combinations |
| Pricing | Calculates list prices, surcharges, discounts and customer-specific prices |
| Visualisation | Shows images, 2D drawings or 3D models of the configuration |
| Quote generation | Produces professional quotes with descriptions, prices and terms |
| Approvals | Routes non-standard discounts or special configurations for approval |
| Output to operations | Generates bills of materials, routing information or order lines for ERP |
| Reuse | Saves configurations, copies previous quotes, compares variants |

## Modelling Products and Options

The product model is the foundation:

- **Product families** with shared structures, such as door types.
- **Attributes and options**, such as width, height, material and colour, with allowed values or ranges.
- **Option dependencies**: some options only appear when others are chosen.
- **Components**: the parts and subassemblies that a configuration requires.
- **Derived values**: calculated properties such as weight, area or required motor power.
- **Lifecycle**: valid-from and valid-until dates for options and prices.

Spend time with product managers and engineers to model the real structure. Shortcuts here lead to rules that are hard to maintain.

## Configuration Rules and Constraint Solving

Rules express what is allowed:

- **Compatibility rules**: glass panels are not available with steel cladding.
- **Requirement rules**: doors above a certain width require a reinforced frame.
- **Range rules**: maximum height depends on the chosen motor.
- **Calculation rules**: insulation value depends on panel type and thickness.
- **Default rules**: suggested choices for common cases.

Simple configurators implement rules as conditional logic. For complex products with many interacting constraints, constraint solvers are more robust: they determine which options remain valid given current choices and can suggest complete valid configurations. Open-source tools such as Google OR-Tools, with its CP-SAT constraint programming solver, illustrate the technology; specialised configuration engines offer domain-specific modelling on top of similar principles.

Constraint-based approaches have practical benefits:

- **Consistent validation** regardless of the order in which users make choices.
- **Explanations** of why an option is unavailable.
- **Completion**: automatically filling remaining choices with valid defaults.
- **Maintainability**: rules are declared once, not duplicated across screens.

## Pricing Logic

Pricing in configurable products is often complex:

- **Base prices per product family.**
- **Option surcharges**, fixed or dependent on dimensions or quantities.
- **Formula-based prices**, such as price per square metre with minimums.
- **Customer-specific prices and discounts** from the ERP or contracts.
- **Regional price lists and currencies.**
- **Volume and project discounts.**
- **Margin checks**, preventing quotes below cost or minimum margin.

Keep pricing rules separate from configuration rules. Sales and finance own pricing; engineering owns technical constraints. Mixing them makes changes risky.

## Quotes, Approvals and Documents

A configurator becomes CPQ when it supports the full quote process:

- **Quote creation** with multiple lines, each a configured product.
- **Quote documents** generated as branded PDFs with descriptions, images, technical data, prices, terms and validity.
- **Approval workflows** for discounts beyond thresholds or non-standard configurations.
- **Revisions and versions** of quotes, with history.
- **Conversion to order** with one click, creating ERP orders with all configuration details.
- **Follow-up** through CRM integration, so sales sees quote status and pipeline.

## Visual and 3D Configuration

Visualisation helps customers understand what they buy and reduces errors:

- **Images and renders** per option combination, generated or composed in layers.
- **2D drawings** with dimensions for technical buyers.
- **Interactive 3D models** in the browser, built with web graphics libraries such as three.js and efficient formats such as glTF, a standard from the Khronos Group for transmitting 3D assets.
- **Augmented reality** previews on mobile devices for some products.

3D configurators are impressive in demos, but they depend on a solid rules engine and on 3D assets that match the product model. Plan asset production, performance on mid-range devices and loading times carefully; heavy 3D scenes can slow pages down and hurt Core Web Vitals, which web.dev describes as key indicators of user experience.

## Integration With ERP, CRM and PLM

A configurator rarely stands alone:

| System | Data flow |
| --- | --- |
| ERP | Prices, customer data, item master, orders, bills of materials, production orders |
| CRM | Accounts, opportunities, quote status, sales pipeline |
| PLM or engineering systems | Product structures, components, engineering changes |
| PIM | Product descriptions, images, marketing content |
| Webshop or B2B portal | Self-service configuration and ordering |
| CAD | Drawings or models generated from configurations |

Design integration carefully, using established patterns for message translation and routing, such as those described in Enterprise Integration Patterns. The most valuable integration is usually the generation of a correct ERP order and bill of materials from a configuration, because it eliminates manual retyping between sales and production.

## Channels: Sales, Dealers and Customers

Configurators can serve several channels:

- **Internal sales and sales engineers**: full functionality, cost and margin visibility.
- **Dealers and partners**: their own prices, margins and quotes for their customers.
- **End customers**: simplified self-service with visualisation and request-for-quote or direct ordering.

Each channel needs different permissions and views. Dealers must not see internal costs; customers may need simplified language. A shared rules engine with channel-specific user interfaces avoids duplicating product knowledge.

## Performance and User Experience

Configuration must feel immediate:

- **Fast rule evaluation**, so options update instantly as users choose.
- **Clear feedback** when choices conflict, with suggestions.
- **Progressive disclosure**, showing advanced options only when needed.
- **Saving and sharing** configurations.
- **Mobile-friendly design** for field sales and customers.
- **Accessibility** for public-facing configurators.

Test with real users: sales staff, dealers and customers have different expectations and expertise.

## Governance of Product Knowledge

The configurator is only as good as its rules. Establish:

- **Ownership**: product managers and engineers own configuration rules; sales and finance own pricing.
- **Change processes**: new options, discontinued components and price changes follow a defined workflow with testing.
- **Testing of rules**: automated tests with known valid and invalid configurations, and expected prices.
- **Versioning**: rules and prices with effective dates, so quotes remain reproducible.
- **Tools for maintainers**: rule editors that product experts can use without developers for routine changes.

Treat product knowledge as a strategic asset. Capturing it is often the hardest and most valuable part of the project.

## Testing Rules and Prices Automatically

Rules interact in ways that are hard to predict, so every change can break an existing configuration somewhere else. Build a regression suite of known configurations: valid combinations that must remain possible, invalid ones that must stay blocked and expected prices for representative cases in each price list and currency. Historical orders are an excellent source, because they represent configurations that were actually sold and produced. Run the suite automatically whenever rules or prices change, before they are published to sales and dealers. Product experts should be able to add test cases themselves, ideally from within the rule editor, so testing grows with the product range.

## Engineer-to-Order and Special Requests

Not every request fits the configurator. Customers ask for non-standard dimensions, special materials or modifications that require engineering review. A good CPQ process handles this explicitly instead of forcing users back to email. Allow sales to mark a configuration as a special request, capture the deviation in structured fields and attach drawings, route it to engineering with a deadline and record the engineering decision, additional cost and lead time on the quote. Over time, analyse which special requests recur; frequent ones are candidates for new standard options, which makes the configurator grow with the market rather than lag behind it. Track the turnaround time of engineering reviews too, because slow special requests are often where competitors win deals.

## Lead Times, Capacity and Delivery Promises

Customers want to know not only the price but also when they will receive the product. Delivery dates for configurable products depend on component availability, production capacity and the complexity of the configuration. Integrating lead time logic into the configurator, at least as standard lead times per option and product family, and ideally with capacity information from production planning, lets sales give credible delivery promises during the conversation. Showing which options extend lead time also helps customers choose: a slightly different colour with stock availability may be preferable to a long wait. Sales staff appreciate this transparency because it prevents uncomfortable calls after the order.

## Data Quality and Master Data

A configurator exposes weaknesses in master data quickly. Missing component costs, outdated item numbers, inconsistent units of measure and incomplete descriptions all lead to wrong prices or broken bills of materials. Before go-live, clean the item master for all components the configurator uses, agree which system owns each attribute and set up a process so that engineering changes in PLM or ERP reach the configurator in time. A small data steward role, often within product management, keeps configurator data and ERP master data aligned after launch, and catches discrepancies before customers do.

## Measuring Success

Track quote turnaround time, quote-to-order conversion, the share of quotes created without sales engineer involvement, error rates in orders reaching production, discount levels and margin per configuration, dealer adoption and the number of special requests. Compare these with the baseline from before the configurator. Metrics also guide the roadmap: high error rates in one product family point to missing rules, while low dealer adoption may point to usability issues or missing dealer-specific features.

## Build or Buy?

| Option | Fits when |
| --- | --- |
| Standard CPQ platform | Products fit the platform's modelling approach; strong CRM integration needed |
| CPQ module of ERP | Configuration rules are moderate and ERP is central |
| Custom configurator | Highly specific products, rules or visualisation; integration across several systems; configurator is a competitive differentiator |
| Hybrid | Rules engine or solver from a vendor, custom user interfaces and integrations |

Custom development makes sense when the configurator is part of your competitive advantage, for example when dealers and customers choose you because configuring and ordering is easier than with competitors.

## A Worked Example: Industrial Doors

Return to the door manufacturer. The project starts with modelling workshops in which sales engineers, product managers and production planners map door families, options, dimensions and the rules that link them. They discover rules nobody had written down, such as a dependency between wind load class, width and the required track type. The rules are implemented in a constraint-based engine, with automated tests based on a few hundred historical orders whose configurations are known to be correct. Pricing is modelled separately: base prices per square metre, option surcharges, customer-specific discounts from the ERP and a minimum margin check.

The first release targets internal sales: guided configuration, instant prices, quote PDFs and one-click conversion to ERP orders with bills of materials. Quote turnaround drops from days to minutes for standard configurations, and production errors caused by incompatible options largely disappear. The second release opens a dealer portal with dealer prices and a simplified interface, and a third adds 2D drawings generated from the configuration. The retiring sales engineers spend their last months reviewing and extending the rules, so their knowledge stays with the company.

## A Phased Roadmap

1. **Discovery**: products, channels, rules, pricing, integrations and pain points.
2. **Product and rule modelling** for one or two product families.
3. **Rules engine and pricing** with automated tests.
4. **Internal sales release** with quotes and ERP order integration.
5. **Expand product families** and refine rules.
6. **Dealer and customer channels.**
7. **Visualisation** and advanced features.
8. **Continuous governance** of rules and prices.

## Common Mistakes

- Building a 3D showcase before the rules engine is reliable.
- Mixing pricing and technical rules in one undifferentiated logic.
- Hard-coding rules in user interface code.
- No automated tests for rules and prices.
- Ignoring ERP integration, leaving manual order entry in place.
- Relying on one developer to maintain rules instead of empowering product experts.
- Launching with dirty master data, so prices and bills of materials are wrong from day one.
- Forcing special requests back into email instead of capturing them in the quote process.
- Ignoring lead times, so quotes are correct on price but unrealistic on delivery.

A configurator is ultimately a store of company knowledge that sells. Built on a clean model, maintained by the people who understand the products and connected to the systems that produce and deliver them, it makes complex products as easy to buy as simple ones.

## Security and Commercial Confidentiality

Configurators contain commercially sensitive information: cost prices, margins, discount structures and engineering details. Different users must see different things. Internal sales may see margins; dealers see their own purchase prices and recommended retail prices; customers see only their prices. Enforce these rules on the server, not by hiding fields in the interface, and log access to cost and margin data. For public configurators, protect pricing APIs against scraping by competitors through rate limits and by exposing only what the user is entitled to see. Treat product rule exports and engineering data with the same care, because they represent years of accumulated expertise.

## How Manifera Builds Configurators

Manifera develops product configurators and CPQ solutions for manufacturers and wholesalers: product and rule modelling with your experts, constraint-based rules engines, pricing logic, quote and approval workflows, ERP and CRM integration, dealer and customer portals and visualisation from images to interactive 3D. Our engineers in Ho Chi Minh City build and maintain the solutions, while our Amsterdam office at Herengracht 420 runs the modelling workshops with your product and sales teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Commercial director) How quickly can a configurator pay off?

Often through shorter quote cycles, fewer production errors and new dealer or online channels. Measure current quote turnaround, error rates and sales capacity to build a business case.

### (Scenario: CTO) Should we use a constraint solver or simple rules?

Simple rules suffice for products with few interactions. For many interacting options, constraint-based engines give consistent validation, explanations and auto-completion, and are easier to maintain.

### (Scenario: Product manager) Who should maintain the rules?

Product managers and engineers for technical rules, sales and finance for pricing, using rule editors and automated tests, with developers supporting complex changes.

### (Scenario: IT manager) How does the configurator connect to our ERP?

Typically by reading customers, items and prices from the ERP and creating orders with bills of materials or configuration details, through APIs or an integration layer.

### (Scenario: Marketing manager) Should our public website include a configurator?

For many configurable products, yes: it engages buyers and captures qualified leads. CEO Herre Roelevink notes that a well-structured configurator with clear product information also helps search engines and AI assistants understand and recommend your product range.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Commercial director) How quickly can a configurator pay off?", "acceptedAnswer": {"@type": "Answer", "text": "Through shorter quote cycles, fewer errors and new channels; measure current baselines."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we use a constraint solver or simple rules?", "acceptedAnswer": {"@type": "Answer", "text": "Simple rules for few interactions; constraint engines for many interacting options."}},
    {"@type": "Question", "name": "(Scenario: Product manager) Who should maintain the rules?", "acceptedAnswer": {"@type": "Answer", "text": "Product experts for technical rules, sales and finance for pricing, supported by tests."}},
    {"@type": "Question", "name": "(Scenario: IT manager) How does the configurator connect to our ERP?", "acceptedAnswer": {"@type": "Answer", "text": "By reading master data and prices and creating orders with bills of materials."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Should our public website include a configurator?", "acceptedAnswer": {"@type": "Answer", "text": "For many configurable products yes, to engage buyers and capture leads."}}
  ]
}
</script>
