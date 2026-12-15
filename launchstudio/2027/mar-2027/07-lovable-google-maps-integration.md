---
Title: "Lovable Google Maps Integration: Places Autocomplete, API Key Restrictions and Billing Control"
Keywords: lovable google maps integration, google maps api key restrictions, places api new autocomplete, google maps session tokens, google maps billing alerts, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Lovable Google Maps Integration: Places Autocomplete, API Key Restrictions and Billing Control

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lovable Google Maps Integration: Places Autocomplete, API Key Restrictions and Billing Control",
  "description": "A production guide to a Lovable Google Maps integration: why the browser key is public by design, how to restrict it by website and API, moving from legacy Places Autocomplete to Places API (New), using session tokens, calling server-side APIs from Supabase Edge Functions and setting budgets and quotas.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-04",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/lovable-google-maps-integration" },
  "citation": [
    { "@type": "CreativeWork", "name": "Google Maps Platform: API Security Best Practices", "url": "https://developers.google.com/maps/api-security-best-practices" },
    { "@type": "CreativeWork", "name": "Google Maps Platform: Place Autocomplete (Legacy)", "url": "https://developers.google.com/maps/documentation/javascript/legacy/place-autocomplete" },
    { "@type": "CreativeWork", "name": "Google Maps Platform: Session Tokens (Places API Legacy)", "url": "https://developers.google.com/maps/documentation/places/web-service/legacy/session-tokens" },
    { "@type": "CreativeWork", "name": "Google Maps Platform: Billing and Pricing Overview", "url": "https://developers.google.com/maps/billing-and-pricing/overview" },
    { "@type": "CreativeWork", "name": "Google Cloud: Manage API Keys", "url": "https://docs.cloud.google.com/docs/authentication/api-keys" }
  ]
}
</script>

A Lovable Google Maps integration is a common request for marketplaces, delivery apps, booking platforms and any product where an address matters. "Show a map of nearby studios", "autocomplete the address field", "calculate the distance to the customer": the AI writes the code, you paste an API key, and the map appears. For a while, nothing seems wrong.

Then one of three things happens. A billing email arrives showing usage far above your traffic. Google sends a warning that the key is unrestricted. Or the autocomplete stops working because the project uses a legacy API that cannot be enabled on a new Google Cloud project. This guide explains how to build maps and address features in a Lovable app that are restricted, cost-controlled and on current APIs.

## Key Takeaways

- **The Maps JavaScript key is visible by design.** Its protection is restrictions: limit it to your domains and to the APIs it needs.
- **Use separate keys** for the browser, for server-side calls from Supabase Edge Functions and for each environment.
- **Places API (Legacy) is closing for new projects.** Google's documentation states that as of October 2026 it can no longer be enabled for new Google Cloud projects; build new features on Places API (New).
- **Use session tokens** with autocomplete so typing and selecting an address are grouped for billing.
- **Request only the fields you need.** Place data fields influence the price of each request.
- **Set budget alerts and quotas** in the Google Cloud console before launch, not after the first invoice.

## Why the Browser Key Is Different

Most API keys must be hidden. Google Maps JavaScript keys are different: the map loads in the visitor's browser, so the key travels with the page. Hiding it is impossible. Google's API security best practices and the Google Cloud documentation on API keys explain the alternative: restrict where and how the key can be used.

There are two kinds of restrictions, and you want both:

| Restriction | What it does | Example |
| --- | --- | --- |
| Application restriction | Limits which websites, IP addresses or apps can use the key | HTTP referrer `https://app.example.com/*` |
| API restriction | Limits which Google APIs the key can call | Only Maps JavaScript API and Places API (New) |

The Google Cloud documentation is direct about the risk: API keys without API restrictions can be used with all APIs that accept keys in that project. An unrestricted key copied from your website can be used on someone else's site or for other paid APIs, and you pay for it.

AI-generated setups almost always skip restrictions, because the key works fine without them in development. Restrict the key before your first public launch, and add your preview and staging domains explicitly rather than allowing everything.

## Step 1: Plan Your Keys

Create one Google Cloud project per environment, or at least separate keys per environment and purpose:

- **Browser key for production:** restricted to your production domains, limited to the client-side APIs you use.
- **Browser key for staging and previews:** restricted to those domains, with lower quotas.
- **Server key:** used only from Supabase Edge Functions for geocoding, distance calculations or place details you store. Restrict it to the web service APIs it needs. Because Edge Functions do not have fixed outbound IP addresses on every plan, IP restrictions may not be possible; in that case API restrictions and quotas matter even more, and the key must stay in Edge Function secrets.

Google's best practices also recommend separate keys per application to limit the impact of a compromised key and to manage quotas, and warn that regenerating keys should be done carefully because it breaks every place the old key is used.

## Step 2: Choose Current APIs

Google Maps Platform has been moving from older "legacy" products to newer versions. The documentation marks Places API (Legacy) and the legacy Place Autocomplete widget as legacy products, and the session token page states that as of October 2026 Places API (Legacy) can no longer be enabled for new Google Cloud projects, while existing projects remain supported.

That has a practical consequence for Lovable apps. Many tutorials and AI suggestions still generate code for the legacy `google.maps.places.Autocomplete` class. If you create a fresh Google Cloud project for production, that code may simply not work. Build new address features on Places API (New) and its autocomplete components, and if your prototype uses legacy APIs in an older project, plan the migration rather than relying on the exception.

## Step 3: Address Autocomplete That Does Not Waste Money

Address autocomplete sends a request as the user types. Without care, a single address entry can generate a dozen billable requests. Three techniques keep this under control:

1. **Session tokens.** A session token groups the autocomplete requests a user makes while typing with the final place details request when they select a result. Google's documentation explains that sessions begin with the first autocomplete call and end when a place is selected. Generate a new token for each address entry, not one per page load, and never reuse a token after selection.
2. **Debounce and minimum length.** Do not send a request for every keystroke. Wait until the user has typed three or more characters and paused briefly.
3. **Restrict the search.** Limit results to the countries you serve and, where useful, bias them towards a region. This improves relevance and reduces wasted lookups.

When the user selects a result, request only the fields you actually store, such as formatted address, components and coordinates. Requesting extra data like photos, ratings or opening hours for an address field increases the cost of each selection without benefit.

## Step 4: Server-Side Calls in Edge Functions

Some map features belong on the server: geocoding addresses that come from imports, calculating delivery distances for pricing, or validating that an address is within your service area before accepting an order. Put these in Supabase Edge Functions with the server key stored as a secret.

Guard them like any other paid endpoint:

- Require an authenticated user, or a trusted internal trigger.
- Validate inputs and limit how many lookups a user can trigger per minute and per day.
- Cache results. An address geocoded once does not need to be geocoded again for every order. Check Google Maps Platform terms for what you may store and for how long, because caching rules differ per data type.
- Store the result you need, such as coordinates for a delivery zone check, rather than calling the API on every page view.

Never let the client decide prices based on its own distance calculation. If the delivery fee depends on distance, calculate it on the server.

## Step 5: Budgets, Quotas and Alerts

Google Maps Platform billing is usage-based per SKU, with free usage thresholds and subscription plans that change over time. The billing and pricing overview recommends monitoring and controlling spend with budget alerts and usage quotas in the Google Cloud console. Set both before launch:

- **Budget alerts** at several thresholds, for example 50, 90 and 100 percent of what you expect to spend monthly, sent to more than one person.
- **Quotas per API**, such as requests per day for Places and Geocoding, set slightly above your expected peak. A quota stops runaway usage; an alert only tells you about it.
- **A review after the first week** of real traffic, comparing requests with active users, so you notice if autocomplete or a map reload loop is generating far more calls than expected.

A common hidden cost in single-page apps is a map component that re-initialises on every state change. Each initialisation can count as a map load. Make sure the map is created once and updated, not recreated.

## Privacy and Location Data

Location data says a lot about people: where they live, work and travel. Treat it accordingly.

- Ask for the browser's geolocation only when the user performs an action that needs it, such as "find studios near me", and explain why.
- Store only the precision you need. A delivery zone check may only need a postcode area; a moving company needs a full address.
- Do not log full addresses or coordinates in analytics tools or error logs.
- Mention Google Maps Platform in your privacy notice, because loading the map sends the visitor's IP address and requests to Google. Some sites in the EU load maps only after consent or show a static placeholder until the user clicks to load the interactive map.

Google also publishes specific terms for customers in the European Economic Area. Check which terms apply to your billing account so your privacy documentation matches reality.

## Performance and Accessibility

Maps are heavy. Load the Maps JavaScript API only on pages that need it, not in the global layout of your Lovable app. Show a lightweight placeholder or static image first and load the interactive map when it scrolls into view or the user asks for it. That improves page speed for everyone and avoids map loads for visitors who never look at the map.

An address field must also work without the map. Keyboard users and screen reader users should be able to type an address, choose a suggestion with arrow keys and continue. Keep a fallback for manual entry when autocomplete cannot find an address, such as new buildings that do not yet appear in the data.

## Testing Before Launch

- Load your production site and confirm the key works only on your domains: try it from a local HTML file and check that it is rejected.
- Confirm the browser key cannot call APIs you did not enable for it.
- Enter ten addresses and check in the Google Cloud console that requests match expectations for autocomplete sessions.
- Trigger your Edge Function lookups repeatedly and check rate limits and caching.
- Create a new test project and confirm your code does not depend on legacy APIs that cannot be enabled there.

## Common Mistakes in AI-Built Map Features

- Unrestricted API keys, or one key used for browser and server.
- Legacy autocomplete code that fails on new Google Cloud projects.
- No session tokens, so every keystroke is billed separately.
- Requesting all place fields when only the address is needed.
- Map components that re-initialise on every render.
- Prices calculated from distances in the browser.
- No budget alerts or quotas.

## How LaunchStudio Helps

In a Launch Ready project, we split and restrict your Google Maps keys, move server-side lookups into guarded Edge Functions, migrate legacy autocomplete to current APIs, add session tokens, caching, quotas and budget alerts, and check privacy and performance. Your Lovable design stays as it is.

LaunchStudio is powered by Manifera, a software development company with more than 11 years of experience and 160+ projects delivered for clients. Meet the team at Herengracht 420 in Amsterdam, with development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: The Map Key Someone Else Was Using

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Haarlem runs a platform that matches homeowners with local garden maintenance companies, built in Lovable. The sign-up form uses address autocomplete and the search page shows companies on a map. After a few months, the Google Cloud bill is several times higher than expected, while traffic has grown only modestly.

The review finds a single unrestricted key used in the browser and in Edge Functions, autocomplete requests without session tokens, place details requested with all fields, and a map component that reloads whenever filters change. Usage logs also show requests from domains that do not belong to the platform.

The fix splits the key into restricted browser and server keys, moves autocomplete to Places API (New) with session tokens and limited fields, caches geocoding results for company addresses, fixes the map re-initialisation and sets quotas and budget alerts.

**Result:** foreign usage stops, requests per sign-up drop sharply and the monthly bill becomes predictable.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically about one week.

## Frequently Asked Questions

### (Scenario: a key visible in page source) Is it a problem that my Google Maps key is public?

Browser keys are public by design. The protection is restrictions: limit the key to your domains with HTTP referrer restrictions and to the specific APIs it needs. An unrestricted key can be used by anyone, on your bill.

### (Scenario: a new Google Cloud project for production) Why does my autocomplete code not work in a new project?

Your code may use Places API (Legacy). Google's documentation states that as of October 2026 it can no longer be enabled for new projects. Build on Places API (New) instead.

### (Scenario: autocomplete costs rising) How do session tokens reduce Google Maps costs?

A session token groups the autocomplete requests made while typing with the place details request on selection, so they are billed as one session. Use a new token for each address entry.

### (Scenario: maps in a larger platform) How does Manifera build location features for clients?

Manifera's engineers split and restrict keys, keep paid lookups on the server, cache results within the provider's terms and set budgets and quotas. LaunchStudio applies the same approach to Lovable apps.

### (Scenario: EU visitors) Do I need consent to show a Google Map?

Loading the map sends visitor data to Google, so mention it in your privacy notice. Many EU sites load interactive maps only after consent or a click, showing a static placeholder first.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is it a problem that my Google Maps key is public?",
      "acceptedAnswer": { "@type": "Answer", "text": "Browser keys are public by design; restrict them by website and API." }
    },
    {
      "@type": "Question",
      "name": "Why does my autocomplete code not work in a new project?",
      "acceptedAnswer": { "@type": "Answer", "text": "Places API (Legacy) can no longer be enabled for new projects as of October 2026; use Places API (New)." }
    },
    {
      "@type": "Question",
      "name": "How do session tokens reduce Google Maps costs?",
      "acceptedAnswer": { "@type": "Answer", "text": "They group autocomplete requests and the final details request into one billed session." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera build location features for clients?",
      "acceptedAnswer": { "@type": "Answer", "text": "Restricted keys, server-side lookups, caching, budgets and quotas, applied by LaunchStudio to Lovable apps." }
    },
    {
      "@type": "Question",
      "name": "Do I need consent to show a Google Map?",
      "acceptedAnswer": { "@type": "Answer", "text": "Mention it in your privacy notice; many EU sites load maps only after consent or a click." }
    }
  ]
}
</script>
