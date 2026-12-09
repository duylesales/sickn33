---
Title: "Prototype Pollution in JavaScript Apps: A Quiet Risk in AI-Generated Code"
Keywords: prototype pollution in javascript apps, prototype pollution ai-generated code, __proto__ vulnerability, deep merge security node.js, cwe-1321 prototype pollution, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# Prototype Pollution in JavaScript Apps: A Quiet Risk in AI-Generated Code

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Prototype Pollution in JavaScript Apps: A Quiet Risk in AI-Generated Code",
  "description": "An explanation of prototype pollution in JavaScript apps built with Cursor, Bolt, Lovable or v0: how merging untrusted JSON can modify Object.prototype, what attackers can achieve on the server and in the browser, which AI-generated patterns create the risk and how to prevent it with schema validation, safe merges, null-prototype objects, Maps and dependency updates.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-10",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/prototype-pollution-javascript" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Prototype Pollution Prevention", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "PortSwigger Web Security Academy: Prototype Pollution", "url": "https://portswigger.net/web-security/prototype-pollution" },
    { "@type": "CreativeWork", "name": "MITRE CWE-1321: Prototype Pollution", "url": "https://cwe.mitre.org/data/definitions/1321.html" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: Object.create()", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/create" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: Map", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: Object.freeze()", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/freeze" }
  ]
}
</script>

Prototype pollution in JavaScript apps is a vulnerability that sounds academic until it turns an ordinary settings endpoint into a way to make every user an admin. In JavaScript, almost every object inherits properties from `Object.prototype`. If an attacker can add a property to that shared prototype, the property appears on every object in the application that does not define it itself. A check like `if (user.isAdmin)` can suddenly be true for everyone.

AI-generated code creates the conditions for prototype pollution more often than you might expect: deep merging user-supplied JSON into configuration objects, building nested objects from query strings, copying form data into existing objects with recursive helpers. This guide explains how the attack works, what it can do in Node.js and in the browser, and how to prevent it.

## Key Takeaways

- **JavaScript objects share a prototype.** Polluting `Object.prototype` affects every ordinary object in the process or page.
- **The usual entry point is a recursive merge or set operation** on untrusted input containing keys like `__proto__`, `constructor` or `prototype`.
- **Impact ranges from privilege escalation and logic bypass to crashes and, with the right gadgets, code execution or XSS.**
- **Validate input against a schema** that only allows expected keys.
- **Use safe data structures**: `Map` or objects created with `Object.create(null)` for user-keyed data.
- **Keep libraries updated**; many merge and query parsing libraries have had prototype pollution fixes.

## How the Attack Works

PortSwigger's Web Security Academy describes prototype pollution as the ability to add arbitrary properties to global object prototypes, which are then inherited by user-defined objects. MITRE tracks it as CWE-1321.

A simplified example: a server accepts a JSON body to update user preferences and deep merges it into a defaults object:

`deepMerge(settings, req.body)`

If the body is `{"__proto__": {"isAdmin": true}}`, a naive recursive merge walks into `settings.__proto__`, which is `Object.prototype`, and sets `isAdmin` on it. From then on, `{}.isAdmin` is `true`. Any later code that checks `user.isAdmin` on a user object without an own `isAdmin` property now sees `true`.

On a server, the pollution persists for the lifetime of the process, affecting every subsequent request until a restart.

## What Attackers Can Do

The impact depends on which properties the rest of the code reads, which security researchers call gadgets:

| Context | Possible impact |
| --- | --- |
| Authorisation checks reading optional flags | Privilege escalation, such as admin access |
| Configuration objects with defaults | Changed behaviour, disabled security options |
| Template engines or child process options | In some libraries, code execution on the server |
| Browser code reading optional properties for DOM | DOM-based XSS through polluted values |
| Any code iterating objects | Unexpected properties causing crashes, a denial of service |

The OWASP Prototype Pollution Prevention Cheat Sheet notes that the real-world severity depends on these gadgets, which are often found in third-party libraries rather than your own code. You do not need to find the gadget to justify fixing the pollution.

## Where AI-Generated Code Creates the Risk

Patterns we see in reviews:

- **Custom `deepMerge` or `setNested` helpers** generated on request, without guards for special keys.
- **Merging request bodies into existing objects** for "partial updates" of settings or JSON columns.
- **Parsing query strings with nested syntax** like `filter[status]=open` using older or misconfigured libraries.
- **Copying form data into objects with bracket notation**, such as `obj[key] = value` inside loops over user-supplied keys.
- **Storing user-defined keys in plain objects**, such as tags, custom fields or translation keys used as property names.
- **Outdated dependencies** with known prototype pollution issues in merge, clone or path utilities.

## Why AI Assistants Write Vulnerable Helpers

Ask an AI assistant for "a function that deep merges two objects" and you will usually get a short, elegant recursive function: loop over the keys of the source, recurse when the value is an object, assign otherwise. It is the textbook implementation, and it is exactly the version that walks into `__proto__`. The assistant is answering the question asked, not the security question you did not ask.

The same happens with "set a value at a nested path", "convert query parameters to an object" or "apply a JSON patch to settings". Each request produces code that works perfectly for every input you will test by hand. None of these tasks mention untrusted input, so the generated code does not consider it.

The lesson is not to avoid AI assistants, but to change the request: "Write a merge function for untrusted JSON that ignores __proto__, constructor and prototype keys at every level, and include tests for those keys." Or, better, ask whether you need a merge at all, or whether validated, explicit assignment would be simpler.

## Fix 1: Validate Input Against a Schema

The most effective defence is to never let unexpected keys through. Validate request bodies with a schema library that defines exactly which keys are allowed and their types, and strips or rejects anything else. A preferences update schema that allows `theme`, `language` and `notifications` cannot pass `__proto__` into your merge.

This also prevents mass assignment problems, where users set fields they should not, such as `role` or `plan`.

## Fix 2: Use Safe Merge and Set Operations

If you need to merge or set nested values from input:

- Use well-maintained libraries that guard against prototype pollution, and keep them updated.
- In your own helpers, skip the keys `__proto__`, `constructor` and `prototype` explicitly at every level.
- Prefer creating new objects from validated values over mutating existing ones.
- Check `Object.prototype.hasOwnProperty.call(obj, key)` when reading properties that control security decisions, so inherited values are ignored.

## Fix 3: Use Data Structures Without a Prototype

For data where keys come from users, such as custom field names or a dictionary of tags, use a `Map`. MDN's documentation explains that a Map stores arbitrary keys without mixing them with object properties or prototype behaviour. Alternatively, create objects with `Object.create(null)`, which, as MDN describes, produces an object with no prototype, so `__proto__` is just an ordinary key.

## Fix 4: Harden the Runtime

Additional layers reduce impact:

- Freezing `Object.prototype` with `Object.freeze` at application start prevents later additions. Test carefully, because some libraries modify prototypes intentionally and may break.
- Node.js offers a command-line option to disable the `__proto__` accessor, which removes one common pollution path. Again, test before enabling in production.
- Explicit defaults: write security checks like `user.isAdmin === true` against values loaded from your database, rather than relying on absent properties defaulting to undefined.

## Fix 5: Keep Dependencies Updated

Many prototype pollution vulnerabilities live in popular utility libraries for merging, cloning, parsing query strings or accessing paths in objects. Dependency scanners and GitHub advisories report them. Update affected packages promptly, especially those that process request data, and remove utility libraries you no longer need.

## JSON Columns and Partial Updates in Supabase Apps

Supabase apps often store flexible data in JSON columns: settings, custom fields, form answers, integration configuration. Updating them invites merging: read the current JSON, merge the changes from the request, write it back. If the merge runs in an Edge Function or Node.js API on untrusted input, it is a pollution risk on the server.

Safer patterns for JSON columns:

- Define the allowed structure of each JSON column with a schema, and validate both the incoming changes and the result before saving.
- For partial updates, accept a list of explicit field changes, such as `{ field: "theme", value: "dark" }`, validated against allowed fields, rather than a free-form nested object.
- Perform simple updates in the database with JSON functions, which operate on data rather than JavaScript objects and are not affected by prototypes.
- When reading JSON back into JavaScript for security decisions, check for own properties explicitly.

## Client-Side Prototype Pollution

Prototype pollution also happens in the browser. Code that parses URL parameters or hash fragments into nested objects, such as `?config[__proto__][html]=...`, can pollute the page's prototype. PortSwigger documents how polluted properties can reach DOM sinks through gadgets in libraries, leading to DOM-based XSS. Validate URL-derived configuration in the browser with the same discipline as on the server, and avoid parsers that build nested objects from URLs unless they guard against special keys.

## Testing for Prototype Pollution

Add tests for endpoints that accept JSON objects or nested parameters:

1. Send bodies with `__proto__`, `constructor` and `prototype` keys at different nesting levels.
2. After each request, check in a test helper whether `({}).polluted` or similar properties exist.
3. Send query strings with bracket notation containing these keys.
4. Verify that schema validation rejects or strips unexpected keys.

Run these tests in CI so a new helper generated by an AI assistant cannot quietly reintroduce the problem.

## Reviewing Your Codebase

Search for:

- Functions named `merge`, `deepMerge`, `extend`, `assignDeep`, `set`, `setPath` or similar.
- Loops assigning `obj[key] = value` where `key` comes from input.
- Places where request bodies are spread or merged into existing objects.
- Libraries for query parsing and their configuration.

For each, check whether keys are validated or guarded. In most AI-built apps, the fix is a schema at the boundary plus a small change to one or two helpers.

## A Worked Example: The Preferences Endpoint

A SaaS dashboard let users save layout preferences through an Edge Function that deep merged the JSON body into the stored preferences object, using a helper an AI assistant had written. Elsewhere, a middleware function checked `if (context.features.betaAccess)` to enable beta features, reading from an object built with defaults.

A request with `{"__proto__": {"betaAccess": true}}` polluted the prototype in that function instance, and for the next minutes every user served by it saw beta features, including some unfinished admin tooling.

The fix: a schema for the preferences body, the custom merge replaced with explicit assignment of validated fields, beta access read from an explicit database column and tests sending pollution payloads.

## Common Mistakes Leading to Prototype Pollution

- Hand-written deep merge helpers without key guards.
- Partial updates implemented by merging the whole request body.
- User-defined keys stored as properties of plain objects.
- Security checks relying on optional properties being absent.
- Outdated merge and query parsing libraries.
- Treating the browser as safe from pollution because "it only affects one user".

## How LaunchStudio Helps

In a Launch Ready project, we identify merge, set and parsing code that handles untrusted input, introduce schema validation at API boundaries, replace risky helpers, move user-keyed data to safe structures, update vulnerable libraries and add pollution tests to your CI. It is often combined with a broader review of mass assignment and input validation.

LaunchStudio is backed by Manifera's 120+ engineers, who perform secure code reviews of JavaScript and TypeScript applications. Meet us at Herengracht 420 in Amsterdam; reviews are carried out at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Read more [about Manifera](https://www.manifera.com/about-us/) or [send us your app link](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: Custom Fields That Became Admin Rights

Carlijn Huisman built a membership management app for sports associations around Ede and Wageningen with Cursor and a Node.js API. Associations define custom fields for members, such as shirt size or diploma level, stored as JSON. An association's volunteer administrator, who worked as a developer, reported that saving a custom field named `__proto__` with a nested value made strange things happen: other associations' members briefly saw the admin menu.

LaunchStudio found that custom field values were merged into member objects with a recursive helper that did not guard special keys. The API's role check read `member.permissions.manageMembers`, falling back to an object built from defaults, so a polluted prototype granted permissions across all associations served by the same process until it restarted. A query string parser for filters also accepted nested bracket notation without protection.

The team introduced schemas for all write endpoints, stored custom fields in a `Map`-based structure and in a dedicated JSON column validated against the association's field definitions, rewrote the role check to read explicit permissions from the database and updated the query parser with protection enabled. Pollution tests now run against every endpoint that accepts objects, and the process restarts automatically after deploys to clear any state.

**Result:** Custom fields work as before, the permission escalation is no longer possible and the associations' board received a clear explanation of the issue and its fix.

> *"A field name that looked like gibberish turned out to be a skeleton key. I am glad a friendly volunteer found it first."*
> - **Carlijn Huisman, Founder, LedenLijn (Ede)**

**Cost & Timeline:** €2,200 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### What is prototype pollution?

It is a JavaScript vulnerability where attackers add properties to Object.prototype, usually through unsafe merging of input containing keys like __proto__, so the properties appear on all ordinary objects.

### How can prototype pollution lead to privilege escalation?

If code checks optional properties like isAdmin on objects that do not define them, a polluted prototype makes those checks return the attacker's value for every object.

### How do I prevent prototype pollution?

Validate input against schemas with allowed keys, guard or avoid deep merges, use Map or Object.create(null) for user-keyed data and keep merge and parsing libraries updated.

### How does Manifera review JavaScript code for these risks?

Manifera's engineers trace how input flows into objects, review merge and parsing helpers, check dependencies and test with pollution payloads. LaunchStudio applies this to AI-built apps.

### Does fixing vulnerabilities like this matter for SEO?

Indirectly. CEO Herre Roelevink notes that exploited vulnerabilities can lead to defacement, spam or data leaks, and those incidents shape what search engines and AI assistants say about your company.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is prototype pollution?",
      "acceptedAnswer": { "@type": "Answer", "text": "Adding properties to Object.prototype through unsafe handling of input keys." }
    },
    {
      "@type": "Question",
      "name": "How can prototype pollution lead to privilege escalation?",
      "acceptedAnswer": { "@type": "Answer", "text": "Polluted prototypes make optional security flags true for every object." }
    },
    {
      "@type": "Question",
      "name": "How do I prevent prototype pollution?",
      "acceptedAnswer": { "@type": "Answer", "text": "Schemas, safe merges, Map or null-prototype objects and updated libraries." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera review JavaScript code for these risks?",
      "acceptedAnswer": { "@type": "Answer", "text": "Input flow tracing, helper review, dependency checks and payload tests." }
    },
    {
      "@type": "Question",
      "name": "Does fixing vulnerabilities like this matter for SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, by preventing incidents that damage reputation." }
    }
  ]
}
</script>