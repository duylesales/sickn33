---
Title: "SQL Injection in AI-Generated Code: Raw Queries, RPC Functions and Safe Fixes"
Keywords: sql injection in ai-generated code, sql injection ai generated code, supabase rpc sql injection, postgres dynamic sql security, parameterized queries, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# SQL Injection in AI-Generated Code: Raw Queries, RPC Functions and Safe Fixes

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SQL Injection in AI-Generated Code: Raw Queries, RPC Functions and Safe Fixes",
  "description": "Where SQL injection still appears in apps built with Lovable, Bolt, Cursor and Claude Code: string-built queries in server code, dynamic SQL inside Postgres functions exposed through Supabase RPC, filter strings built from user input, ORDER BY and column names, AI-generated text-to-SQL features, and the safe patterns, privileges and tests that prevent it.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-08",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/sql-injection-ai-generated-code" },
  "citation": [
    { "@type": "CreativeWork", "name": "OWASP Cheat Sheet Series: SQL Injection Prevention", "url": "https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html" },
    { "@type": "CreativeWork", "name": "OWASP Top 10 2021: A03 Injection", "url": "https://top10.owasp.org/A03_2021-Injection/" },
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: Executing Dynamic Commands in PL/pgSQL", "url": "https://www.postgresql.org/docs/current/plpgsql-statements.html#PLPGSQL-STATEMENTS-EXECUTING-DYN" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Database Functions", "url": "https://supabase.com/docs/guides/database/functions" }
  ]
}
</script>

"Modern tools use query builders, so SQL injection is solved." Founders hear this often, and for the main path of a typical Lovable or Bolt app it is roughly true: the Supabase client builds parameterised requests, and most screens never touch raw SQL. But AI-built apps grow side paths. A report that needed a complex query, a search feature, a Postgres function to make something faster, an admin tool that lets you filter by any column. SQL injection in AI-generated code lives in those side paths, and when it appears, it tends to bypass every other protection you built.

This article shows where it hides, why AI tools produce it and how to fix it properly.

## Why Injection Still Matters

OWASP's Top 10 lists injection as one of the most serious web application risks, and the OWASP SQL Injection Prevention Cheat Sheet explains why: when user input becomes part of a query's structure instead of its data, an attacker can change what the query does. They can read tables they should not see, change or delete data, or in some configurations run commands on the database server.

In a Supabase app, there is an extra twist. Row Level Security protects tables when queries run with the user's permissions. Many injection-prone patterns run inside functions with elevated privileges, where RLS does not apply. An injection there is not limited to the attacker's own rows.

## Where AI Tools Write Injectable SQL

### 1. String-Built Queries in Server Code

When a query gets complicated, AI assistants often drop down to raw SQL in a server function or Edge Function and build it with template strings:

```typescript
const result = await sql.unsafe(`SELECT * FROM orders WHERE customer_email = '${email}'`);
```

Any quote in `email` breaks out of the string. The fix is always parameters: pass values separately so the database treats them as data, using your library's tagged template or placeholder syntax.

### 2. Dynamic SQL Inside Postgres Functions

Supabase lets you call Postgres functions through RPC, and Supabase's documentation on database functions shows how useful they are. AI tools generate them for search, reporting and bulk operations. Inside PL/pgSQL, the dangerous pattern is concatenating input into a string and running it with `EXECUTE`:

```sql
EXECUTE 'SELECT * FROM products WHERE name ILIKE ''%' || search_term || '%''';
```

PostgreSQL's documentation on executing dynamic commands explains the safe alternatives: pass values with `EXECUTE ... USING`, and quote identifiers with `format('%I', ...)` or `quote_ident`. If the function does not need dynamic SQL at all, write a static query with the parameter in place, which is both safer and easier to read.

### 3. Security Definer Functions

Functions marked `SECURITY DEFINER` run with the privileges of their owner, often a role that bypasses RLS. That is sometimes necessary, but it raises the stakes of any injection inside. Such functions also need a fixed `search_path`, so an attacker cannot trick them into calling a function of the same name in another schema. Review every security definer function as if it were an admin endpoint, because it is one.

### 4. Filters Built From User Input

Query builders protect values, but some APIs accept filter expressions as strings. If a screen lets users build filters and the code passes their text straight into such a string, for example to an `or()` filter, users can add conditions you did not intend. Build filters from structured input: a known field name from a fixed list, a known operator from a fixed list and a value passed as data.

### 5. ORDER BY, Column and Table Names

Parameters protect values, not identifiers. Sorting and dynamic column selection are common places where AI-generated code concatenates user input:

```typescript
const query = `SELECT * FROM invoices ORDER BY ${sortColumn} ${sortDirection}`;
```

The safe pattern is an allow-list: map user choices to known column names and directions in code, and reject anything else.

### 6. Search Features

Full-text search and `LIKE` queries are classic injection points, and also prone to a related problem: wildcards. Even with parameters, a user who searches for `%` matches everything. Escape wildcard characters in search input where it matters, limit result counts and avoid search queries that can scan entire large tables on demand.

### 7. Text-to-SQL Features

Some AI products let users ask questions in natural language, and the model writes SQL that the app runs. This is SQL injection as a feature. If you build it, do not run generated SQL with broad privileges. Use a dedicated read-only role that can see only views designed for the feature, apply statement timeouts, restrict the result size and, ideally, validate the generated query against an allow-list of tables and operations. Prompt injection can make the model write whatever an attacker asks for, so the database permissions are the real boundary.

## Why AI Assistants Produce These Patterns

Models learn from enormous amounts of public code, including tutorials and old answers that concatenate strings for brevity. When asked to "write a function that searches products by name and sorts by the selected column", the shortest working solution often uses string building. The model is not careless; it optimises for working code with minimal ceremony.

Two prompting habits help. First, add a project rule: "Never build SQL by concatenating input. Use parameters for values and allow-lists for identifiers. Avoid dynamic SQL in Postgres functions unless necessary, and use EXECUTE ... USING and format('%I') when it is." Second, when reviewing generated code, search specifically for `EXECUTE`, `unsafe`, template strings near SQL keywords and `SECURITY DEFINER`.

## The Safe Patterns, Summarised

| Situation | Unsafe pattern | Safe pattern |
| --- | --- | --- |
| Value in server-side query | Template string with input | Parameterised query or tagged template |
| Value in PL/pgSQL dynamic SQL | Concatenation with `||` | `EXECUTE ... USING` |
| Identifier such as column name | Concatenated input | Allow-list mapping, `format('%I')` |
| Sort direction | Raw input | Map to `ASC` or `DESC` in code |
| User-built filters | Raw filter strings | Structured filters from fixed lists |
| Search input | Unescaped wildcards | Parameters plus wildcard escaping and limits |
| Text-to-SQL | Generated SQL with full privileges | Read-only role, views, timeouts, validation |
| Privileged function | `SECURITY DEFINER` without checks | Caller checks, fixed `search_path`, minimal scope |

## Least Privilege as a Safety Net

Even with careful code, assume a mistake will slip through one day. Limit the damage:

- **Run user actions with the user's own permissions**, so RLS applies.
- **Give functions only the privileges they need.** A reporting function does not need write access.
- **Separate roles** for application access, migrations and analytics.
- **Revoke execute permission on functions** from the public and anonymous roles unless they are meant to be called by them. In Supabase, functions in exposed schemas can be called through the API by default if roles have execute rights.
- **Use statement timeouts** so a malicious or accidental heavy query cannot take the database down.

## Migrations, Seeds and Admin Scripts

Injection is not only a runtime problem. AI tools also generate one-off scripts: data imports from spreadsheets, seed scripts, clean-up jobs and admin utilities that "fix all records where...". These often run with the highest privileges available, and they frequently build SQL from file contents. A spreadsheet cell containing a quote, or a supplier name with an apostrophe, can break such a script halfway and leave data half-updated. A malicious file can do worse.

Treat scripts like application code:

- Use parameters for every value read from a file or command-line argument.
- Run imports inside a transaction so a failure rolls back cleanly.
- Test scripts on a copy of the data first and log what they changed.
- Keep scripts in the repository with a short description, instead of pasting them into the SQL editor and losing them.

## Error Handling That Does Not Leak

When an injectable query fails, the database error often tells an attacker exactly what they need: table names, column names and the structure of the query. AI-generated code commonly passes database errors straight to the browser because it makes debugging easier. In production, return a generic error with a reference ID, and log the full details server-side where only you can see them. This one change makes many injection attempts much harder, and it also prevents embarrassing schema details from appearing in screenshots customers send to support.

## Testing for SQL Injection

You do not need to be a penetration tester to find the obvious cases.

1. **Inventory every raw query and database function.** Search the codebase and the database itself.
2. **For each input, try a few characters** in a test environment: a single quote, a double quote, a semicolon, `%`, and a value such as `1 OR 1=1`. Errors mentioning SQL syntax, or unexpected results, are red flags.
3. **Check sort and filter parameters** by sending a column name that does not exist in the UI.
4. **Review security definer functions** line by line for dynamic SQL and caller checks.
5. **Add automated tests** for these inputs so future changes do not reintroduce problems.
6. **Use a scanner as a supplement**, not a substitute. Automated tools find many cases, but logic flaws in functions often need a human eye.

Never test against production data.

## What to Do If You Find One

Fix the code first, then assess impact. Check database logs for unusual queries in the period the vulnerable code was live, review whether the affected function ran with elevated privileges and decide, with advice if needed, whether personal data may have been accessed. If it may have been, GDPR breach assessment rules apply. Document what you found and changed; you will want that record when a customer or investor asks about your security practices.

## How LaunchStudio Helps

In a Launch Ready security review, we list every raw query, RPC function and dynamic SQL statement in your app and database, rewrite unsafe ones with parameters and allow-lists, tighten function privileges and `search_path`, revoke unnecessary execute rights and add regression tests with injection inputs. For text-to-SQL features, we design a read-only sandbox around them.

Behind LaunchStudio is Manifera's team of 120+ seasoned engineers with deep PostgreSQL experience from more than a decade of [custom software development](https://www.manifera.com/services/custom-software-development/). You meet us in Amsterdam at Herengracht 420; database work is carried out at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. [Send us your prototype link](https://launchstudio.eu/#contact) for a free first assessment.

## Real example

### An AI-Native Founder in Action: The Vendor Search That Searched Everything

Yara Pinas built a marketplace connecting couples with wedding vendors in Utrecht and the surrounding region, using Lovable and Supabase. Couples search for photographers, florists and venues; vendors manage profiles, availability and quote requests. To make search faster and support sorting by price or rating, a Lovable prompt had created a Postgres function called through RPC. It took a search term and a sort column, built a query string with concatenation and ran it with `EXECUTE`. Because it needed to read vendor availability across tables, it had been marked `SECURITY DEFINER`.

A vendor who was also a developer noticed that adding a quote to the search term produced a database error message in the browser. With a little experimentation, the sort parameter could be used to read from other tables, including the table of quote requests with couples' names, wedding dates and budgets.

LaunchStudio rewrote the search function as a static query with the search term as a parameter, wildcards escaped, results limited and sort options mapped from an allow-list of four fields and two directions. The function no longer needed security definer rights; it now runs with the caller's permissions, so RLS applies, and has a fixed `search_path`. The team revoked execute rights for anonymous users on all functions that did not need them, removed raw database errors from API responses and added tests with injection inputs for every RPC function. Database logs showed no signs of earlier misuse, which Yara documented.

**Result:** Search became both safe and slightly faster, because the static query could use indexes properly. Yara published a short security note for vendors, and the developer-vendor who reported the issue now helps test new features.

> *"I asked for faster search and got a function that could read every quote request on the platform. The fix made search faster too, which still surprises me."*
> - **Yara Pinas, Founder, Trouwvinder (Utrecht)**

**Cost & Timeline:** €2,300 Launch Ready project, completed in 6 working days.

## Frequently Asked Questions

### Does the Supabase client protect me from SQL injection?

For normal queries built with the client, values are sent safely. The risk appears in raw SQL in server code, dynamic SQL inside database functions, filter strings built from user input and identifiers such as column names. Those need explicit protection.

### Are Postgres functions called through RPC dangerous?

Not inherently. They become dangerous when they build SQL from input, run with elevated privileges without checking the caller, or can be executed by roles that should not call them. Static SQL, minimal privileges and restricted execute rights make them safe.

### Can a vulnerability scanner find SQL injection in my app?

Scanners find many common cases, especially in visible endpoints. They often miss logic inside database functions and injection through sort or filter parameters. Combine scanning with a review of every raw query and function.

### How does Manifera's database experience help with AI-generated SQL?

Manifera's engineers have designed and reviewed PostgreSQL schemas, functions and permission models for enterprise systems for over a decade. LaunchStudio uses that experience to spot patterns that look harmless in a prompt-generated function but behave dangerously under attack.

### Should error messages from the database be shown to users?

No. Detailed database errors help attackers understand your schema and test injections. Show users a generic message and log the details server-side. CEO Herre Roelevink calls verbose errors "free reconnaissance", and they can also end up indexed by search engines if they appear on public pages.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does the Supabase client protect me from SQL injection?",
      "acceptedAnswer": { "@type": "Answer", "text": "For normal client queries yes; raw SQL, dynamic SQL in functions, filter strings and identifiers need explicit protection." }
    },
    {
      "@type": "Question",
      "name": "Are Postgres functions called through RPC dangerous?",
      "acceptedAnswer": { "@type": "Answer", "text": "Only if they build SQL from input, run with elevated privileges unchecked or are callable by the wrong roles." }
    },
    {
      "@type": "Question",
      "name": "Can a vulnerability scanner find SQL injection in my app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Many cases, but function logic and sort or filter injection often need manual review." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera's database experience help with AI-generated SQL?",
      "acceptedAnswer": { "@type": "Answer", "text": "Years of PostgreSQL design and review help spot dangerous patterns in generated functions." }
    },
    {
      "@type": "Question",
      "name": "Should error messages from the database be shown to users?",
      "acceptedAnswer": { "@type": "Answer", "text": "No; show a generic message and log details server-side." }
    }
  ]
}
</script>
