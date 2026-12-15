---
Title: "SSRF in AI-Generated Code: When Your Server Fetches a URL It Should Never Touch"
Keywords: ssrf in ai-generated code, server-side request forgery, url preview security, webhook url validation, cloud metadata ssrf, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: AI-Native Founder (Non-Technical)
---

# SSRF in AI-Generated Code: When Your Server Fetches a URL It Should Never Touch

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SSRF in AI-Generated Code: When Your Server Fetches a URL It Should Never Touch",
  "description": "An explanation of server-side request forgery (SSRF) in apps built with Lovable, Bolt, v0 and Cursor: which features create the risk, how attackers reach internal services and cloud metadata, why simple blocklists fail and how to validate URLs, restrict network access and handle redirects safely.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-07",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/ssrf-ai-generated-code" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Top 10 2021: A10 Server-Side Request Forgery", "url": "https://top10.owasp.org/A10_2021-Server-Side_Request_Forgery_(SSRF)/" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet: Server-Side Request Forgery Prevention", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "MITRE CWE-918: Server-Side Request Forgery", "url": "https://cwe.mitre.org/data/definitions/918.html" },
    { "@type": "CreativeWork", "name": "AWS: Configure the Instance Metadata Service", "url": "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html" },
    { "@type": "CreativeWork", "name": "PortSwigger Web Security Academy: SSRF", "url": "https://portswigger.net/web-security/ssrf" }
  ]
}
</script>

SSRF in AI-generated code appears whenever a feature lets users give your server a URL and your server goes and fetches it. That sounds harmless. Link previews, "import from URL" buttons, avatar uploads from a web address, PDF generators that load a page, webhook settings where customers enter their own endpoint, AI agents that browse the web: all of them are useful, and AI builders generate them happily with a single `fetch(url)` call.

Server-side request forgery, SSRF for short, is what happens when an attacker supplies a URL that points somewhere your server can reach but the attacker cannot: an internal admin panel, a database port, or the cloud provider's metadata service that hands out credentials. OWASP added SSRF to its Top 10 list in 2021 as a category of its own, citing the growing use of cloud services and the severity of the outcomes. This guide explains how SSRF works in founder-built apps and how to close it.

## Key Takeaways

- **Any feature where the server fetches a user-supplied URL is an SSRF risk**, including previews, imports, webhooks, PDF rendering and AI browsing tools.
- **The prize is often internal:** cloud metadata endpoints, private network services and admin APIs that trust requests from inside.
- **Blocklists of "bad" hostnames are not enough.** Attackers use alternative IP notations, DNS tricks and redirects.
- **Validate after DNS resolution**, block private and link-local ranges, and re-check on every redirect, or disable redirects.
- **Restrict network egress** where your platform allows it, and use protections such as IMDSv2 on AWS.
- **Return only what the feature needs**, never raw responses from arbitrary URLs.

## How SSRF Works

PortSwigger's Web Security Academy describes SSRF as a vulnerability that allows an attacker to cause the server-side application to make requests to an unintended location. MITRE classifies it as CWE-918: the server retrieves the contents of a URL supplied by an upstream component without sufficiently ensuring that the request goes to the expected destination.

The key point is that your server has a different view of the network than an attacker on the internet. It may reach:

- **Services on localhost**, such as a database admin interface, a metrics endpoint or a debugging port that was never meant to be public.
- **Private network addresses** in ranges like 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16, where other services in your infrastructure live.
- **Cloud metadata services** at link-local addresses, most famously 169.254.169.254, which on many platforms return instance information and, on misconfigured setups, temporary credentials.

If your code fetches `http://169.254.169.254/...` because a user typed it into a "link preview" field and then shows the response, the attacker can read what only your server should see.

## Where AI-Generated Features Create SSRF

AI tools optimise for the feature working, so they produce the shortest path: take the URL, fetch it, process the result. Common examples in apps built with Lovable, Bolt, v0 or Cursor:

| Feature | How SSRF sneaks in |
| --- | --- |
| Link previews in chat or posts | Server fetches the URL to read the title and image |
| "Import from URL" for images, CSV or documents | Server downloads whatever the URL returns |
| Customer-configured webhooks | Your server sends events to any URL a customer enters |
| PDF or screenshot generation | A headless browser loads a page that can include further requests |
| AI agents with a "fetch web page" tool | The model decides which URLs to visit based on user input |
| OAuth or OpenID discovery with user-supplied issuers | Server fetches configuration from arbitrary hosts |

The AI agent case deserves attention. A tool that lets a language model fetch pages can be steered through prompt injection: a document or web page instructs the model to fetch an internal URL and summarise the result.

## Why Simple Blocklists Fail

The first fix many developers try is rejecting URLs that contain "localhost" or "169.254". The OWASP SSRF prevention cheat sheet explains why this approach is fragile. Attackers can:

- Write IP addresses in alternative formats, such as decimal, octal or hexadecimal notation, or IPv6 forms that map to IPv4 addresses.
- Use a domain name they control that resolves to an internal address.
- Use DNS rebinding, where a domain resolves to a harmless address when you check it and to an internal address when you fetch it.
- Point to a harmless URL that redirects to an internal one.

A string check on the URL cannot handle these cases. Validation has to look at where the request actually goes.

## Step 1: Decide Whether You Need Arbitrary URLs

The safest SSRF fix is not fetching arbitrary URLs at all. Ask for each feature:

- Could users upload the file directly instead of giving a URL?
- Could you limit imports to a known list of providers, such as specific cloud storage services?
- Could link previews be generated by a dedicated third-party service rather than your own server?

If an allowlist of domains works for your use case, use it. The OWASP cheat sheet recommends allowlisting where the set of destinations is known, because it is much stronger than any blocklist.

## Step 2: Validate the Destination Properly

When you must fetch user-supplied URLs, validate them in layers:

1. **Parse the URL with a proper parser**, not regular expressions. Allow only `https` and perhaps `http`. Reject other schemes such as `file`, `gopher` or `ftp`.
2. **Resolve the hostname to IP addresses** yourself.
3. **Reject private, loopback, link-local and reserved ranges**, for both IPv4 and IPv6. That includes 127.0.0.0/8, 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16 and their IPv6 equivalents.
4. **Connect to the validated IP address**, not the hostname again, to prevent DNS rebinding between check and use.
5. **Restrict ports** to 80 and 443 unless there is a clear reason otherwise.

Many languages have maintained libraries that implement these checks for outbound requests. Use one rather than writing your own IP parsing.

## Step 3: Handle Redirects Carefully

Redirects are a classic bypass. A URL on a harmless domain responds with a redirect to an internal address, and the HTTP client follows it automatically. Either disable automatic redirects or follow them manually, running the full validation again for each hop, with a small maximum number of hops.

## Step 4: Limit What You Return and How Long You Wait

Even a validated fetch should be constrained:

- **Timeouts:** a short connect and read timeout prevents attackers from tying up your server with slow responses.
- **Size limits:** stop reading after a reasonable number of bytes. A link preview does not need a 2 GB file.
- **Content type checks:** if you expect an image, verify that the response is an image before processing it.
- **Minimal output:** for a link preview, return the title, description and image URL you extracted, never the raw response body. If an internal service is reached by mistake, nothing useful leaks back.
- **No error detail:** do not return connection errors that reveal whether a host or port exists internally.

## Step 5: Protect the Network Around the Code

Defence in depth matters because validation code can have bugs. Depending on where your app runs:

- **Use metadata service protections.** AWS documentation describes Instance Metadata Service Version 2 (IMDSv2), which requires a session token obtained through a PUT request. That makes simple SSRF attacks against the metadata endpoint much harder. Require IMDSv2 on any EC2 instances you run.
- **Restrict outbound traffic** from servers that fetch URLs, for example by running the fetching code in an isolated function or container that cannot reach your internal network.
- **Do not expose internal services without authentication.** Admin panels and metrics endpoints that trust any request from inside the network turn a small SSRF into a big incident.

Serverless platforms such as Supabase Edge Functions or Vercel Functions reduce some internal network risk, but they do not remove it. Platform-internal addresses and your own other services can still be reachable, and the same validation rules apply.

## Special Case: Customer Webhooks

If your product lets customers configure webhook URLs, your server will send requests to addresses they choose, indefinitely. Treat this as a permanent SSRF surface:

- Validate URLs when saved and again when each delivery is sent, because DNS can change.
- Send deliveries from an isolated worker that has no access to internal services.
- Do not include responses from webhook endpoints in your user interface beyond the status code.
- Sign your outgoing webhooks so customers can verify them, and limit retries.

## Special Case: AI Agents That Browse

When a language model can call a "fetch URL" tool, combine all the measures above with extra restrictions: allowlists of domains where possible, no access to internal networks from the tool's runtime and logging of every URL the agent fetches. Assume that untrusted content the model reads may try to instruct it to fetch something else.

## Special Case: PDF and Screenshot Rendering

Headless browsers are a less obvious SSRF path. Many apps generate invoices, reports or social images by rendering HTML in a headless browser on the server. If any part of that HTML comes from users, such as a company logo URL, a custom footer or a rich text field, the browser will happily load images, stylesheets, fonts and iframes from wherever that content points, including internal addresses. Some renderers also allow `file://` URLs, which can expose files on the server.

Protect rendering by sanitising user content before it reaches the template, blocking all network requests from the renderer except to an allowlist of your own asset domains, disabling local file access and JavaScript where the template does not need them, and running the renderer in an isolated container or function with no access to internal services. Download user images yourself through your validated fetch path, then embed them as data rather than letting the renderer fetch them.

## Logging and Monitoring Outbound Requests

You cannot defend what you cannot see. Log every outbound request made on behalf of users: the user, the feature, the requested URL, the resolved IP and the result. Alert on attempts to reach blocked ranges, because repeated attempts usually mean someone is probing. These logs also help when a customer reports that an import "did not work": you can see whether their URL was blocked, timed out or returned an unexpected content type.

## Testing for SSRF

Include SSRF in your pre-launch security checks:

- Submit `http://127.0.0.1`, `http://localhost`, `http://169.254.169.254` and private addresses to every URL-accepting feature and confirm they are rejected.
- Try alternative notations, such as decimal IP forms.
- Use a domain that redirects to an internal address and confirm the redirect is blocked.
- Check that responses and errors do not reveal internal details.
- Run an automated scanner against staging, but do not rely on it alone; review the code paths too.

## Common Mistakes in AI-Built URL Features

- `fetch(userUrl)` with no validation at all.
- Blocklists based on string matching.
- Following redirects automatically.
- Returning raw responses or detailed errors to the user.
- No timeouts or size limits.
- Internal admin endpoints without authentication.
- AI tools with unrestricted web access.

## How LaunchStudio Helps

In a Launch Ready project, we find every feature where your server fetches user-supplied URLs, add allowlists or proper destination validation, handle redirects safely, isolate fetching code and test with the bypass techniques attackers use. Your Lovable, Bolt or v0 features keep working for legitimate users.

Our engineers have shipped 160+ projects for clients through Manifera, and now they help founders launch theirs. LaunchStudio is managed from Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: A Link Preview That Showed Too Much

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Maastricht runs a team knowledge base built with Bolt and a small Node.js backend on a cloud virtual machine. Pasting a link into a page shows a preview with title, description and image. During a pre-sales security test for a larger customer, a tester pastes the cloud metadata address and receives instance information in the preview card.

The review finds that the preview function fetches any URL, follows redirects, returns the first 500 characters of the response body when no title is found and runs on the same machine as an internal admin dashboard without authentication.

The fix moves preview fetching to an isolated function, validates resolved IP addresses and ports, disables automatic redirects, returns only extracted metadata, adds timeouts and size limits, enables IMDSv2 on the virtual machine and puts the admin dashboard behind authentication.

**Result:** internal addresses and redirects to them are rejected, and even a successful bypass would no longer return useful content.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically about one week.

## Frequently Asked Questions

### (Scenario: a link preview feature) What is SSRF in simple terms?

Server-side request forgery is when an attacker tricks your server into requesting a URL of their choice, often an internal address the attacker cannot reach directly, such as a cloud metadata service or an admin panel.

### (Scenario: a URL blocklist) Is blocking localhost and 169.254.169.254 enough?

No. Attackers use alternative IP formats, domains that resolve to internal addresses, DNS rebinding and redirects. Validate resolved IP addresses, block private ranges, handle redirects and prefer allowlists.

### (Scenario: customers configure webhook URLs) Are customer webhooks an SSRF risk?

Yes. Validate URLs when saved and before each delivery, send from an isolated worker without internal network access and never show webhook response bodies in your interface.

### (Scenario: an enterprise security review) How does Manifera protect applications against SSRF?

Manifera's engineers combine allowlists, destination validation, isolated fetching services, egress restrictions and cloud metadata protections. LaunchStudio applies the same approach to AI-built apps.

### (Scenario: an AI assistant that reads web pages) Can AI agents cause SSRF?

Yes. A model with a fetch tool can be steered to internal URLs through prompt injection. Restrict its network access, use allowlists where possible and log every fetched URL.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is SSRF in simple terms?",
      "acceptedAnswer": { "@type": "Answer", "text": "Tricking your server into requesting attacker-chosen URLs, often internal addresses." }
    },
    {
      "@type": "Question",
      "name": "Is blocking localhost and 169.254.169.254 enough?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, validate resolved IPs, handle redirects and prefer allowlists." }
    },
    {
      "@type": "Question",
      "name": "Are customer webhooks an SSRF risk?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, validate on save and send, isolate the sender and hide response bodies." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera protect applications against SSRF?",
      "acceptedAnswer": { "@type": "Answer", "text": "Allowlists, destination validation, isolation, egress limits and metadata protections." }
    },
    {
      "@type": "Question",
      "name": "Can AI agents cause SSRF?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, restrict their network access, use allowlists and log fetched URLs." }
    }
  ]
}
</script>
