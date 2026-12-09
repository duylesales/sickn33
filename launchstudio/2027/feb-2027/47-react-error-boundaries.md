---
Title: "React Error Boundaries: Stop One Bug From Blanking Your Whole AI-Built App"
Keywords: react error boundaries, white screen react app, error handling lovable app, react-error-boundary library, foutafhandeling react, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# React Error Boundaries: Stop One Bug From Blanking Your Whole AI-Built App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "React Error Boundaries: Stop One Bug From Blanking Your Whole AI-Built App",
  "description": "How to use React error boundaries in Lovable, Bolt and Next.js apps so one failing component does not turn the whole screen white: what error boundaries catch and miss, where to place them, how to use react-error-boundary and Next.js error files, how to handle async and event handler errors, and how to report errors to Sentry with useful context.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-22",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/react-error-boundaries" },
  "citation": [
    { "@type": "CreativeWork", "name": "React Docs: Catching Rendering Errors With an Error Boundary", "url": "https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary" },
    { "@type": "CreativeWork", "name": "react-error-boundary on GitHub", "url": "https://github.com/bvaughn/react-error-boundary" },
    { "@type": "CreativeWork", "name": "Next.js Docs: Error Handling", "url": "https://nextjs.org/docs/app/getting-started/error-handling" },
    { "@type": "CreativeWork", "name": "Sentry Docs: React Error Boundary", "url": "https://docs.sentry.io/platforms/javascript/guides/react/features/error-boundary/" },
    { "@type": "CreativeWork", "name": "MDN: unhandledrejection Event", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Window/unhandledrejection_event" }
  ]
}
</script>

React error boundaries are the reason some apps show a friendly "something went wrong in this panel" message while others turn completely white. In React, an error thrown while rendering a component unmounts the entire component tree if nothing catches it. For a user, that looks like the app crashed: a blank page, no navigation, no way back except refreshing. AI-built apps generated with Lovable, Bolt or v0 often have no error boundaries at all, so one unexpected null value in one widget takes down the dashboard, the settings page and everything else.

This guide explains what error boundaries do, what they do not catch, where to place them, how to implement them in Vite-based React apps and Next.js, and how to connect them to error monitoring so you learn about problems before users email you.

## Key Takeaways

- **Without an error boundary, a render error unmounts the whole app**, producing a white screen.
- **Error boundaries catch errors during rendering** of their child components and show a fallback UI instead.
- **They do not catch errors in event handlers, async code** or server-side rendering; handle those separately.
- **Place boundaries at several levels**: around the app, around routes and around risky widgets.
- **Use react-error-boundary** in Vite apps and the error file conventions in Next.js.
- **Report caught errors** to a monitoring tool such as Sentry, with user and route context.

## Why White Screens Happen

When a component throws during rendering, for example because it reads `user.profile.name` while `profile` is null, React needs to decide what to show. Since React 16, the behaviour is to remove the whole tree rather than display a partially broken UI. The React documentation describes error boundaries as the mechanism for catching such errors and showing a fallback.

In AI-generated code, render errors often come from:

- Data that is null or has a different shape than the AI assumed.
- API responses that fail and are rendered as if they succeeded.
- Third-party components that throw on unexpected props.
- Date and number formatting with invalid values.
- Feature flags or environment variables missing in production.

## What Error Boundaries Catch and Miss

| Error source | Caught by error boundary? | What to do instead |
| --- | --- | --- |
| Rendering of child components | Yes | Boundary with fallback |
| Lifecycle methods and constructors of children | Yes | Boundary with fallback |
| Event handlers (onClick, onSubmit) | No | try/catch and user feedback |
| Async code (fetch, setTimeout, promises) | No, unless rethrown during render | Handle in data layer, or surface into a boundary |
| Server-side rendering | No | Framework error handling |
| Errors in the boundary itself | No | Parent boundary |

The event handler gap is important: a failing "Save" button should show an error message, not crash the page, and it needs its own handling.

## Implementing a Boundary

Error boundaries are class components that implement `static getDerivedStateFromError` to render a fallback and `componentDidCatch` to log the error. Most teams use the react-error-boundary library instead of writing the class themselves. It provides an `ErrorBoundary` component with:

- **fallback or FallbackComponent**: what to show when an error occurs.
- **onError**: a callback to report the error.
- **resetKeys and onReset**: a way to recover, for example when the route or input changes.
- **useErrorBoundary hook**: lets you push errors from event handlers or async code into the nearest boundary with `showBoundary`.

A good fallback explains what happened in plain words, offers a "Try again" button that resets the boundary, keeps navigation available and does not show stack traces to users.

## Where to Place Boundaries

| Level | Purpose | Fallback |
| --- | --- | --- |
| App root | Last line of defence | Full-page message with reload and support link |
| Each route or page | Keep navigation working when one page fails | Page-level message, rest of layout intact |
| Risky widgets | Charts, editors, third-party embeds, AI output renderers | Small inline message in the widget's place |
| Lists of items | One broken item should not hide the list | Item-level placeholder |

A dashboard with five widgets should keep four working when one fails. That alone makes your app feel much more robust.

## Error Handling in Next.js

Next.js App Router has file conventions for errors, described in its error handling documentation. An `error.js` file in a route segment wraps that segment in an error boundary automatically, showing your component when something fails, with a `reset` function to retry. A `global-error.js` file handles errors in the root layout. Server-side errors are handled by Next.js, and the client-side boundary shows a generic message in production to avoid leaking details.

For expected errors, such as a form validation failure in a server action, return the error as data and display it, rather than throwing. Reserve thrown errors for unexpected situations.

## Handling Event Handler and Async Errors

For errors outside rendering:

- **Wrap async actions** in try/catch and show a toast or inline message.
- **Use your data fetching library's error states**: TanStack Query, for example, exposes an error state for each query and mutation.
- **Push critical errors into a boundary** with `showBoundary` when the component cannot continue.
- **Listen for unhandled promise rejections** with the `unhandledrejection` event, described on MDN, and report them to monitoring.

## Reporting Errors

An error boundary that silently shows a fallback hides problems from you. Connect it to monitoring:

- Sentry offers an ErrorBoundary component for React that reports caught errors with component stacks, as described in its documentation.
- Add context: route, user ID or organisation ID, app version and feature flags.
- Upload source maps to your monitoring tool so stack traces point to your original code, but do not serve them publicly if you want to keep code private.
- Set alerts for new error types and spikes after a deploy.

Be mindful of personal data: do not send form contents or sensitive fields in error reports, and configure scrubbing.

## Designing Good Fallbacks

Users forgive errors that are explained and recoverable. A good fallback:

- Says what failed in plain language: "We could not load your invoices."
- Suggests an action: "Try again" or "Go back to the dashboard."
- Offers a way to contact support, optionally with an error ID that matches your monitoring.
- Matches the app's design, so it does not look like a crash.

Avoid technical messages such as "TypeError: Cannot read properties of undefined".

## Testing Error Boundaries

Make sure boundaries actually work:

- Add a test-only component that throws, and check that the fallback appears and the rest of the page remains.
- In end-to-end tests, mock an API response with unexpected data and confirm the page does not go white.
- Check that errors reach your monitoring tool in a staging environment.

## Preventing Render Errors at the Source

Error boundaries limit damage, but fewer errors is better. Practical prevention:

- **Validate API responses** with a schema library such as Zod before rendering, so unexpected shapes are caught in the data layer.
- **Use TypeScript strictly**, including strict null checks, so possibly missing values are visible while coding.
- **Handle loading, empty and error states explicitly** in every component that renders remote data.
- **Use optional chaining with care**: `user?.profile?.name` prevents a crash but may hide a real data problem; combine it with a sensible fallback value and logging.
- **Test with realistic data**, including empty lists, long names, missing images and special characters.

## Asking AI Tools for Better Error Handling

AI coding tools can add error boundaries well when asked precisely. Instead of "add error handling", try: "Wrap each dashboard widget in an ErrorBoundary from react-error-boundary with an inline fallback that shows a retry button, and report errors to Sentry with the widget name as a tag." Review the result to make sure boundaries are placed where you intended and that fallbacks do not swallow errors silently. Ask the tool to also add try/catch with user feedback to every form submission handler, since boundaries do not cover those.

## Error Boundaries and Suspense

React's Suspense shows a fallback while a component is loading, for example while lazy-loaded code or data arrives. Error boundaries and Suspense work well together: Suspense handles "not ready yet", the error boundary handles "failed". A common pattern is to wrap a lazily loaded route or widget in both, with the error boundary outside the Suspense boundary, so a failed load shows an error message with a retry option instead of an endless spinner. When code splitting is used, a failed chunk download after a new deployment is a typical cause of errors, and a retry or reload button in the fallback solves it for users.

## A Practical Rollout Plan

If your app has no error boundaries today, you do not need to restructure everything at once. A rollout over a few days works well:

1. **Day one: monitoring.** Install an error monitoring tool with source maps, so you can see which errors actually happen in production and how often.
2. **Day one: root boundary.** Add one boundary around the whole app with a friendly full-page fallback and a reload button. This alone replaces white screens with a recoverable message.
3. **Day two: route boundaries.** Wrap each page so that navigation and layout stay visible when a page fails.
4. **Day three: widget boundaries.** Use monitoring data to identify the components that fail most often and give them their own inline fallbacks.
5. **Day four: event handlers.** Review forms and buttons that call APIs and add consistent error feedback.
6. **Ongoing: fix root causes.** Use the error reports to fix the underlying bugs, starting with the most frequent.

This order gives users the biggest improvement first and gives you data to prioritise the rest.

## Recovering State After an Error

A fallback with a "Try again" button only helps if retrying can succeed. Think about what state causes the error. If a widget crashes because of corrupted local state, such as a value stored in localStorage, resetting the boundary will render the same error again. In that case, the reset handler should also clear the relevant state or refetch data. react-error-boundary's onReset callback is the right place for this. For data-driven errors, invalidating the related query in your data fetching library before retrying often fixes the problem.

## Common Mistakes

- No error boundaries at all, so any render error produces a white screen.
- One boundary at the root only, so the whole page is replaced by an error.
- Expecting boundaries to catch errors in onClick handlers.
- Fallbacks that show raw error messages and stack traces.
- Boundaries without reporting, so errors go unnoticed.
- No reset mechanism, so the user must reload the whole page.

## How LaunchStudio Helps

In a Launch Ready project, we add error boundaries at root, route and widget level, implement friendly fallbacks with retry, handle event and async errors consistently, set up Sentry or a similar tool with source maps and privacy-safe context, and add tests that confirm one failing component cannot blank your app.

LaunchStudio is backed by Manifera's 120+ engineers, who build and maintain production React applications for European clients. Visit us at Herengracht 420 in Amsterdam, or at Manifera's offices on Tras Street in Singapore and Pho Quang Street in Ho Chi Minh City. Learn about [Manifera Technologies](https://www.manifera.com/about-us/manifera-technologies/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: The Dashboard That Went White on Mondays

Charlotte Weening built a fleet maintenance dashboard for small transport companies in Lovable with Supabase. Every Monday morning, some customers reported that the app showed a white screen. Refreshing sometimes helped and sometimes did not. Charlotte could not reproduce it, and her AI tool suggested adding loading spinners, which did not fix anything.

LaunchStudio added Sentry with source maps first. Within a day, the cause was visible: a chart widget for weekly fuel costs crashed when a vehicle had no fuel entries yet for the new week, because the code divided by a total that was undefined and then formatted the result as a date by mistake. The error took down the entire dashboard, including the vehicle list and maintenance alerts. There were no error boundaries anywhere in the app.

The team fixed the chart logic, added an app-level boundary with a support link, route-level boundaries for each page and widget-level boundaries for the six dashboard widgets using react-error-boundary with retry buttons. Form submissions got consistent error toasts, and unhandled promise rejections were reported to Sentry.

**Result:** White screen reports stopped entirely. When a third-party map embed failed a month later, only the map widget showed a fallback while the rest of the dashboard kept working.

> *"Before, one bad number killed the whole app. Now one broken widget just says sorry and the rest keeps working."*
> - **Charlotte Weening, Founder, VlootCheck (Zwolle)**

**Cost & Timeline:** €1,300 Launch Ready project, completed in 4 working days.

## Frequently Asked Questions

### What is a React error boundary?

A component that catches errors during rendering of its child components and shows a fallback UI instead of letting the whole app unmount into a white screen.

### Do error boundaries catch errors in event handlers?

No. Errors in event handlers, async code and server-side rendering are not caught. Use try/catch, your data library's error states or push errors into a boundary with a hook.

### Where should I place error boundaries?

At the app root, around each route and around risky widgets such as charts, editors and embeds, so one failure does not take down the rest of the page.

### Can Manifera improve error handling in my React app?

Yes. Manifera's engineers implement error boundaries, consistent error handling, monitoring with source maps and tests. LaunchStudio offers this to founders of AI-built apps.

### Does app stability affect AI search visibility?

Indirectly. CEO Herre Roelevink notes that stable apps earn better reviews and fewer complaints, and AI assistants draw on that reputation when recommending tools.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is a React error boundary?",
      "acceptedAnswer": { "@type": "Answer", "text": "A component that catches render errors and shows a fallback." }
    },
    {
      "@type": "Question",
      "name": "Do error boundaries catch errors in event handlers?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, handle event and async errors separately." }
    },
    {
      "@type": "Question",
      "name": "Where should I place error boundaries?",
      "acceptedAnswer": { "@type": "Answer", "text": "At the root, per route and around risky widgets." }
    },
    {
      "@type": "Question",
      "name": "Can Manifera improve error handling in my React app?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, boundaries, monitoring and tests." }
    },
    {
      "@type": "Question",
      "name": "Does app stability affect AI search visibility?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through reviews and reputation." }
    }
  ]
}
</script>