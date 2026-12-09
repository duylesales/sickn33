---
Title: "ReDoS in AI-Generated Code: How One Regular Expression Can Freeze Your API"
Keywords: redos in ai-generated code, regular expression denial of service, catastrophic backtracking regex, node.js event loop blocking, cwe-1333 inefficient regex, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# ReDoS in AI-Generated Code: How One Regular Expression Can Freeze Your API

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "ReDoS in AI-Generated Code: How One Regular Expression Can Freeze Your API",
  "description": "How regular expression denial of service (ReDoS) affects apps built with Cursor, Bolt, Lovable or v0: why AI-generated validation regexes can backtrack catastrophically, why one slow match blocks a whole Node.js server or Edge Function, how to recognise dangerous patterns, and fixes such as input length limits, simpler patterns, linear-time engines and tests.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-10",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/redos-regular-expressions" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Community: Regular Expression Denial of Service (ReDoS)", "url": "https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS" },
    { "@type": "CreativeWork", "name": "MITRE CWE-1333: Inefficient Regular Expression Complexity", "url": "https://cwe.mitre.org/data/definitions/1333.html" },
    { "@type": "CreativeWork", "name": "Node.js Learn: Don't Block the Event Loop", "url": "https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop" },
    { "@type": "CreativeWork", "name": "MDN Web Docs: RegExp", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp" },
    { "@type": "CreativeWork", "name": "Google RE2", "url": "https://github.com/google/re2" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Denial of Service", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html" }
  ]
}
</script>

ReDoS in AI-generated code is a vulnerability most founders have never heard of, and it can take an entire API offline with a single request. ReDoS stands for regular expression denial of service. Some regular expressions, given a carefully crafted input, take exponentially longer to evaluate the longer the input gets. A validation pattern that checks an email address in microseconds can spend seconds or minutes on a 50-character string designed to trigger worst-case behaviour. In Node.js, that time blocks every other request handled by the same process.

AI tools generate regular expressions constantly: for email validation, phone numbers, URLs, postcodes, passwords and parsing text. They are usually correct for normal input. Some are dangerous for adversarial input. This guide explains how ReDoS works, how to spot risky patterns and how to protect your app.

## Key Takeaways

- **Backtracking regex engines can take exponential time** on certain patterns and inputs.
- **In Node.js and Edge Functions, a slow regex blocks the event loop**, stalling all requests on that instance.
- **Nested quantifiers and overlapping alternatives** are the classic danger signs.
- **Limit input length before matching**. It is the simplest and most effective protection.
- **Prefer simple patterns, parsers or validation libraries**, and consider linear-time engines for untrusted patterns.
- **Test regexes against long, crafted inputs** as part of your security checks.

## How ReDoS Works

JavaScript's regular expression engine, documented on MDN, uses backtracking. When a pattern can match the same text in several ways, the engine tries one way, and if the overall match fails later, it backtracks and tries another. For most patterns, this is fast. For patterns with nested or overlapping repetition, the number of ways to split the input grows exponentially with its length.

The OWASP page on ReDoS gives the classic example: a pattern like `^(a+)+$` against a string of many `a` characters followed by a single `!`. The engine tries every way of grouping the `a`s before concluding there is no match. Each extra character roughly doubles the work. MITRE classifies the weakness as CWE-1333, inefficient regular expression complexity.

Real-world patterns are rarely that obvious, but similar structures appear in validation regexes for emails, URLs and names that try to be thorough.

## Why It Hurts Node.js Apps So Much

Node.js runs JavaScript on a single main thread per process. The Node.js guide "Don't Block the Event Loop" explains that long-running synchronous work, including expensive regular expressions, prevents the process from handling any other request until it finishes. It explicitly mentions ReDoS as a way attackers can block the event loop.

In practice:

| Environment | Effect of one catastrophic regex match |
| --- | --- |
| Single Node.js server | All users experience timeouts until the match finishes |
| Several Node.js instances | Attackers send a request per instance and stall all of them |
| Serverless and Edge Functions | Invocations hit timeouts, costs rise and concurrency limits may be reached |
| Browser code | Only the attacker's own tab freezes, unless the input comes from other users' content |

That last row matters: a regex run in every visitor's browser on content another user submitted, such as a comment or profile bio, can freeze other users' pages.

## Patterns to Watch For

You do not need to be a regex expert to spot common risks:

- **Nested quantifiers**: a repeated group containing a repeated element, such as `(\w+)+`, `(a*)*` or `([a-z]+\s?)*`.
- **Overlapping alternatives inside repetition**: `(a|a)*` or `(\w|\d)+`, where several alternatives can match the same character.
- **Repeated groups followed by something that may not match**: patterns that try to validate an entire string with complex repetition and an anchor at the end.
- **Greedy wildcards combined with repetition**: `(.*,)*` or `(.+)+` style constructions.
- **Huge or unanchored validation patterns** copied from the internet that try to cover every edge case of an email or URL specification.

AI-generated email and URL regexes are frequent offenders, because they attempt completeness with many nested optional parts.

## Fix 1: Limit Input Length First

The simplest protection is to reject overly long input before any regex runs. An email address rarely needs more than a couple of hundred characters, a postcode fewer than ten, a phone number fewer than twenty, a name perhaps a hundred. Exponential time is only a problem when the input can grow; capping length keeps even risky patterns from reaching harmful durations.

Apply limits at every boundary: form validation in the browser for user experience, and again on the server for security, since browser checks can be bypassed. Also set limits on request body size in your server or function configuration.

## Fix 2: Simplify Patterns

Most validation does not need a perfect regex. For emails, a simple pattern that checks for one `@`, a dot in the domain part and no spaces, combined with sending a confirmation email, is safer and more useful than a 400-character pattern. For URLs, use the built-in `URL` constructor to parse and then check the protocol and host. For dates, numbers and postcodes, use parsing functions or explicit, simple patterns.

When you need repetition, rewrite patterns so each character can be matched in only one way. Make alternatives mutually exclusive and avoid wrapping quantified elements in another quantifier.

## Fix 3: Use Well-Maintained Validation Libraries

Schema validation libraries and specialised validators for emails, URLs and phone numbers are maintained by people who think about edge cases and performance. Using them for common formats reduces the number of handwritten regexes in your codebase. Keep them updated, since ReDoS fixes do appear in library release notes.

## Fix 4: Consider Linear-Time Engines for Untrusted Patterns

Google's RE2, described in its repository, is a regular expression engine designed to run in time linear in the input size, by not supporting features that require backtracking, such as backreferences. Bindings exist for several languages. If your product lets users supply their own regular expressions, for example in filters, automation rules or search, running them with a linear-time engine, a strict timeout in a worker or a sandbox is essential. Never run user-supplied patterns with the default backtracking engine on your main thread.

## Fix 5: Move Heavy Text Processing Off the Request Path

For legitimate heavy parsing, such as processing large imported files or documents, use background jobs or worker threads with timeouts. The OWASP Denial of Service Cheat Sheet recommends limiting resource consumption per request and isolating expensive operations, so one request cannot degrade service for everyone.

## ReDoS in Dependencies, Not Just Your Code

Your own regular expressions are only part of the picture. Libraries that parse user agents, dates, Markdown, URLs, cookies and headers use regexes internally, and ReDoS vulnerabilities in popular packages are reported regularly. A vulnerable package in your dependency tree can be triggered through a header or request field you never think about, such as a long `User-Agent` string processed by an analytics middleware.

This is one more reason to keep dependencies updated and to read security advisories for packages that process request data. When an advisory mentions "inefficient regular expression" or "ReDoS", check whether the affected code runs on untrusted input in your app. If it does, update promptly; if no fix exists yet, limit the length of the relevant input before it reaches the library.

Request size limits at the edge, such as maximum header and body sizes in your CDN or server configuration, provide a broad safety net for all of these cases at once. They do not fix the underlying problem, but they cap how much damage a single crafted request can do while you update.

## Testing for ReDoS

Add tests for every regex applied to untrusted input:

1. Normal inputs, to confirm correctness.
2. Maximum-length inputs, to measure time at your limit.
3. Crafted inputs: long repetitions of the characters the pattern repeats, followed by a character that makes the match fail.
4. A timing assertion, for example that validation completes within a few milliseconds.

Static analysis tools and linters with ReDoS detection rules can flag suspicious patterns automatically, and some online regex testers show how many steps a match takes, which makes catastrophic growth easy to see. Running them in CI catches new risky patterns when AI tools add them.

## Where to Look in Your Codebase

Search for regular expression literals and `new RegExp(` calls, then focus on those applied to:

- Request bodies, query strings and headers in API routes and Edge Functions.
- Imported files such as CSV and text uploads.
- Webhook payloads from third parties.
- User-generated content rendered in other users' browsers.
- Anything where users can supply the pattern itself.

For each, check input length limits and the pattern's structure. In a typical AI-built app, this review finds a handful of patterns worth fixing.

## A Worked Example: The Signup Email Validator

A SaaS sign-up Edge Function validated email addresses with a long pattern generated by an AI assistant, containing nested optional groups for subdomains. A security researcher showed that a 40-character input made validation take over ten seconds, and a few parallel requests caused the function to time out for everyone trying to sign up.

The fix: a maximum length of 254 characters checked first, the complex regex replaced by a simple structural check plus the schema library's email validator and confirmation emails as the real verification. A test now sends crafted inputs and asserts validation completes within 5 milliseconds.

## Prompting AI Tools to Avoid ReDoS

Add guidance to your project rules: "Do not write complex regular expressions for validation. Use schema validators, URL parsing and simple patterns. Always enforce maximum input lengths before matching. Never run user-supplied regular expressions on the main thread." Ask the assistant to explain the worst-case behaviour of any regex it writes for untrusted input; if the explanation is vague, simplify.

## Common Mistakes Leading to ReDoS

- Copying long "RFC-compliant" email regexes from the internet.
- Validating only in the browser and trusting the server to cope.
- No maximum length on text fields and request bodies.
- Letting users define regex filters evaluated with the default engine.
- Parsing large uploads with regexes in the request handler.
- Ignoring library updates that fix ReDoS issues.
- Running the same expensive regex on every keystroke in the browser for content other users wrote.
- Measuring regex performance only with short, friendly test strings.

## How LaunchStudio Helps

In a Launch Ready project, we inventory regular expressions applied to untrusted input, add input length limits, replace risky patterns with validators and parsers, isolate heavy processing, add tests with crafted inputs and configure linting to catch new risky patterns in AI-generated code.

LaunchStudio is backed by Manifera's 120+ engineers, who design and review APIs for performance and resilience in production systems. Meet us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Explore [Manifera's technology stack](https://www.manifera.com/about-us/manifera-technologies/) or [book a free 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Search Filter That Stopped Everything

Koen Westerveld built a logistics dashboard for transport companies around Venlo and Nijmegen with Cursor and a Node.js API. Planners can create saved filters for shipments, including a "pattern" filter on reference numbers, which Koen implemented by letting users type a regular expression. One Monday morning, the whole API became unresponsive for twenty minutes. The cause was not an attack: a planner had typed a pattern with nested repetition and applied it to 80,000 shipment references.

LaunchStudio's review found that user-supplied patterns ran with the default engine inside the request handler, blocking the event loop for every customer. The review also found three AI-generated validation regexes in the import endpoint with nested quantifiers and no length limits, which could be triggered deliberately with a crafted CSV.

The team replaced free regex filters with a simpler wildcard syntax translated to database queries, kept an advanced regex option running in a worker with RE2 and a strict timeout, added length limits to all text fields and request bodies and rewrote the three validation patterns. Lint rules for unsafe regex patterns now run in CI, and tests cover crafted inputs.

**Result:** Saved filters run in the database in milliseconds, the API has not stalled since and Koen could explain the incident and the fix clearly to his transport customers.

> *"One clever filter from one user froze the dashboard for everyone. Now even a strange pattern only affects the person who wrote it."*
> - **Koen Westerveld, Founder, VrachtOverzicht (Venlo)**

**Cost & Timeline:** €1,900 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### What is ReDoS?

Regular expression denial of service happens when a regex with backtracking takes extremely long on crafted input, consuming CPU and blocking other work, especially in single-threaded environments like Node.js.

### Why is ReDoS especially dangerous in Node.js?

Node.js handles requests on a single main thread per process. A slow regex match blocks that thread, so every other request waits until it finishes.

### How do I protect my app from ReDoS?

Limit input length before matching, simplify patterns, use validation libraries and parsers, run untrusted patterns with linear-time engines or timeouts in workers and test with crafted inputs.

### How does Manifera approach performance-related security risks?

Manifera's engineers review input handling, enforce resource limits, isolate expensive work and test with adversarial inputs. LaunchStudio applies this to AI-built APIs and functions.

### Can ReDoS affect my website's search visibility?

Yes, if it causes outages. CEO Herre Roelevink notes that repeated downtime or slow responses can reduce crawling and hurt user trust, which affects both search rankings and AI recommendations.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is ReDoS?",
      "acceptedAnswer": { "@type": "Answer", "text": "A crafted input makes a regex run extremely long and block the server." }
    },
    {
      "@type": "Question",
      "name": "Why is ReDoS especially dangerous in Node.js?",
      "acceptedAnswer": { "@type": "Answer", "text": "A slow match blocks the single event loop for all requests." }
    },
    {
      "@type": "Question",
      "name": "How do I protect my app from ReDoS?",
      "acceptedAnswer": { "@type": "Answer", "text": "Length limits, simpler patterns, validators, linear-time engines and tests." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera approach performance-related security risks?",
      "acceptedAnswer": { "@type": "Answer", "text": "Input review, resource limits, isolation and adversarial testing." }
    },
    {
      "@type": "Question",
      "name": "Can ReDoS affect my website's search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, outages and slowness reduce crawling and trust." }
    }
  ]
}
</script>