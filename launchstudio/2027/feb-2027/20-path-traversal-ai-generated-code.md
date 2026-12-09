---
Title: "Path Traversal in AI-Generated Code: When File Names Become Attack Paths"
Keywords: path traversal in ai-generated code, directory traversal vulnerability, path traversal node.js, zip slip vulnerability, cwe-22 path traversal, LaunchStudio, Manifera
Buyer Stage: Awareness
Target Persona: Technical Solo Founder / Indie Hacker
---

# Path Traversal in AI-Generated Code: When File Names Become Attack Paths

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Path Traversal in AI-Generated Code: When File Names Become Attack Paths",
  "description": "How path traversal vulnerabilities appear in apps built with Cursor, Bolt, Lovable or v0: what directory traversal is, where AI-generated code builds file paths from user input, how storage keys, templates, exports and ZIP extraction become attack paths, and how to fix them with identifiers, allow lists, path resolution checks and tests.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-09",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/path-traversal-ai-generated-code" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Community: Path Traversal", "url": "https://community.owasp.org/attacks/Path_Traversal" },
    { "@type": "CreativeWork", "name": "MITRE CWE-22: Improper Limitation of a Pathname to a Restricted Directory", "url": "https://cwe.mitre.org/data/definitions/22.html" },
    { "@type": "CreativeWork", "name": "PortSwigger Web Security Academy: Path Traversal", "url": "https://portswigger.net/web-security/file-path-traversal" },
    { "@type": "CreativeWork", "name": "Node.js Documentation: Path", "url": "https://nodejs.org/api/path.html" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: File Upload", "url": "https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html" }
  ]
}
</script>

Path traversal in AI-generated code is less famous than SQL injection or XSS, but it shows up whenever an app reads or writes files based on something the user controls. A download endpoint that takes `?file=invoice-123.pdf`, an export that saves to a folder named after the customer, a template loader that picks `templates/${type}.html`, a ZIP import that extracts files where the archive says. AI tools generate these patterns readily, because they work perfectly with normal input. With input like `../../.env`, they hand out secrets, overwrite files or read other customers' data.

This guide explains what path traversal is, where it appears in modern AI-built apps, including serverless functions and object storage, and the patterns that prevent it.

## Key Takeaways

- **Path traversal happens when user input becomes part of a file path** without restriction, letting attackers escape the intended folder.
- **It appears in downloads, uploads, templates, exports, logs and archive extraction.**
- **The best fix is not to use user input in paths at all.** Use IDs that map to paths stored on the server.
- **When input must be used, allow-list it**, resolve the full path and verify it stays inside the base directory.
- **Object storage keys can be abused too**, when keys are built from user input and policies are loose.
- **Test with traversal payloads** as part of your security checks.

## What Path Traversal Is

The OWASP description of path traversal explains the attack: an application uses input to build a path to a file, and an attacker supplies sequences like `../` to move up the directory tree and access files outside the intended directory. MITRE classifies this as CWE-22, improper limitation of a pathname to a restricted directory.

The impact depends on what the process can access:

| Target | Possible impact |
| --- | --- |
| Environment and config files | Leaked API keys, database credentials, service role keys |
| Source code | Exposed business logic and further vulnerabilities |
| Other users' files | Data breach across customers |
| System files | Information for further attacks |
| Writable locations | Overwritten code or configuration, sometimes leading to code execution |

PortSwigger's Web Security Academy shows common variations: encoded slashes, double encoding, absolute paths, null bytes in older environments and nested sequences that survive naive filtering like removing `../` once.

## Where It Appears in AI-Built Apps

You might think serverless apps have no file system to attack. In practice, path traversal appears in several places:

**Download endpoints in Node.js or Next.js API routes.** Code like `fs.readFile(path.join(UPLOAD_DIR, req.query.name))` serves any file the process can read when `name` contains `../`.

**Template and content loaders.** Email or PDF templates loaded by a `type` parameter, or Markdown content loaded by slug, such as `content/${slug}.md`.

**Export and report generation.** Files written to folders named after customer input, such as a company name, during report generation on a server or container.

**Archive extraction.** Importing a ZIP of documents or images and extracting entries using the names inside the archive. An entry named `../../app/config.js` can write outside the target folder. This variant is often called "Zip Slip".

**Object storage keys.** In Supabase Storage or S3, keys look like paths. If the key is built from user input, such as `${orgId}/${userSuppliedPath}`, and policies only check the first segment loosely, crafted keys may let users read or overwrite objects they should not.

**Self-hosted and containerised deployments.** Apps moved from Lovable or Bolt to a VPS or Docker container often gain file system access that the original platform did not expose, along with environment files in predictable locations.

## Fix 1: Do Not Use User Input in Paths

The most robust approach avoids the problem. Instead of accepting file names from the client:

- Store files with generated identifiers, such as UUIDs, and keep the original name only as metadata in the database.
- Accept a record ID from the client, look up the stored path in the database after checking the user's permission and use that path.
- Map choices like template types to fixed paths in code with an allow list: `{ invoice: 'templates/invoice.html', quote: 'templates/quote.html' }`. Unknown values are rejected.

With this design, there is no user-controlled string in the path to manipulate.

## Fix 2: Resolve and Verify When Input Is Unavoidable

Sometimes user input must influence a path, for example when serving files from a known directory by name. Then apply several checks together:

1. **Validate the input format** with an allow list, such as letters, digits, hyphens and a single extension from a known set. Reject anything else, including slashes and dots beyond the extension.
2. **Resolve the full path** with the platform's path functions. Node's `path.resolve` turns a base directory and input into an absolute, normalised path, as described in the Node.js path documentation.
3. **Verify the resolved path starts with the resolved base directory plus a path separator.** If it does not, reject the request.
4. **Check permissions** for the specific file in your database, not just that it exists.

Avoid filtering approaches like removing `../` from the string. Encodings and nested sequences defeat them.

## Fix 3: Extract Archives Safely

When processing ZIP or other archives:

- Resolve each entry's destination path and verify it stays inside the extraction directory, rejecting entries that do not.
- Ignore absolute paths and symbolic links in archives.
- Limit the number of entries, total uncompressed size and nesting depth to prevent archive bombs.
- Generate new names for extracted files rather than trusting names from the archive, where possible.
- Extract into a temporary, isolated directory and move validated files to storage.

The OWASP File Upload Cheat Sheet's general guidance on renaming files, limiting sizes and validating content applies here too.

## Fix 4: Tighten Object Storage Keys and Policies

For Supabase Storage and similar services:

- Build keys on the server from trusted values: organisation ID from the session, record ID from the database and a random file ID.
- Reject client-supplied keys containing `..`, leading slashes or unexpected characters.
- Write storage policies that check the full expected structure, not just a prefix match that can be satisfied with crafted strings.
- Use signed upload URLs for specific keys chosen by the server.

## Fix 5: Limit What the Process Can Reach

Defence in depth reduces the impact when something slips through:

- Do not keep `.env` files or credentials in the application directory of production containers; inject secrets as environment variables or use a secrets manager.
- Run the app as a non-root user with read access only to what it needs.
- Keep uploads and generated files in object storage rather than on the application server's file system.
- Separate writable directories from code directories.

## Testing for Path Traversal

Add negative tests for every endpoint that touches files or storage keys:

1. Inputs with `../`, `..\`, URL-encoded and double-encoded variants.
2. Absolute paths such as `/etc/passwd` or `C:\` paths.
3. Names with null bytes or unusual Unicode characters.
4. Archive uploads containing entries with traversal names.
5. Storage keys pointing at another organisation's prefix.

Each should be rejected with a generic error. Automated security scanners can also probe for traversal, but targeted tests for your own endpoints are more reliable.

## Logging and Monitoring Traversal Attempts

Attackers rarely succeed on the first try. They probe with variations, and those probes leave traces if you look for them. Log rejected file and storage requests with the user or IP, the endpoint and a sanitised version of the input, without echoing it back to the client. A sudden series of requests containing `..`, `%2e%2e` or absolute paths from one source is a strong signal that someone is testing your app.

Set an alert for repeated rejections in a short window, and consider temporarily blocking the source. Review these logs after releases that touch file handling. If you use a web application firewall or a CDN with security rules, enable protections for traversal patterns as an additional layer, while keeping the fixes in your own code as the primary defence. A firewall rule can be bypassed by an encoding it does not recognise; a design that never builds paths from user input cannot.

## Prompting AI Tools Safely

When asking an AI assistant to build file features, be explicit: "Store files with generated IDs. Never build file paths or storage keys from user input. Validate template types against an allow list. When extracting archives, verify each entry stays inside the target directory." Then review the generated code for any string concatenation or template literal that combines user input with a path.

## A Worked Example: The Template Parameter

A document generator in a Next.js app rendered PDFs by reading a file from the `templates` folder, building the file name directly from the `template` query parameter plus `.html`. A tester requested `template=../../.env%00` and, after a few variations, `template=../../next.config`. The responses revealed configuration details and, in one deployment, environment variables including a Supabase service role key.

The fix replaced the parameter with an allow-listed map of template names to fixed paths, moved secrets out of files in the deployment, rotated the exposed key and added tests with traversal payloads for every file-related route.

## Reviewing an Existing Codebase

To find path traversal risks in a project you inherited or generated, search the code for file system calls such as `readFile`, `writeFile`, `createReadStream`, `unlink` and `path.join`, and for storage calls such as `upload`, `download`, `remove` and `createSignedUrl`. For each call, trace where the path or key comes from. If any part originates from a request parameter, body, header, file name or archive entry, check whether it passes through one of the fixes above. This review takes an hour or two for a typical AI-built app and finds most issues.

## Common Mistakes Leading to Path Traversal

- Using uploaded file names as storage paths.
- Template or content loaders that accept arbitrary names.
- Filtering `../` with string replacement instead of resolving and verifying.
- Extracting archives with entry names as given.
- Storage policies checking only a loose prefix.
- `.env` files in the application directory of production servers.
- Error messages that reveal full server paths, helping attackers refine their attempts.

## How LaunchStudio Helps

In a Launch Ready project, we search your codebase for file and storage operations built from user input, replace them with ID-based lookups and allow lists, add path resolution checks and safe archive extraction, tighten storage policies, move secrets out of reachable files and add traversal tests to your suite.

LaunchStudio is backed by Manifera's 120+ engineers, who perform secure code reviews for business applications. Meet us at Herengracht 420 in Amsterdam; reviews and fixes are carried out at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development services](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Photo Import That Could Rewrite the App

Sanne Beltman built a portfolio and quoting tool for wedding photographers around Hilversum and Amersfoort with Cursor, Next.js and a small Node server on a VPS. Photographers import galleries as ZIP files, and the server extracts them, creates thumbnails and uploads them to storage. A photographer's tech-savvy partner reported that a ZIP with oddly named files had created folders outside the expected location on the server.

LaunchStudio's review confirmed a Zip Slip vulnerability: entry names were used directly as destination paths, so an archive could write files anywhere the Node process could, including the application directory. The same server had a download route that served originals by file name from a query parameter, and a crafted request could read the `.env` file next to the app, which contained storage keys.

The team rewrote extraction to resolve and verify every entry path, ignore symbolic links, limit entry count and size and rename files to generated IDs. The download route now accepts a photo ID, checks ownership in the database and returns a short-lived signed URL from storage. Secrets moved from the `.env` file to environment variables injected by the process manager, and all exposed keys were rotated. The Node process now runs as a dedicated user without write access to the code directory.

**Result:** Traversal attempts are rejected and logged, imports are faster because files stream straight to storage and photographers' galleries are protected by ownership checks instead of obscure file names.

> *"I never imagined a ZIP file could be dangerous. Now the import is safer and actually quicker than before."*
> - **Sanne Beltman, Founder, TrouwfotoStudio (Hilversum)**

**Cost & Timeline:** €2,500 Launch Ready project, completed in 7 working days, with key rotation on the first day.

## Frequently Asked Questions

### What is a path traversal vulnerability?

It occurs when user input becomes part of a file path without proper restriction, letting attackers use sequences like ../ to read or write files outside the intended directory.

### How do I prevent path traversal in Node.js?

Avoid user input in paths by using IDs mapped to stored paths. If input is unavoidable, allow-list its format, resolve the full path and verify it stays inside the base directory.

### What is Zip Slip?

Zip Slip is path traversal during archive extraction, where entry names like ../../file write outside the target folder. Verify each entry's resolved path before writing.

### How does Manifera review code for file handling risks?

Manifera's engineers trace every file and storage operation back to its inputs, apply allow lists and path verification and test with traversal payloads. LaunchStudio offers this review for AI-built apps.

### Can path traversal affect my search visibility?

Yes, indirectly. CEO Herre Roelevink notes that leaked keys often lead to defaced pages, spam injections or breaches, all of which can harm rankings and how AI assistants describe your brand.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is a path traversal vulnerability?",
      "acceptedAnswer": { "@type": "Answer", "text": "User input in file paths lets attackers escape the intended directory." }
    },
    {
      "@type": "Question",
      "name": "How do I prevent path traversal in Node.js?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use IDs instead of names, or allow-list, resolve and verify the path." }
    },
    {
      "@type": "Question",
      "name": "What is Zip Slip?",
      "acceptedAnswer": { "@type": "Answer", "text": "Traversal through archive entry names during extraction." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera review code for file handling risks?",
      "acceptedAnswer": { "@type": "Answer", "text": "Tracing file operations to inputs, allow lists, verification and payload tests." }
    },
    {
      "@type": "Question",
      "name": "Can path traversal affect my search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through breaches, spam injection and reputational damage." }
    }
  ]
}
</script>