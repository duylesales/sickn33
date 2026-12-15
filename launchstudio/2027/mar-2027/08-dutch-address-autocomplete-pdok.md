---
Title: "Dutch Address Autocomplete With PDOK: Postcode and House Number Lookup for Lovable Apps"
Keywords: dutch address autocomplete, pdok locatieserver api, postcode huisnummer lookup, bag address data, address validation netherlands, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Dutch Address Autocomplete With PDOK: Postcode and House Number Lookup for Lovable Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Dutch Address Autocomplete With PDOK: Postcode and House Number Lookup for Lovable Apps",
  "description": "How to build Dutch address autocomplete in a Lovable app with the free PDOK Locatieserver: the postcode and house number pattern, the Suggest and Lookup APIs, handling additions and new buildings, storing BAG identifiers, privacy considerations and when a paid address service is worth it.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-03-04",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/dutch-address-autocomplete-pdok" },
  "citation": [
    { "@type": "CreativeWork", "name": "PDOK: Locatieserver", "url": "https://www.pdok.nl/introductie/-/article/pdok-locatieserver-1" },
    { "@type": "CreativeWork", "name": "PDOK Locatieserver API v3.1", "url": "https://api.pdok.nl/bzk/locatieserver/search/v3_1/ui/" },
    { "@type": "CreativeWork", "name": "PDOK Locatieserver Wiki (GitHub)", "url": "https://github.com/PDOK/locatieserver/wiki" },
    { "@type": "CreativeWork", "name": "Kadaster: Basisregistratie Adressen en Gebouwen (BAG)", "url": "https://www.kadaster.nl/zakelijk/registraties/basisregistraties/bag" },
    { "@type": "CreativeWork", "name": "Google Maps Platform: API Security Best Practices", "url": "https://developers.google.com/maps/api-security-best-practices" }
  ]
}
</script>

Dutch address autocomplete is one of those details that makes a product feel local. Dutch users are used to typing a postcode and house number and watching the street and city fill in by themselves. Webshops, delivery services, home care platforms, installers and municipalities all use this pattern, and customers notice when it is missing: they type the full address by hand, make typos, and your parcels or technicians end up at the wrong door.

When founders ask an AI builder for address autocomplete, the result is usually a Google Places widget. That works, but for addresses in the Netherlands there is a free and authoritative alternative built on government data: the PDOK Locatieserver. This guide explains how to use it well in a Lovable and Supabase app, and when a paid service is still the better choice.

## Key Takeaways

- **PDOK Locatieserver is free and open.** PDOK describes it as an open, free geocoding service that searches data from Dutch government registers, including addresses from the BAG.
- **Postcode plus house number is the Dutch pattern.** Ask for those two fields first, then fill in street and city automatically.
- **Use Suggest, then Lookup.** The Suggest API returns candidates while the user types; the Lookup API returns full details for the chosen one.
- **Handle house number additions** such as "A", "bis" or "2-hoog" explicitly; they matter for delivery.
- **Store the BAG identifier and coordinates**, not just the formatted text, so you can match and validate later.
- **Always allow manual entry** for new buildings and edge cases.

## Why PDOK and the BAG

The Basisregistratie Adressen en Gebouwen (BAG), maintained by Kadaster with data supplied by municipalities, is the official register of addresses and buildings in the Netherlands. Every legal address has a record with an identifier, postcode, house number, possible addition, street, town and location.

PDOK, the Dutch government's platform for public geodata, offers the Locatieserver on top of these registers. According to PDOK, it is a free search service available to everyone, searching BAG data such as addresses, streets and towns as well as cadastral parcels and other government data.

For founders, that means three advantages over a general-purpose global service: the data comes from the authoritative source, there is no per-request bill, and you get identifiers that other Dutch government and business systems also understand. The trade-offs are that it only covers the Netherlands, it offers no service level agreement for your business, and you need to design the user experience yourself.

## How the Locatieserver APIs Work

PDOK describes the Suggest and Lookup APIs as a two-stage rocket:

| API | Purpose | When to call |
| --- | --- | --- |
| Suggest | Returns a short list of matching candidates for a partial query, with IDs and display names | While the user types, after a short pause |
| Lookup | Returns full details for one candidate ID, including address parts and coordinates | Once, when the user picks a candidate |
| Free | Classic geocoding of a full search string in one call | Batch imports, server-side validation of complete addresses |

Queries can be restricted by type, so an address field only returns addresses and not parcels, roads or water boards. The API documentation, available through the PDOK API interface and the Locatieserver wiki on GitHub, lists the filter and field options. Requesting only the fields you need keeps responses small and fast.

## The Postcode and House Number Pattern

The most familiar Dutch form asks for postcode and house number first:

1. **Postcode field.** Accept "1017BZ", "1017 BZ" and lowercase input; normalise to four digits plus two uppercase letters.
2. **House number field.** Digits only.
3. **Addition field.** Optional, for letters and suffixes such as "A", "bis", "1" or "huis". Many forms forget this field, which leads to deliveries to the wrong flat.
4. **Lookup.** As soon as postcode and house number are complete, query the Locatieserver for addresses matching that combination.
5. **Result.** If there is exactly one match, fill in street and city and show them read-only with an "edit" option. If there are several, for example different additions in an apartment block, show them as choices.

This pattern works well because a Dutch postcode plus house number identifies an address almost uniquely. It is faster than typing a street name and avoids spelling variants.

For a single free-text search box, which suits search pages and maps more than checkout forms, use the Suggest API with an address type filter as the user types, then call Lookup on selection.

## Building It in a Lovable App

The Locatieserver is a public API without keys, so you can technically call it from the browser. That is acceptable for suggestions, but there are reasons to route some calls through a Supabase Edge Function:

- **Validation you can trust.** If an address affects prices, delivery zones or eligibility, the server should verify it, because the browser can be manipulated.
- **Caching and resilience.** A small server-side cache of postcode lookups reduces load and keeps your form working if the service responds slowly.
- **Consistent formatting.** One function can normalise addresses the same way everywhere in your app.

A practical split: the browser calls Suggest directly for responsiveness, and the server repeats a Lookup on the chosen ID when the form is submitted, storing the verified result. Debounce requests by a few hundred milliseconds and wait until the postcode is complete before querying.

## What to Store

Do not store only the text the user sees. Store structured fields:

- Postcode, house number, addition, street, town, municipality.
- The BAG address identifier (nummeraanduiding) returned by the service.
- Coordinates, if your product uses distance or map features.
- A flag for whether the address was verified via PDOK or entered manually.
- The date of verification.

Structured storage makes later tasks simple: grouping customers by municipality, calculating travel distances for technicians, detecting duplicate customers at the same address, or exporting to a carrier that wants separate street and house number fields. The verification flag lets you review manually entered addresses before they cause problems.

## Edge Cases That Break Address Forms

Real addresses are messier than demos:

- **New construction.** Newly built homes may not yet appear in the data when the first residents order. Allow manual entry with a short explanation and flag it.
- **Additions and suffixes.** "12A", "12-1", "12 bis" and "12 huis" are all different. Show the options the register returns rather than letting users guess the format.
- **Postbus addresses.** PO boxes are valid for post but not for deliveries or home visits. Decide whether your product accepts them.
- **Business parks and large complexes.** Several companies may share one address with different internal units. Offer a separate field for company or department.
- **Belgian and German customers.** PDOK covers only the Netherlands. If you serve Belgium or Germany, add a country selector and a different lookup, or manual entry, for other countries.
- **Recently renamed streets or merged municipalities.** Re-verify stored addresses periodically if your business depends on them, for example for service areas.

## Using Coordinates: Service Areas, Distances and Routes

Once addresses come back from PDOK with coordinates, a lot of features become simple and reliable. Many Dutch service businesses only work in a region: a cleaning company in the Randstad, an installer within 40 kilometres of Zwolle, a meal delivery service in a few postcode areas. Instead of a long list of accepted cities, define the service area once and check each verified address against it on the server.

There are two common approaches. The simplest is a list of postcode areas, the four digits of the postcode, that you serve. It is easy for non-technical staff to maintain and matches how Dutch businesses already think about regions. The more precise approach is a polygon drawn on a map, stored in Postgres, with a point-in-polygon check using the PostGIS extension, which Supabase supports. Polygons follow rivers, motorways and municipal borders that postcode areas ignore.

For travel costs or technician planning, compute distances on the server from stored coordinates. A straight-line distance is often enough for a first price estimate; route-based travel times need a routing service, which usually has its own costs and terms. Store the result with the booking so a later change in pricing rules does not silently alter old quotes.

Keep these calculations in one Edge Function or database function. When the business changes its area or prices, there is one place to update, and every form, checkout and admin screen gives the same answer.

## Privacy Considerations

Addresses are personal data. Using a public API does not change your obligations.

- Only ask for an address when you need it, and explain why at the field.
- Do not send addresses to analytics or error tracking tools.
- If you call the Locatieserver from the browser, the visitor's IP address and the postcode they typed reach the service. Mention address lookup in your privacy notice.
- Protect stored addresses with row level security so customers only see their own, and staff only see what their role requires.

## When a Paid Service Makes Sense

PDOK is an excellent default for Dutch addresses, but some situations justify a commercial address service:

- You need a contractual uptime guarantee for a checkout that handles high volumes.
- You serve several countries and want one consistent API.
- You need extra data such as building type, surface area or energy label bundled with the address, which some providers combine from multiple sources.
- You want official delivery validation from a postal operator.

Many founders start with PDOK and add a paid fallback later if needed. Design your code so the lookup provider is behind one function, which makes switching or adding a fallback a small change.

## Accessibility and Usability

Address forms are used by everyone, so build them carefully:

- Use proper labels and autocomplete attributes such as `postal-code` so browsers can fill in saved addresses.
- Make suggestion lists usable with the keyboard and announce results to screen readers.
- Do not block submission when autocomplete fails; offer manual entry.
- Show clear errors such as "We could not find this postcode and house number. Please check or enter the address manually."

## Testing Before Launch

- Enter postcodes with and without spaces and in lowercase.
- Test an apartment complex with many additions and confirm all options appear.
- Test a newly built address and the manual fallback.
- Simulate a slow or failing lookup and check that the form remains usable.
- Submit a manipulated address from the browser and confirm the server verification catches it.

## Common Mistakes in AI-Built Address Forms

- Using a global map widget with per-request costs when users only need Dutch addresses.
- No field for house number additions.
- Storing only one free-text address string.
- Trusting browser-side validation for prices and delivery zones.
- No manual fallback for new buildings.
- Sending addresses to analytics tools.

## How LaunchStudio Helps

In a Launch Ready project, we replace fragile address fields with a postcode and house number lookup on PDOK, add server-side verification, structured storage and a manual fallback, and connect addresses to delivery zones or pricing where your product needs it. Your Lovable design stays recognisable.

Behind LaunchStudio is Manifera's team of 120+ engineers, with a European office at Herengracht 420 in Amsterdam and development at Manifera's centre on Pho Quang Street in Ho Chi Minh City. See [Manifera's custom software development](https://www.manifera.com/services/custom-software-development/) or [plan a 15-minute call with LaunchStudio](https://launchstudio.eu/en/).

## Example Scenario

### An AI-Native Founder in Action: Technicians at the Wrong Front Door

*Illustrative scenario: a composite of issues LaunchStudio commonly finds in projects like this, not a specific client.*

A founder in Amersfoort runs a platform where homeowners book heat pump maintenance, built with Lovable. Customers type their full address into a single text field. Technicians regularly arrive at the wrong flat in apartment blocks, and route planning fails because street names are spelled in several ways.

The review finds free-text addresses with no structure, no addition field and no verification, while travel costs are calculated in the browser from whatever the customer typed.

The fix introduces postcode, house number and addition fields with PDOK lookup, a server-side Lookup on submit that stores BAG identifiers and coordinates, a manual fallback flagged for review and travel cost calculation moved to an Edge Function.

**Result:** technicians receive structured, verified addresses with the correct addition, and route planning works on coordinates rather than text.

**Cost & Timeline:** within the Launch Ready range (from €800 to €3,500, fixed price), typically under a week.

## Frequently Asked Questions

### (Scenario: a Dutch checkout form) Is the PDOK Locatieserver really free to use?

PDOK describes the Locatieserver as an open and free geocoding service available to everyone, based on government registers such as the BAG. It has no per-request billing, but it also offers no commercial service level agreement for your business.

### (Scenario: apartment buildings) How do I handle house number additions?

Add a separate addition field and, after postcode and house number are entered, show the additions the register returns as choices. Store the addition separately so carriers and technicians receive it.

### (Scenario: new homes in a growing neighbourhood) What if an address is not found?

Newly built addresses may not yet be in the data. Allow manual entry with a clear message, flag the address as unverified and review or re-verify it later.

### (Scenario: an app serving Dutch customers) How does Manifera handle address data in client systems?

Manifera's engineers store addresses in structured fields with official identifiers, verify them on the server and keep the lookup provider replaceable. LaunchStudio applies the same approach to Lovable apps.

### (Scenario: customers in Belgium too) Does PDOK work for Belgian addresses?

No, PDOK covers Dutch government data. For Belgium or other countries, add a country selector and use another lookup service or manual entry for those addresses.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Is the PDOK Locatieserver really free to use?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes, PDOK describes it as open and free, based on registers like the BAG, without a commercial SLA." }
    },
    {
      "@type": "Question",
      "name": "How do I handle house number additions?",
      "acceptedAnswer": { "@type": "Answer", "text": "Use a separate addition field and offer the additions the register returns as choices." }
    },
    {
      "@type": "Question",
      "name": "What if an address is not found?",
      "acceptedAnswer": { "@type": "Answer", "text": "Allow manual entry, flag it as unverified and re-verify later." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle address data in client systems?",
      "acceptedAnswer": { "@type": "Answer", "text": "Structured fields with official identifiers, server-side verification and a replaceable provider, applied by LaunchStudio." }
    },
    {
      "@type": "Question",
      "name": "Does PDOK work for Belgian addresses?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, it covers the Netherlands; use another service or manual entry for other countries." }
    }
  ]
}
</script>
