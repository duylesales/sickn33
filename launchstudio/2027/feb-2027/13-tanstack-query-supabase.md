---
Title: "TanStack Query With Supabase: Caching, Refetching and Stale Data Done Right"
Keywords: tanstack query with supabase, react query supabase, tanstack query staletime, query invalidation supabase, optimistic updates react query, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# TanStack Query With Supabase: Caching, Refetching and Stale Data Done Right

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "TanStack Query With Supabase: Caching, Refetching and Stale Data Done Right",
  "description": "How to use TanStack Query with Supabase in AI-built React apps: understanding the important defaults, designing query keys that include tenant and filters, choosing staleTime, invalidating after mutations, using optimistic updates safely, combining caching with Realtime, avoiding data leaks between users on logout and reducing unnecessary database load.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-06",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/tanstack-query-supabase" },
  "citation": [
    { "@type": "CreativeWork", "name": "TanStack Query Docs: Overview", "url": "https://tanstack.com/query/latest/docs/framework/react/overview" },
    { "@type": "CreativeWork", "name": "TanStack Query Docs: Important Defaults", "url": "https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults" },
    { "@type": "CreativeWork", "name": "TanStack Query Docs: Query Invalidation", "url": "https://tanstack.com/query/latest/docs/framework/react/guides/query-invalidation" },
    { "@type": "CreativeWork", "name": "TanStack Query Docs: Optimistic Updates", "url": "https://tanstack.com/query/latest/docs/framework/react/guides/optimistic-updates" },
    { "@type": "CreativeWork", "name": "Supabase Docs: Realtime", "url": "https://supabase.com/docs/guides/realtime" }
  ]
}
</script>

TanStack Query with Supabase is the combination behind many Lovable, Bolt and Cursor apps, often without the founder knowing it. Lovable projects commonly include TanStack Query (previously called React Query) to fetch data, cache it and keep screens up to date. Used well, it makes apps feel fast and reduces database load. Used the way AI tools often generate it, it produces stale lists after edits, duplicate requests on every window focus, data from the previous user flashing after logout and Supabase usage far higher than the app's traffic suggests.

This guide explains the defaults that surprise people, how to design query keys and caching for a multi-tenant Supabase app and the patterns that keep data correct and costs low.

## Key Takeaways

- **Know the defaults.** Queries are considered stale immediately and refetch on mount, window focus and reconnect unless you configure otherwise.
- **Query keys must include everything the result depends on**: organisation, user, filters, pagination.
- **Set `staleTime` per kind of data** instead of accepting zero everywhere.
- **Invalidate the right queries after mutations** so lists and details update.
- **Clear the cache on logout and organisation switch** to avoid showing one user's data to another.
- **Combine with Realtime carefully**: use events to invalidate or update the cache, not to fetch everything.

## The Defaults That Surprise Founders

The TanStack Query documentation on important defaults describes behaviour that is sensible for many apps but surprising when you do not expect it:

| Default | What it means in practice |
| --- | --- |
| Cached data is stale immediately (`staleTime` of 0) | Every new component mount triggers a background refetch |
| Refetch on window focus | Switching browser tabs back to your app refetches active queries |
| Refetch on reconnect | Network blips trigger refetches |
| Inactive queries are garbage collected after a few minutes | Leaving a page and coming back later fetches again |
| Failed queries retry several times with backoff | A failing query produces multiple requests before showing an error |

None of these is wrong. Together, in an app where a dashboard mounts ten components that each run their own query, they can produce dozens of Supabase requests every time a user glances back at the tab. Multiply by hundreds of users and you see the effect in your database metrics.

## Step 1: Design Query Keys Properly

The query key is the cache's identity for a piece of data. If two different results share a key, users can see the wrong data. If the same data uses different keys, you fetch it twice.

A good key structure lists everything the query depends on, from general to specific:

- `['organisations', orgId, 'projects', { status, page }]`
- `['organisations', orgId, 'projects', projectId]`
- `['me', 'profile']`

AI-generated code often uses keys like `['projects']` while the query function filters by the current organisation from some global state. When the user switches organisation, the key stays the same and the cache serves the previous organisation's projects until a refetch happens. Including `orgId` in the key makes each organisation's data separate.

A small key factory file, with functions that build keys for each resource, keeps keys consistent across components and makes invalidation reliable.

## Step 2: Choose `staleTime` Per Data Type

Not all data changes at the same rate. Configure `staleTime` according to how fresh data must be:

- **Reference data** such as countries, categories or plan features: long staleTime, such as hours.
- **The user's profile and organisation settings**: minutes.
- **Lists that other users edit**: short staleTime combined with invalidation or Realtime.
- **Live operational data**, such as a queue of incoming orders: short staleTime or Realtime updates.

Setting a sensible default in the QueryClient, such as 30 seconds, and overriding it per query removes most unnecessary refetches without making data feel outdated. Consider disabling refetch on window focus for heavy queries where it adds little value.

## Step 3: Invalidate After Mutations

When a user creates, edits or deletes something, the screens showing that data must update. The query invalidation documentation explains how `invalidateQueries` marks matching queries as stale and refetches active ones. With a good key structure, invalidating `['organisations', orgId, 'projects']` refreshes both the list and individual project queries under that prefix.

Common problems in generated code:

- No invalidation at all, so the list shows old data until a refresh.
- Invalidating everything with `queryClient.invalidateQueries()` after every change, which refetches the whole app.
- Updating local component state instead of the cache, so other components showing the same data stay stale.

## Step 4: Use Optimistic Updates Where They Help

Optimistic updates change the cache immediately, before the server confirms, so the interface feels instant. The optimistic updates guide describes how to snapshot previous data, apply the change, roll back on error and invalidate when done.

Use them for actions that almost always succeed and are easy to reverse, such as toggling a task complete or reordering a list. Avoid them for actions with server-side rules that might reject the change, such as payments, approvals or anything Row Level Security might refuse. Always handle the rollback: if the server rejects the change, the interface must return to the true state and show a message.

## Step 5: Clear the Cache on Logout and Tenant Switch

This one is a security issue. The query cache lives in the browser's memory. If a user logs out and another user logs in on the same device without a full page reload, cached queries with keys that do not include the user can show the previous user's data for a moment, or longer if staleTime is long.

On logout, call `queryClient.clear()` and reset any persisted cache. On organisation switch, either include the organisation in every key or remove queries for the previous organisation. If you persist the cache to local storage for offline use, encrypt or avoid persisting sensitive data and clear it on logout.

Remember that Row Level Security protects the database, not the cache. A correct policy does not stop stale cached data from being displayed.

## Step 6: Combine With Supabase Realtime

Supabase Realtime can notify the browser when rows change. A common generated pattern subscribes to a table and refetches the entire list on every event. With busy tables, that multiplies queries.

Better options:

- On an insert or update event, update the specific item in the cache with `setQueryData` if the event contains enough data, respecting what the user is allowed to see.
- Or invalidate only the affected queries and let TanStack Query refetch them once, even if several events arrive close together.
- Subscribe with filters, such as rows for the current organisation, instead of the whole table.

Remember that Realtime respects your access rules only if configured to do so; check that users cannot receive events for rows they cannot read.

## Step 7: Reduce Database Load

Caching is your friend for performance:

- Avoid running the same query in several components with different keys; share a hook.
- Use `select` in queries to transform data instead of fetching extra fields.
- Paginate long lists and use `keepPreviousData` style behaviour so page changes do not flash empty states.
- Prefetch data the user is likely to need next, such as the detail page when hovering a row, only when it is cheap.

Watch request counts in Supabase after changes. A well-configured app often makes a fraction of the requests of the default setup.

## Where Query Functions Should Live

In many AI-generated projects, Supabase calls are written inline inside components, each slightly different: one selects all columns, another selects three, one filters by organisation, another forgets. When the same data is fetched in five places, fixing a bug means finding all five.

Move data access into a small layer of hooks or functions per resource, such as `useProjects(orgId, filters)` and `useProject(orgId, projectId)`. Each hook uses the key factory, a single query function with explicit column selection and the agreed staleTime. Mutations live next to them, such as `useUpdateProject`, and know which keys to invalidate.

This structure has three benefits. Components become simpler and only render data. Caching and invalidation rules are defined once per resource. And when you add a column, change a filter or tighten security, you change one file. It also gives AI coding assistants a clear pattern to follow, which they do well when it exists in the codebase.

## Error and Loading States

TanStack Query gives every query a status. Generated components often check only for loading and data, ignoring errors, so a failed request shows an empty list that looks like "no results". Render explicit error states with a retry button, and distinguish "no data" from "could not load data". Configure retries sensibly: retrying a permission error three times does not help, so skip retries for 401 and 403 responses.

## A Worked Example: The Dashboard That Ran 40 Queries

A project dashboard ran 40 Supabase requests on every tab focus. Each widget used its own query with keys like `['stats']`, all with default staleTime, and a Realtime subscription refetched every widget on any change in the tasks table.

The fix introduced a key factory with organisation IDs, a default staleTime of 30 seconds, longer staleTime for reference data, disabled focus refetching on heavy widgets and replaced the Realtime refetch with targeted invalidation of the task queries only. Requests on focus dropped to four, and the dashboard felt faster.

## Testing Your Caching

Use the TanStack Query Devtools in development to watch queries, their keys and their states. Test these scenarios before launch: edit an item and check every screen showing it; log out and log in as another user without reloading; switch organisations; lose and restore the network; open two tabs and edit in one. Each should show correct data quickly.

## Common Mistakes With TanStack Query and Supabase

- Keys missing organisation or filter parameters.
- Default staleTime of zero everywhere, causing constant refetches.
- No invalidation after mutations, or invalidating everything.
- Optimistic updates without rollback.
- Cache not cleared on logout.
- Realtime events triggering full refetches of large lists.
- Supabase calls duplicated inline across components instead of shared hooks.
- Errors rendered as empty lists, hiding failed requests from users and from you.

## How LaunchStudio Helps

In a Launch Ready project, we review your data fetching, introduce a key factory with tenant-aware keys, configure staleTime and refetch behaviour per data type, fix invalidation after mutations, add safe optimistic updates, clear caches on logout and connect Realtime efficiently. The result is a faster app with lower Supabase usage and no cross-user data flashes.

LaunchStudio is backed by Manifera's 120+ engineers, who build React front ends on top of complex data for clients in Europe and Asia. Meet us at Herengracht 420 in Amsterdam; engineering is done at Manifera's centre on Pho Quang Street in Ho Chi Minh City. Read more [about Manifera](https://www.manifera.com/about-us/) or [send us your app link](https://launchstudio.eu/#contact).

## Real example

### An AI-Native Founder in Action: The Wrong Client's Invoices for Two Seconds

Lucas Damen built a bookkeeping portal for small accounting offices around Venlo and Roermond in Lovable with Supabase. Accountants switch between client companies all day. One accountant noticed that after switching from one client to another, the invoice list briefly showed the previous client's invoices before updating. A week later, a client user who shared a laptop with a colleague saw the colleague's dashboard for a moment after logging in.

LaunchStudio found query keys like `['invoices']` and `['dashboard']`, with the client ID read from a global store inside the query function. The cache was never cleared on logout or client switch. The dashboard ran a dozen queries that refetched on every tab focus, and a Realtime subscription refetched the entire invoice list on each change, so Supabase usage had grown much faster than the number of offices.

The team introduced a key factory including office and client IDs, cleared the cache on logout and removed previous client queries on switch. Default staleTime became 30 seconds, with longer times for reference data. Mutations now invalidate targeted keys, and Realtime events update individual invoices in the cache. Error states replaced empty lists for failed requests.

**Result:** Cross-client data flashes stopped completely, dashboard requests dropped by roughly three quarters and accountants report that switching clients feels instant.

> *"Two seconds of the wrong client's invoices is a trust problem for an accountant. Now every switch shows the right data, and my database bill went down."*
> - **Lucas Damen, Founder, BoekhoudPortaal (Venlo)**

**Cost & Timeline:** €2,000 Launch Ready project, completed in 5 working days.

## Frequently Asked Questions

### Why does my app refetch data every time I switch tabs?

TanStack Query refetches stale queries on window focus by default, and data is stale immediately unless you set staleTime. Configure staleTime per data type and disable focus refetching for heavy queries.

### What should be in a TanStack Query key with Supabase?

Everything the result depends on: organisation or tenant, user where relevant, resource, ID, filters and pagination. Missing parameters cause wrong cached data.

### Does Row Level Security protect cached data?

No. RLS protects the database, but cached data in the browser can still be shown after logout or tenant switch. Clear the cache on logout and include tenants in keys.

### How does Manifera manage client-side data caching?

Manifera's engineers design query keys, caching rules and invalidation strategies alongside the backend, and test them for correctness and load. LaunchStudio brings this to Supabase apps.

### Does better caching help SEO?

For public pages, faster responses and fewer loading states improve user experience and Core Web Vitals. CEO Herre Roelevink adds that fast, stable pages are also easier for AI crawlers to read.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Why does my app refetch data every time I switch tabs?",
      "acceptedAnswer": { "@type": "Answer", "text": "Default staleTime is zero and focus refetching is on; configure both." }
    },
    {
      "@type": "Question",
      "name": "What should be in a TanStack Query key with Supabase?",
      "acceptedAnswer": { "@type": "Answer", "text": "Tenant, user, resource, ID, filters and pagination." }
    },
    {
      "@type": "Question",
      "name": "Does Row Level Security protect cached data?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, clear the cache on logout and use tenant-aware keys." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera manage client-side data caching?",
      "acceptedAnswer": { "@type": "Answer", "text": "Deliberate keys, caching rules and invalidation, tested for correctness and load." }
    },
    {
      "@type": "Question",
      "name": "Does better caching help SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through speed and stable pages." }
    }
  ]
}
</script>