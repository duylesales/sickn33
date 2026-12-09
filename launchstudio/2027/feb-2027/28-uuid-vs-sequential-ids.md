---
Title: "UUIDs vs Sequential IDs: Stopping Enumerable URLs in AI-Built Apps"
Keywords: uuids vs sequential ids, enumerable ids security, uuid v4 vs uuid v7, idor sequential id, postgres uuid primary key, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# UUIDs vs Sequential IDs: Stopping Enumerable URLs in AI-Built Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "UUIDs vs Sequential IDs: Stopping Enumerable URLs in AI-Built Apps",
  "description": "A guide to choosing between UUIDs and sequential IDs in apps built with Lovable, Bolt, v0 or Cursor: why sequential IDs in URLs leak business information and invite enumeration, why UUIDs are not access control, the differences between UUID v4 and v7, performance considerations in PostgreSQL and how to migrate existing tables and URLs safely.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-13",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/uuid-vs-sequential-ids" },
  "citation": [
    { "@type": "CreativeWork", "name": "RFC 9562: Universally Unique IDentifiers (UUIDs)", "url": "https://www.rfc-editor.org/rfc/rfc9562" },
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: UUID Type", "url": "https://www.postgresql.org/docs/current/datatype-uuid.html" },
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: Insecure Direct Object Reference Prevention", "url": "https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "MITRE CWE-639: Authorization Bypass Through User-Controlled Key", "url": "https://cwe.mitre.org/data/definitions/639.html" },
    { "@type": "CreativeWork", "name": "OWASP API Security Top 10 2023", "url": "https://api-security.owasp.org/editions/2023/en/0x11-t10/" }
  ]
}
</script>

UUIDs vs sequential IDs is a decision AI tools make for you, usually without explaining it. Some generated schemas use auto-incrementing integers: invoice 1, invoice 2, invoice 3. Others use UUIDs like `3f2b8c1e-...`. Both work. But when sequential IDs appear in URLs and API responses, they tell outsiders how many customers, orders or invoices you have, and they invite a simple experiment: change `/invoices/1042` to `/invoices/1041` and see what happens. If access control has a gap anywhere, enumeration finds it within minutes.

This guide explains what sequential IDs reveal, why UUIDs reduce risk but do not replace authorisation, how UUID versions differ and how to move an existing app to safer identifiers without breaking links.

## Key Takeaways

- **Sequential IDs in URLs are guessable and leak business information**, such as order volumes and customer counts.
- **UUIDs make enumeration impractical**, but they are not access control. Every request must still be authorised.
- **UUID v4 is random; v7 starts with a timestamp** and adds randomness, which is friendlier for database indexes but reveals creation time.
- **You can keep integer primary keys internally** and expose a separate random public identifier.
- **Human-facing numbers**, like invoice numbers, are a separate concern from database IDs.
- **Migrate carefully**: add new identifiers, support both during transition and redirect old URLs.

## What Sequential IDs Reveal

An order confirmation at `/orders/5821` tells a competitor roughly how many orders you have processed. Two orders a week apart tell them your weekly volume. Customer IDs, invoice IDs and ticket IDs leak similar information. For a startup raising money or competing with incumbents, that is information you may prefer to keep private.

The bigger risk is enumeration. MITRE's CWE-639 describes authorisation bypass through a user-controlled key: the application uses an identifier from the request to fetch a record without verifying that the user may access it. The OWASP IDOR Prevention Cheat Sheet explains that such insecure direct object references are easy to find when identifiers are predictable. With sequential IDs, an attacker or curious user can loop through numbers and collect every record that is not properly protected. OWASP's API Security Top 10 lists broken object level authorisation as its first risk for good reason.

## UUIDs Are Not Access Control

Switching to UUIDs does not fix broken authorisation. If an endpoint returns any invoice by UUID without checking ownership, anyone who obtains a UUID, from a shared link, a forwarded email, a log file or a browser history, can still access it. UUIDs make guessing impractical, which reduces the chance that a hidden access control bug is discovered and exploited at scale. They are a second layer, not the first.

The first layer remains: Row Level Security policies in Supabase, ownership checks in Edge Functions and API routes and tests that try to access other organisations' records.

| Measure | Stops guessing | Stops access with a leaked ID |
| --- | --- | --- |
| Sequential IDs, no checks | No | No |
| Sequential IDs, proper authorisation | No, but guessing finds nothing | Yes |
| UUIDs, no checks | Mostly | No |
| UUIDs, proper authorisation | Yes | Yes |

## UUID Versions: v4 Versus v7

RFC 9562 defines the current UUID versions. The two relevant for most apps:

- **Version 4** is generated from random numbers, with 122 random bits. It reveals nothing about when or where it was created. PostgreSQL provides a function to generate random UUIDs, and the PostgreSQL documentation describes the `uuid` data type used to store them efficiently.
- **Version 7** begins with a Unix timestamp in milliseconds, followed by random bits. UUIDs created close in time sort together, which keeps database index inserts more localised and can improve write performance on large tables. The trade-off is that anyone who sees a v7 UUID can read when the record was created.

For public identifiers where creation time is sensitive, prefer v4. For internal primary keys in very large, write-heavy tables, v7 can be attractive. Many small SaaS apps never reach the scale where the index difference matters, and v4 is a simple, safe default.

Supabase projects often use UUIDs for user IDs from Supabase Auth already. Consistency across your tables makes joins and policies easier to reason about.

## Option: Internal Integers, Public Random IDs

You do not have to replace every primary key. A common pattern keeps integer or UUID primary keys internally and adds a separate public identifier column with a random value, unique and indexed. URLs and API responses use the public identifier; joins and foreign keys use the internal key.

This approach is useful when:

- Existing integer keys are referenced in many tables and migrations would be risky.
- You want short public IDs, such as random base62 strings, for nicer URLs.
- External systems already depend on internal IDs.

Make sure the public ID is generated with a secure random source and has enough length to avoid collisions and guessing. A database default that generates the value on insert keeps every code path consistent, including imports and admin tools that bypass your application code.

## Human-Facing Numbers Are Different

Invoice numbers often must be sequential by law or accounting practice, and customers like readable order numbers. These numbers are display values, not database keys for URLs. Keep them as a separate column, generated per organisation, and use random identifiers in URLs. A customer can see "Invoice 2027-0143" on the page while the URL contains a UUID.

## Performance Considerations in PostgreSQL

UUIDs take 16 bytes, compared with 4 or 8 bytes for integers, so indexes are larger. Random v4 UUIDs insert into random positions in B-tree indexes, which on very large tables can increase index maintenance and reduce cache efficiency. For most AI-built SaaS apps with thousands to a few million rows per table, this difference is small compared with missing indexes or inefficient queries. If you expect very high insert volumes, consider v7 for internal keys or the internal integer plus public random ID pattern.

Store UUIDs in the native `uuid` type, not as text, which would double the size and slow comparisons.

## Testing for Enumeration

You can check your own app for enumeration risk in under an hour. Log in as a test user in organisation A and note the identifiers that appear in URLs, API responses and network requests: projects, invoices, users, files, comments. For each type, try three things. First, change the identifier to one belonging to organisation B, which you created as a second test account. Second, if identifiers are sequential, try neighbouring values. Third, call the API endpoint directly with the other organisation's identifier, bypassing the interface.

Every attempt should return "not found" or "no access", with the same response whether the record exists or not. If the response differs, for example "forbidden" for existing records and "not found" for missing ones, an attacker can still learn which identifiers exist. Turn each check into an automated test so a future change cannot reopen the gap without anyone noticing.

## Migrating an Existing App

If your AI-built app already uses sequential IDs in URLs, migrate in steps:

1. **Fix authorisation first.** Run access tests with two organisations and fix every gap. This is urgent regardless of IDs.
2. **Add a public ID column** with random values to the affected tables, backfill existing rows and add a unique index.
3. **Update the app** to generate URLs and API responses with public IDs, and to look up records by public ID.
4. **Support old URLs temporarily** by redirecting integer-based URLs to the new ones after an authorisation check, so bookmarks and email links keep working.
5. **Remove integer lookups from public endpoints** after a transition period.
6. **Update integrations and webhooks** that send IDs to external systems, coordinating with partners.

Run the migration in staging first with a copy of production data, and test every page that links to affected records.

## Identifiers Outside the App

Identifiers travel further than URLs. They appear in email notifications, PDF exports, webhook payloads to integrations, analytics events and support tickets. Each of these is a place where a sequential ID reveals volumes and where a guessable identifier can be combined with any weakness in your API.

Use the same public identifiers everywhere you expose records externally, and keep internal keys internal. In analytics, avoid sending record identifiers unless you need them; aggregate counts usually answer the business question. In emails, link to the record page in your app rather than embedding details, so access control applies when the link is opened. And when you share data with partners through webhooks, document which identifiers you send so changes can be coordinated during a migration.

## What to Tell Your AI Tools

Add rules to your project instructions: "Use UUIDs for primary keys of new tables. Never expose sequential IDs in URLs or API responses. Always check ownership or organisation membership when fetching a record by ID. Keep human-readable numbers in separate columns." Review generated schema migrations for `serial` or identity columns used in public routes.

## A Worked Example: Counting a Competitor's Customers

A B2B ordering platform used integer IDs for organisations and orders. A competitor's sales lead signed up for a trial, created an order and noticed `/orders/31877`. A week later, another test order showed `/orders/33102`. They now knew the platform's weekly order volume. Worse, the organisation settings endpoint accepted `/api/organisations/412` and returned the organisation name and plan for any ID, because its RLS policy allowed reading organisation names for "display purposes".

The fix: the policy was restricted to members, public UUID columns were added for organisations and orders, URLs moved to UUIDs, old URLs redirected after authorisation and readable order numbers per organisation replaced the global sequence on screen.

## Common Mistakes With Identifiers

- Treating UUIDs as a replacement for authorisation checks.
- Global sequential numbers shown to customers, revealing volumes.
- UUIDs stored as text instead of the native type.
- Public IDs generated with weak randomness.
- Migrating IDs without redirecting old links.
- Using v7 UUIDs publicly when creation times are sensitive.
- Different error responses for existing and missing records, which still allow enumeration.
- Public verification or share pages that show far more personal data than their purpose requires.
- Changing identifiers without informing integration partners who store them.

## How LaunchStudio Helps

In a Launch Ready project, we test object-level authorisation across your app, fix gaps in RLS and functions, introduce random public identifiers where sequential IDs are exposed, separate display numbers from keys and migrate URLs with redirects so nothing breaks for your customers.

LaunchStudio is backed by Manifera's 120+ engineers, who design data models for multi-tenant platforms. Meet us at Herengracht 420 in Amsterdam; development is done at Manifera's centre on Pho Quang Street in Ho Chi Minh City. Learn more [about Manifera](https://www.manifera.com/about-us/) or [send us your app link](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: Certificates Anyone Could Download

Pepijn Zandbergen built a training platform for safety courses in the construction sector around Zaandam and Purmerend in Bolt.new with Supabase. Workers complete courses and download certificates, and employers verify certificates through a public link. The certificate URL was `/certificates/` followed by a sequential number. A course participant noticed that changing the number showed other workers' certificates, with names, dates of birth and employer names.

LaunchStudio found that the public verification endpoint fetched certificates by integer ID with no restriction, intentionally public for verification but exposing far more data than needed. The authenticated course pages also used sequential IDs, and two of them had RLS policies that allowed any logged-in user to read enrolment records.

The team fixed the RLS policies first and tested them with workers from different employers. Certificates received random public verification codes of 128 bits, and the public verification page now shows only the course name, completion date, validity and the worker's initials, enough for employers to verify. URLs for courses and enrolments moved to UUIDs, and old certificate links redirect to a page asking the holder to log in and share the new verification link. Affected employers were informed.

**Result:** Certificates can no longer be enumerated, verification still works in one click and the platform's largest employer customer approved continued use after reviewing the changes.

> *"I wanted verification to be easy. I did not realise I had made it easy to read everyone's certificates."*
> - **Pepijn Zandbergen, Founder, VeiligCertificaat (Zaandam)**

**Cost & Timeline:** €2,000 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### Are UUIDs more secure than sequential IDs?

They make guessing impractical and hide business volumes, but they do not replace authorisation. Every request must still verify that the user may access the record.

### Should I use UUID v4 or v7?

Use v4 for public identifiers where creation time should stay private. v7 includes a timestamp and can improve index performance for internal keys on very large tables.

### Can I keep integer primary keys?

Yes. Keep them internally and add a separate random public identifier for URLs and API responses, with a unique index.

### How does Manifera design identifiers in client systems?

Manifera's engineers separate internal keys, public identifiers and human-readable numbers, and pair them with strict authorisation checks. LaunchStudio applies this to AI-built apps.

### Do ID formats affect SEO?

For public pages, readable slugs usually work better than IDs in URLs. CEO Herre Roelevink recommends descriptive slugs for public content and random IDs only for private records, which should not be indexed at all.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Are UUIDs more secure than sequential IDs?",
      "acceptedAnswer": { "@type": "Answer", "text": "They prevent guessing but are not a substitute for authorisation checks." }
    },
    {
      "@type": "Question",
      "name": "Should I use UUID v4 or v7?",
      "acceptedAnswer": { "@type": "Answer", "text": "v4 for public IDs, v7 for internal keys on large write-heavy tables." }
    },
    {
      "@type": "Question",
      "name": "Can I keep integer primary keys?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, with a separate random public ID for URLs and APIs." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera design identifiers in client systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Separate internal keys, public IDs and display numbers, with strict authorisation." }
    },
    {
      "@type": "Question",
      "name": "Do ID formats affect SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use descriptive slugs for public pages and random IDs for private records." }
    }
  ]
}
</script>