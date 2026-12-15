---
Title: "Supabase Security Definer Functions: Safe Patterns for AI-Built Apps"
Keywords: supabase security definer, postgres security definer function, supabase rpc security, search_path security definer, supabase function privileges, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Supabase Security Definer Functions: Safe Patterns for AI-Built Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Supabase Security Definer Functions: Safe Patterns for AI-Built Apps",
  "description": "What Supabase security definer functions are, why they bypass row level security, how a function created by an AI tool can expose every user's data through RPC, and the safe patterns: empty search_path, ownership checks, revoking execute from anon and public, private schemas and security advisor lints.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-14",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/supabase-security-definer-functions" },
  "citation": [
    { "@type": "CreativeWork", "name": "Supabase Docs: Database Functions", "url": "https://supabase.com/docs/guides/database/functions" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Row Level Security", "url": "https://supabase.com/docs/guides/database/postgres/row-level-security" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Performance and Security Advisors", "url": "https://supabase.com/docs/guides/observability/advisors" },
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: CREATE FUNCTION", "url": "https://www.postgresql.org/docs/current/sql-createfunction.html" },
    { "@type": "CreativeWork", "name": "PostgreSQL Documentation: Schemas", "url": "https://www.postgresql.org/docs/current/ddl-schemas.html" }
  ]
}
</script>

Supabase security definer functions are one of the most useful and most misunderstood tools in an AI-built app. Lovable, Bolt and Cursor generate them all the time: a trigger that creates a profile when a user signs up, a helper that checks whether someone is an admin, an RPC function that returns dashboard statistics. Each of these runs with the privileges of the person who created it, which in Supabase is usually the `postgres` role, and that role bypasses row level security. Written carefully, that is exactly what you want. Written carelessly, it is a direct path around every policy you set.

This guide explains, in plain terms, what security definer means, how these functions become data leaks and the patterns that keep them safe.

## Key Takeaways

- **Security definer functions run as their owner**, usually `postgres`, which bypasses row level security.
- **By default any role can execute a new function**, including `anon`, the role used for requests without a logged-in user.
- **Set `search_path = ''`** and schema-qualify every table name inside security definer functions.
- **Check ownership inside the function body.** An execute grant controls who can call a function, not which rows it returns.
- **Revoke execute from `public` and `anon`** and grant it only to the roles that need it.
- **Put helper functions in a private schema** that is not exposed through the API.
- **Run Supabase's security advisor**, which flags mutable search paths and security definer functions executable by `anon` or `authenticated`.

## Invoker vs Definer: The One Concept to Understand

Postgres runs a function either as the user calling it or as its creator. The PostgreSQL documentation states it plainly: `SECURITY INVOKER` executes with the privileges of the user that calls it, and that is the default; `SECURITY DEFINER` executes with the privileges of the user that owns it.

In Supabase, your app talks to the database through roles such as `anon` (visitors without a session) and `authenticated` (logged-in users). Row level security policies are written for those roles. A function marked security definer and created in the Dashboard or by a migration is owned by `postgres`, and as the Supabase documentation warns, that role bypasses row level security. The function can therefore read and write rows the caller is not allowed to touch.

| Property | Security invoker (default) | Security definer |
| --- | --- | --- |
| Runs as | The calling role (anon, authenticated) | The function owner, usually postgres |
| Row level security | Applies normally | Bypassed when owner is postgres |
| Typical uses | Most RPC functions, calculations, queries on the user's own data | Triggers that write to protected tables, role checks inside policies, controlled admin operations |
| Main risk | Function fails because the user lacks access | Function returns or changes data the caller should never reach |
| Required care | Normal policies | search_path, ownership checks, execute privileges, private schema |

The right default is invoker. Use definer only when a function genuinely needs to do something the caller cannot, and then add the safeguards below.

## How Security Definer Functions Leak Data

Here is a pattern we see regularly in AI-generated Supabase projects. The founder asks for "a function that returns a user's orders with totals". The AI writes:

```sql
create function public.get_orders(p_user_id uuid)
returns setof public.orders
language sql
security definer
as $$
  select * from orders where user_id = p_user_id;
$$;
```

The frontend calls `supabase.rpc('get_orders', { p_user_id: user.id })`. It works. But three problems hide in it:

1. **The user ID comes from the caller.** Anyone can call the function with someone else's ID.
2. **Security definer bypasses the orders table's policies**, so row level security does not save you.
3. **Execute is granted to everyone by default**, including `anon`. The Supabase documentation notes that any role can call a function by default, including `anon`. Someone without an account can call the RPC endpoint directly with any user ID.

The fix is usually simple: make the function security invoker so policies apply, or keep it definer but derive the user from `auth.uid()` inside the function rather than accepting it as a parameter, and restrict who can execute it.

## Safe Pattern 1: Pin the search_path

A function looks up unqualified names like `orders` by searching schemas in order. If an attacker could create an object with the same name in a schema searched earlier, a security definer function could be tricked into using it. The PostgreSQL documentation for writing security definer functions safely says the search path should exclude schemas writable by untrusted users.

Supabase recommends the strictest option: `set search_path = ''` and schema-qualify every relation in the function body, such as `public.orders`. As its documentation explains, an empty search path limits the damage when the function can reach a schema you do not want the calling user to reach.

```sql
create function private.has_role(p_role text)
returns boolean
language plpgsql
security definer
set search_path = ''
as $$
begin
  return exists (
    select 1 from public.user_roles
    where user_id = (select auth.uid()) and role = p_role
  );
end;
$$;
```

Supabase's security advisor has a specific lint for this, "function search path mutable", which flags functions without a fixed search path.

## Safe Pattern 2: Check Ownership in the Function Body

Supabase's documentation makes an important distinction: an execute grant controls which roles can call the function, but it does not limit the rows a permitted role gets back. Granting execute to `authenticated` still returns any user's row to every signed-in caller unless the function itself checks ownership.

So inside a security definer function that reads per-user data:

- Use `auth.uid()` to identify the caller; never trust a user ID parameter for authorisation.
- Join through membership tables when data belongs to an organisation or team, and check that the caller belongs.
- Raise an exception if the check fails, rather than returning an empty result that hides a bug.

## Safe Pattern 3: Restrict Execute Privileges

The PostgreSQL documentation notes that execute privilege is granted to `PUBLIC` for newly created functions by default, and recommends revoking it and granting it only to the roles that need it, ideally in the same transaction that creates the function:

```sql
begin;
create function public.admin_stats() ... security definer ...;
revoke all on function public.admin_stats() from public;
revoke all on function public.admin_stats() from anon;
grant execute on function public.admin_stats() to authenticated;
commit;
```

For functions used only inside triggers or policies, you often do not need to grant execute to API roles at all. Supabase's advisors include lints for security definer functions executable by `anon` and by `authenticated`, which help you find functions that were never restricted.

## Safe Pattern 4: Use a Private Schema for Helpers

Supabase exposes certain schemas, typically `public`, through its auto-generated API. Any function in an exposed schema can potentially be called via RPC. Helper functions used inside row level security policies do not need to be callable from the browser, so place them in a schema that is not exposed, such as `private`. The PostgreSQL documentation on schemas explains how schemas separate objects and how privileges on schemas control access.

The Supabase row level security guide shows exactly this approach: a `private.has_good_role()` security definer function, with an empty search path, used inside a policy. This also improves performance, because the role lookup runs once per statement instead of evaluating a policy on the roles table for every row.

## When Security Definer Is the Right Choice

Security definer has legitimate uses, and removing it everywhere can break your app:

- **Signup triggers.** A trigger on `auth.users` that inserts a row into `public.profiles` runs in a context where the user cannot yet write to profiles. Security definer is the standard approach.
- **Role checks in policies.** A policy that checks a roles or memberships table which itself has row level security can recurse or slow down. A small definer helper in a private schema solves both.
- **Controlled operations.** Accepting an invitation, for example, may need to read an invitation row the user cannot see and insert a membership. A definer function can do exactly that and nothing more.

The rule of thumb: a security definer function should do one narrow thing, verify the caller inside, run with a pinned search path and be executable only by those who need it.

## Watch Out for Views Too

Views have a similar trap. The Supabase documentation explains that views bypass row level security by default, because Postgres creates them with the privileges of their creator. A view over a protected table can hand out every row its policies were meant to withhold. On recent Postgres versions, create views `with (security_invoker = true)`; on older versions, revoke access from `anon` and `authenticated` or move the view to an unexposed schema. The security advisor flags these as "security definer view".

## Reviewing an AI-Generated Project

If your app was built with an AI tool, run this review once:

1. List all functions in exposed schemas and note which are security definer.
2. For each definer function, check: does it need to be definer? Does it pin `search_path`? Does it check `auth.uid()` or membership? Who can execute it?
3. Move policy helpers to a private schema.
4. Revoke execute from `public` and `anon` where not needed.
5. Check views for invoker security.
6. Run Supabase's security advisor and resolve the relevant lints.
7. Write tests: call each RPC as an anonymous user, as a user without access and as a legitimate user, and confirm the results.

## Testing Functions Like an Attacker Would

Function bugs are easiest to find by calling the functions the way an attacker would, not through your app's interface. Your frontend probably only calls an RPC with the current user's ID, so in normal use nothing looks wrong. An attacker uses the Supabase URL and the public anon key, which are visible in the browser, and calls the RPC endpoint directly with whatever parameters they like.

A simple testing routine for each RPC function:

- **Call it without a session**, using only the anon key. A function that should require login must fail.
- **Call it as user A with user B's identifiers**: a different user ID, organisation ID, order ID or invoice ID. The function must refuse or return nothing.
- **Call it with unexpected values**: very long strings, negative numbers, empty arrays and null. The function should fail safely, not return everything.
- **Call it as a regular member for admin functions.** Role checks must run inside the function or in a policy, not only in the frontend.

Supabase supports database tests that can run these checks automatically, and its row level security guide recommends adding member and non-member cases for every table. The same idea applies to functions: a short test per function, run in CI, stops a future AI-generated change from quietly reopening the hole.

## Keeping It Safe as the App Grows

Security definer problems tend to return, because each new feature can add new functions. A few habits keep them under control:

- Add a short comment to every security definer function explaining why it needs definer rights.
- Make "search_path pinned, ownership checked, execute restricted" part of your pull request checklist.
- Prefer one shared membership helper over many small copies with slightly different logic.
- Run the security advisor after every migration, not only before launch.
- When an AI tool proposes a new RPC function, ask it explicitly to use security invoker unless there is a stated reason not to, and review the result.

## Common Mistakes With Supabase Security Definer Functions

- Accepting a user ID parameter and trusting it for authorisation.
- Leaving execute granted to `public` and `anon`.
- Forgetting `search_path`, or setting it but using unqualified table names.
- Putting helper functions in the exposed `public` schema.
- Assuming row level security still applies inside a definer function owned by `postgres`.
- Creating views over protected tables without invoker security.

## How LaunchStudio Helps

LaunchStudio audits every function, view and policy in your Supabase project, converts unnecessary security definer functions to invoker, hardens the ones that must stay definer, moves helpers to a private schema, restricts execute privileges and adds tests for anonymous, unauthorised and authorised callers. We fix the issues in your existing Lovable, Bolt or Cursor codebase instead of rebuilding it.

LaunchStudio is powered by Manifera, which has delivered more than 160 software projects for clients including Vodafone, TNO and CFLW. Our engineering team works from Manifera's development centre on Pho Quang Street in Ho Chi Minh City, with client contact through Herengracht 420 in Amsterdam. Learn more about [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: An RPC Function Anyone Could Call

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Arnhem runs a membership app for sports clubs, built with Lovable and Supabase. Row level security is enabled on every table, and the founder believes the data is protected. A club administrator notices that a browser extension shows API calls to `get_member_payments` with a club ID in the request, and wonders what happens if the ID is changed.

The review confirms the problem. Twelve functions in the `public` schema are security definer, generated over several months. Five accept a club or user ID parameter without checking membership, all are executable by `anon` and none pin `search_path`. Two views over the payments table bypass row level security.

The fix converts seven functions to security invoker, rewrites the remaining five to derive the caller from `auth.uid()` and check club membership, pins search paths, moves role helpers to a private schema, revokes execute from `anon` and `public`, recreates the views with invoker security and adds automated tests for each RPC.

**Result:** the security advisor shows no definer-related warnings, and calls with another club's ID return an authorisation error.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically one to two weeks.

## Frequently Asked Questions

### (Scenario: an AI tool generated RPC functions) What does security definer mean in Supabase?

The function runs with the privileges of its owner instead of the caller. In Supabase the owner is usually postgres, which bypasses row level security, so the function can read and change data the caller cannot.

### (Scenario: row level security is already enabled) Does row level security protect data inside security definer functions?

Not when the owner bypasses it. You must check ownership inside the function with auth.uid() or membership lookups, and restrict who can execute it.

### (Scenario: tightening function access) How do I stop anonymous users from calling a function?

Revoke execute from public and anon, then grant execute only to the roles that need it, such as authenticated. Do it in the same transaction that creates the function.

### (Scenario: needing a database review) How does Manifera help secure Supabase and Postgres databases?

Manifera's engineers review database schemas, policies, functions and privileges for production applications. LaunchStudio applies this to AI-built Supabase apps with a fixed-price review and fixes.

### (Scenario: a signup trigger creating profiles) Is it ever correct to use security definer?

Yes, for narrow tasks such as signup triggers, role checks inside policies and controlled operations like accepting invitations. Pin search_path, check the caller, restrict execute and keep helpers in a private schema.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What does security definer mean in Supabase?",
      "acceptedAnswer": { "@type": "Answer", "text": "The function runs as its owner, usually postgres, which bypasses row level security." }
    },
    {
      "@type": "Question",
      "name": "Does row level security protect data inside security definer functions?",
      "acceptedAnswer": { "@type": "Answer", "text": "Not when the owner bypasses it; check ownership inside the function and restrict execute." }
    },
    {
      "@type": "Question",
      "name": "How do I stop anonymous users from calling a function?",
      "acceptedAnswer": { "@type": "Answer", "text": "Revoke execute from public and anon and grant it only to roles that need it." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera help secure Supabase and Postgres databases?",
      "acceptedAnswer": { "@type": "Answer", "text": "Manifera engineers review schemas, policies, functions and privileges; LaunchStudio applies this to AI-built apps." }
    },
    {
      "@type": "Question",
      "name": "Is it ever correct to use security definer?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, for narrow tasks like signup triggers and policy role checks, with safeguards." }
    }
  ]
}
</script>
