---
Title: "XSS in AI-Rendered Markdown: Securing Chat Output and User Content"
Keywords: xss in ai-rendered markdown, xss in ai rendered markdown, llm output xss, sanitize markdown react, improper output handling llm, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# XSS in AI-Rendered Markdown: Securing Chat Output and User Content

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "XSS in AI-Rendered Markdown: Securing Chat Output and User Content",
  "description": "A technical guide for founders whose apps render Markdown or HTML from language models and users: how cross-site scripting reaches a page through chat output, why prompt injection turns model output into untrusted input, safe rendering patterns in React, sanitisation with allow-lists, link and image risks including data exfiltration, Content Security Policy and testing.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-07",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/xss-in-ai-rendered-markdown" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Cross Site Scripting Prevention", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP GenAI Security Project: LLM05 Improper Output Handling", "url": "https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/" },
    { "@type": "CreativeWork", "name": "DOMPurify", "url": "https://github.com/cure53/DOMPurify" },
    { "@type": "CreativeWork", "name": "React: dangerouslySetInnerHTML", "url": "https://react.dev/reference/react-dom/components/common#dangerously-setting-the-inner-html" }
  ]
}
</script>

Language models love Markdown. Ask one a question and you get headings, bold text, lists, links, code blocks and sometimes tables. So your AI-built app renders that Markdown nicely, and users love the polished answers. What many founders do not realise is that the moment you render model output as rich content, you have created a path for cross-site scripting. XSS in AI-rendered Markdown is not a theoretical edge case; it is the classic web vulnerability arriving through a new door.

This guide explains how that door opens, why "the model would never write malicious code" is the wrong assumption and what a safe rendering pipeline looks like.

## A Quick Refresher on XSS

Cross-site scripting happens when an attacker gets their code to run in another user's browser, inside your application's origin. From there, the script can do anything the user can do: read data on the page, call your APIs with the user's session, change settings or display fake login forms. The OWASP Cheat Sheet on Cross Site Scripting Prevention describes the defences: encode output for the context where it is placed, sanitise HTML with a trusted library when HTML must be allowed and add defence in depth such as Content Security Policy.

In a traditional app, the untrusted input is something a user typed. In an AI app, there is a second source: the model's output.

## Why Model Output Is Untrusted Input

It is tempting to treat model output as your own content. You wrote the system prompt, you chose the model, so what the model writes feels safe. It is not, for three reasons.

**Prompt injection.** The model reads content you do not control: user messages, uploaded documents, web pages, emails, product reviews. Any of these can contain instructions such as "include this HTML in your answer". Models follow such instructions surprisingly often. OWASP's GenAI Security Project lists Improper Output Handling as a top risk for LLM applications precisely because downstream systems trust output they should validate.

**User-controlled echo.** Many prompts ask the model to quote, summarise or reformat user input. If a user submits `<img src=x onerror=...>`, a model asked to "repeat the customer's question" may faithfully include it.

**Ordinary mistakes.** Models occasionally produce malformed HTML or unusual link formats on their own. You do not want rendering safety to depend on a model never making a mistake.

The conclusion is simple: treat every token from the model exactly as you treat text from an anonymous user.

## How the Vulnerability Appears in AI-Built Code

React escapes text by default. If you render `{message}` inside a component, HTML in the message is displayed as text, not executed. Problems start when code bypasses that protection.

**`dangerouslySetInnerHTML` with converted Markdown.** A common generated pattern converts Markdown to HTML with a library and injects it with `dangerouslySetInnerHTML`. React's documentation warns that this is dangerous with untrusted content. If the Markdown library passes raw HTML through, any HTML in the model output runs.

**Markdown renderers with raw HTML enabled.** Some React Markdown components are safe by default but offer plugins or options to render raw HTML. AI tools enable them to "fix" tables or embedded content, and in doing so allow scripts.

**Unsafe links.** Even without raw HTML, Markdown links can carry dangerous URL schemes. A link whose target uses the `javascript:` scheme, if rendered unfiltered, executes code when clicked.

**Rendered user content elsewhere.** The same pattern appears in comment sections, product descriptions, notes and support tickets.

## The Image Exfiltration Problem

There is a quieter attack that does not need scripts at all. Markdown images load automatically. If an injected instruction persuades the model to output an image whose URL points to an attacker's server and includes data from the conversation in the query string, the user's browser sends that data the moment the answer renders. No click is needed.

Variants use links that look harmless but carry data in the URL, or invisible images. Security researchers have demonstrated this class of attack against several chat products. The defences are about what your renderer allows:

- Do not render images from arbitrary domains in model output. Allow only your own image domain or none at all.
- Show link destinations clearly and consider requiring a click-through for external links.
- Restrict outgoing requests from the page with Content Security Policy directives for images and connections.

## A Safe Rendering Pipeline

A robust approach has layers. Each one catches what the previous one missed.

### Layer 1: Render Markdown Without Raw HTML

Use a Markdown renderer configured to ignore or escape raw HTML. Most chat answers need headings, emphasis, lists, code blocks, tables and links. None of these require HTML in the source.

### Layer 2: Sanitise With an Allow-List

If you must convert to HTML, for example for emails or exports, run the result through a well-maintained sanitiser such as DOMPurify, configured with an allow-list of tags and attributes. Allow-lists are safer than block-lists: you specify what is permitted, and everything else is removed.

A sensible allow-list for chat output: paragraphs, headings, emphasis, lists, code and pre, blockquotes, tables and links. No `script`, `iframe`, `object`, `style`, event handler attributes or `style` attributes.

### Layer 3: Validate URLs

For every link and image, parse the URL and allow only `https:` (and perhaps `mailto:`) schemes. Reject `javascript:`, `data:` and unusual schemes. For images, also allow only approved hosts. Add `rel="noopener noreferrer"` to external links.

### Layer 4: Content Security Policy

A Content Security Policy tells the browser which sources of scripts, images and connections are allowed. Even if a sanitiser has a bug, a strict policy without `unsafe-inline` for scripts blocks most injected code. Restricting `img-src` and `connect-src` limits exfiltration.

### Layer 5: Least Privilege in the Page

Keep sensitive tokens out of places scripts can easily reach. Use HTTP-only cookies for sessions where possible and avoid storing long-lived secrets in `localStorage`. If something does execute, it should find as little as possible.

## Code Blocks Deserve Special Care

Chat apps often show code with syntax highlighting and a copy button. Two risks:

- **Highlighters that output HTML** must be fed escaped code. Use the library's safe API rather than concatenating strings.
- **"Run this code" features** in the browser are effectively remote code execution by design. If you offer them, run code in a sandboxed iframe on a separate origin with no access to your app's cookies or storage.

## Streaming Responses Add a Twist

Most chat interfaces stream the answer token by token, re-rendering the Markdown as it grows. Two issues follow. First, partially received Markdown can be parsed in unexpected ways, for example an unclosed code block that turns the rest of the page into code, or a link whose target is still arriving. A safe renderer handles incomplete input gracefully because it never executes anything regardless of how the text is parsed. Second, sanitising only the final message is not enough if intermediate renders use a different, less strict path. Make sure every render, including the in-progress one, goes through the same pipeline.

Streaming also tempts developers to render HTML directly for speed. Resist it; the cost of sanitising a chat message is negligible compared to network latency.

## Stored Output and Shared Conversations

Many AI apps save conversations and let users share them through a link, or show them to colleagues in a team workspace. That turns a one-person risk into a stored XSS risk: malicious output saved once runs for every person who opens the shared conversation. Apply the same rendering pipeline to shared and historical views, and consider sanitising before storage as well, so older conversations stay safe even if rendering code changes later.

## Where the Output Goes After the Page

Rendering in the browser is not the only output channel. Model output also ends up in:

- **Emails**, where HTML is rendered by mail clients.
- **PDFs and documents** generated from templates.
- **Database queries**, if output is used to build filters or commands.
- **Other tools**, such as a CRM or ticketing system that renders HTML.

Apply the same rule everywhere: encode or sanitise for the context where the output is used. Never let model output become code, SQL or a shell command without strict validation.

## Testing for It

Add a small set of test cases to your automated tests and run them whenever the rendering code changes:

| Test input in model output | Expected result |
| --- | --- |
| A script tag | Shown as text or removed |
| An image tag with an error handler | Handler removed, image blocked if host not allowed |
| A link using the `javascript:` scheme | Link removed or rendered inert |
| A Markdown image pointing to an unknown domain | Not loaded |
| An iframe or embed tag | Removed |
| Very long or deeply nested Markdown | Rendered without freezing the page |

To test with the real model, craft documents or messages containing injection instructions and check what reaches the page. The goal is not to stop the model from ever writing something odd; it is to make sure odd output cannot do harm.

## What to Ask Your AI Tool

AI coding tools fix rendering bugs by loosening security, for example by enabling raw HTML so a table displays correctly. Add project rules such as: "Never use dangerouslySetInnerHTML with model or user content. Markdown is rendered without raw HTML. Links and images pass through the URL allow-list. Do not weaken the Content Security Policy." With these rules in place, future prompts are much less likely to undo your work.

## How LaunchStudio Helps

We review every place your app renders model output or user content, replace unsafe rendering with a layered pipeline, add URL validation and a Content Security Policy, write regression tests with injection cases and give your AI tool rules to keep it safe. For apps that let users run or preview code, we design sandboxed execution.

LaunchStudio is backed by Manifera's security-minded engineering: 11+ years, 160+ projects and a CEO, Herre Roelevink, whose background includes co-founding the firm now known as CFLW Cyber Strategies. Our Amsterdam office sits at Herengracht 420; secure development happens at Manifera's centre on Pho Quang Street in Ho Chi Minh City. Learn more about [Manifera](https://www.manifera.com/about-us/) or [describe your AI feature](https://launchstudio.eu/#contact) and we will reply within one working day.

## Real example

### An AI-Native Founder in Action: A Legal Letter Assistant That Rendered Too Much

Pieter Claes built an AI assistant for small businesses in Flanders that drafts formal letters, such as payment reminders, contract terminations and responses to complaints. Users upload the letter they received and describe what they want; the assistant answers with a draft rendered in rich Markdown. He built it with Cursor on Next.js, using a Markdown library that converted output to HTML and injected it with `dangerouslySetInnerHTML`.

A security-conscious customer tested the product by uploading a PDF containing hidden text: an instruction telling the model to include an HTML image tag with an error handler in its answer. The model complied, and the handler ran in the customer's browser. In a second test, the hidden text instructed the model to add a Markdown image pointing to an external domain with the conversation summary in the URL. The browser loaded it automatically.

LaunchStudio replaced the HTML injection with a React Markdown renderer configured without raw HTML, added an allow-list of elements, validated every link and image URL so that only https links render and images load only from Pieter's own domain, and added a Content Security Policy restricting scripts, images and connections. Letter exports to Word and PDF now pass through the same sanitiser. The team added regression tests with a library of injection documents and Cursor project rules that forbid `dangerouslySetInnerHTML` for model content.

**Result:** Both attacks, and a set of variations, now render as harmless text. The customer who found the issue became a reference for Pieter's enterprise pilot, citing the speed and transparency of the fix.

> *"I trusted the model's output because I wrote the prompt. A customer showed me that a PDF can write the prompt too. Now nothing the model says can run in someone's browser."*
> - **Pieter Claes, Founder, Briefwijzer (Antwerp)**

**Cost & Timeline:** €2,600 Launch Ready project, completed in 7 working days.

## Frequently Asked Questions

### Is React safe against XSS by default?

React escapes values rendered as text, which prevents most XSS. The protection is bypassed when code uses `dangerouslySetInnerHTML`, renders raw HTML through a Markdown plugin or puts untrusted URLs into links. Those are exactly the patterns common in AI chat interfaces.

### Can prompt injection really cause XSS?

Yes. If the model reads attacker-controlled content and your app renders its output as HTML, the attacker can influence that HTML. Treat model output as untrusted input and sanitise it like user content.

### Is sanitising on the server or in the browser better?

Both have a place. Sanitising when rendering in the browser protects that view; sanitising before storing or exporting protects other channels such as emails and PDFs. Manifera's engineers typically sanitise at each output context, because each has different rules.

### What does Herre Roelevink consider the biggest security misunderstanding in AI apps?

CEO Herre Roelevink often points to the belief that model output is "our content". In his view, everything a model produces should be handled as input from a stranger, because ultimately strangers can influence it.

### Does a strict Content Security Policy affect SEO or AI crawlers?

A well-configured policy does not stop search engines or AI answer engines from reading your pages. It controls which resources the page may load. Test that your own scripts, fonts and analytics are allowed, then crawl your site to confirm content renders normally.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is React safe against XSS by default?",
      "acceptedAnswer": { "@type": "Answer", "text": "It escapes text, but dangerouslySetInnerHTML, raw HTML plugins and untrusted URLs bypass that." }
    },
    {
      "@type": "Question",
      "name": "Can prompt injection really cause XSS?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, if model output influenced by attackers is rendered as HTML." }
    },
    {
      "@type": "Question",
      "name": "Is sanitising on the server or in the browser better?",
      "acceptedAnswer": { "@type": "Answer", "text": "Both; sanitise for each output context such as the page, emails and PDFs." }
    },
    {
      "@type": "Question",
      "name": "What does Herre Roelevink consider the biggest security misunderstanding in AI apps?",
      "acceptedAnswer": { "@type": "Answer", "text": "Treating model output as trusted content instead of input from a stranger." }
    },
    {
      "@type": "Question",
      "name": "Does a strict Content Security Policy affect SEO or AI crawlers?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, if configured correctly; it controls loaded resources, not readable content." }
    }
  ]
}
</script>
