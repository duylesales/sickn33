---
Title: "Lovable Xero Integration: Syncing Invoices Without Duplicates or VAT Errors"
Keywords: lovable xero integration, xero api integration saas, xero invoice sync, xero oauth rate limits, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: SaaS Founder Scale-Up
---

# Lovable Xero Integration: Syncing Invoices Without Duplicates or VAT Errors

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Lovable Xero Integration: Syncing Invoices Without Duplicates or VAT Errors",
  "description": "How to connect a Lovable app to Xero safely: OAuth 2.0 connections per organisation, token storage, Xero's API rate limits, mapping contacts, items, tax rates and accounts, preventing duplicate invoices, reconciling payments and designing a sync your accountant can trust.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-03",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/lovable-xero-integration" },
  "citation": [
    { "@type": "CreativeWork", "name": "Xero Developer: OAuth 2.0 overview", "url": "https://developer.xero.com/documentation/guides/oauth2/overview" },
    { "@type": "CreativeWork", "name": "Xero Developer: API rate limits", "url": "https://developer.xero.com/documentation/guides/oauth2/limits" },
    { "@type": "CreativeWork", "name": "Xero Developer: Invoices API", "url": "https://developer.xero.com/documentation/api/accounting/invoices" }
  ]
}
</script>

Your customers pay in your app. Your accountant lives in Xero. Between the two sits a monthly ritual of exporting CSV files, retyping invoices and asking "did this one already go in?" A Lovable Xero integration promises to end that ritual. Built carelessly, it replaces it with something worse: duplicate invoices, wrong VAT codes and a bookkeeper who no longer trusts any number your app sends.

This guide explains how to design the integration so that both sides agree, every time, and what to check before you switch it on for real customers.

## Key Takeaways

- **Agree ownership first:** your app owns orders and subscriptions, Xero owns the ledger and tax returns.
- **Every Xero call runs server-side**, with tokens stored per connected organisation and refreshed before they expire.
- **Respect the rate limits** of 60 calls per minute and 5,000 per day per organisation by queueing and batching.
- **Duplicates are prevented by design**, through sync records, unique references and one trigger per document.
- **Corrections use credit notes**, never edits to sent invoices.
- **Failures must be visible** to you and to each connected business, with a safe retry.

## Start With the Question Your Accountant Will Ask

Before any code, sit down with whoever does your books and agree on three things:

1. **What is the source of truth for each record?** Usually your app owns bookings, orders and subscriptions; Xero owns the ledger, tax returns and bank reconciliation.
2. **Which documents does your app create in Xero?** Sales invoices, credit notes, payments, contacts, or only summaries per day?
3. **When does a document become final?** At order, at payment, at delivery or at month end?

These answers decide the architecture. An integration that pushes every draft order into Xero creates noise; one that only pushes paid, final invoices is calm and auditable.

## How Xero's API Works, in Short

Xero uses OAuth 2.0. A user from the business authorises your app to access their Xero organisation, and your app receives an access token and a refresh token. Xero's developer documentation describes the flow and the scopes you request, such as access to accounting transactions or contacts.

Two details matter for a SaaS product:

- **Connections are per organisation.** If your app serves many businesses, each one connects its own Xero organisation. Your app stores a token set per connected tenant.
- **Tokens expire.** Access tokens are short-lived and must be refreshed with the refresh token. If refresh fails, the connection breaks silently unless you detect it.

If you only need to sync your own company's Xero, the design is simpler, but the same token rules apply.

## Rate Limits Are Not Optional

Xero's documentation lists limits that shape every integration. Per connected organisation, there is a concurrent limit of five calls in progress, a minute limit of 60 calls and a daily limit of 5,000 calls, plus an app-wide minute limit across all tenants. Exceeding them returns HTTP 429 with information about when to retry.

For a small app syncing a few dozen invoices per day this is plenty. It becomes a problem when:

- A first-time sync tries to push two years of history in one go.
- The app checks invoice status by polling Xero for every invoice every few minutes.
- A bug retries failed requests in a tight loop.

Design for the limits from the start: queue work, batch where the API allows, respect retry headers and spread historic imports over time.

## Never Put Xero Calls in the Browser

Lovable makes it easy to call external APIs from the frontend. For Xero, do not. Tokens give access to financial records. Keep them in your database, encrypted at rest, and make every Xero call from a server function or Supabase Edge Function. The browser asks your backend to "sync invoice 1043"; your backend decides whether the user is allowed to and makes the call.

## Mapping: Where Most Errors Come From

An invoice in your app and an invoice in Xero are not the same object. You need explicit mappings.

| Your app | Xero | Common mistake |
| --- | --- | --- |
| Customer | Contact | Creating a new contact for every invoice |
| Product or plan | Item or line description | Free-text lines that make reporting impossible |
| VAT rate | Tax type | Hard-coding 21% and ignoring 9%, 0% or reverse charge |
| Revenue category | Account code | Everything booked to one sales account |
| Payment | Payment against invoice | Marking paid without a linked bank account |
| Refund | Credit note | Deleting or editing the original invoice |

**Contacts.** Match on a stable identifier, not on name. Store the Xero contact ID in your own customer record the first time you create or find a contact, then reuse it. Names change; IDs do not.

**Tax types.** Dutch sales commonly involve the 21% standard rate, the 9% reduced rate for some goods and services, 0% for certain exports and reverse charge for intra-EU B2B services. Xero organisations have their own tax rate configuration, so map your app's VAT categories to the tax types that exist in that organisation, and let your accountant confirm the mapping.

**Account codes.** Agree which revenue account each product type uses. A yoga studio's class passes, workshops and retail sales may belong in different accounts.

## Preventing Duplicate Invoices

Duplicates are the most common complaint, and they have a few predictable causes:

- **Retries after timeouts.** Your function calls Xero, the request succeeds, but the response times out. Your code retries and creates a second invoice.
- **Double triggers.** Both a webhook and a scheduled job push the same invoice.
- **No record of what was synced.** The app cannot tell whether invoice 1043 already exists in Xero.

The defences:

1. **Store a sync record.** For every document, store the Xero ID, the sync status, the last attempt time and any error.
2. **Use your own invoice number as a reference.** Set a unique reference or invoice number in Xero that matches your app, and check for it before creating a new invoice when a previous attempt is uncertain.
3. **Make the sync idempotent.** Running the same sync twice must result in one invoice. Lock the record while syncing.
4. **Use one trigger.** Choose one path, such as "invoice becomes paid in our app", and route every sync through a queue.

## Payments and Reconciliation

If customers pay through Stripe or Mollie, money reaches your bank in payouts that combine many payments minus fees. Your accountant reconciles bank lines against invoices in Xero. Make this easy:

- Record payments in Xero against the right invoices, using a clearing account for the payment provider if your accountant prefers that method.
- Record provider fees as a separate expense, not as a reduction of revenue.
- Keep refunds as credit notes linked to the original invoice.

Agree on the method with your accountant before building. There are several valid approaches; mixing them is what causes trouble.

## Corrections, Credit Notes and Locked Periods

Real invoices change. A customer asks for a different company name, a price was wrong, a booking was cancelled. In bookkeeping, the rule is that sent invoices are not edited or deleted; they are corrected with a credit note and, where needed, a new invoice. Your integration should follow the same rule.

Design these cases explicitly:

- **Cancellation after invoicing**: create a credit note in Xero linked to the original invoice, and record the refund against it.
- **Partial refund**: a credit note for the refunded amount only, with the same tax treatment as the original line.
- **Wrong customer details**: credit the original and issue a new invoice to the corrected contact, rather than changing the contact on a sent invoice.
- **Changes after a period is closed**: accountants often lock periods after filing a VAT return. Xero will then reject changes dated in that period. Your integration must date corrections in the current open period and show a clear error if something tries to change a locked one.

## Multi-Currency and Rounding

If you sell outside the eurozone, decide whether invoices are issued in the customer's currency and whether the Xero organisation has multi-currency enabled. Send amounts exactly as your app calculated them, line by line, and let tax be calculated consistently on one side. Mixing "tax calculated in the app" on some invoices with "tax calculated by Xero" on others leads to one-cent differences that are tedious to trace. Pick one method, document it with your accountant and test invoices with several lines and discounts, which is where rounding differences appear first.

## Handling Failures Visibly

Integrations fail. Tokens expire, someone changes a tax rate in Xero, an account code is archived. The worst outcome is a silent failure discovered at quarter end.

Build three things:

- **A sync status page** in your admin area listing failed documents with the error Xero returned.
- **Alerts** when the connection is lost or failures exceed a threshold.
- **A retry button** that re-queues a fixed document safely.

For multi-tenant apps, show each business its own connection status in settings, with a clear "reconnect Xero" action.

## A Safe Rollout Plan

1. **Use Xero's demo company** for development and test every document type.
2. **Run a shadow period.** Sync to a test organisation or create drafts only for two weeks, and let your accountant compare them with the manual process.
3. **Switch on for new documents only.** Do not backfill history on day one.
4. **Backfill gradually**, if needed, in small batches within rate limits.
5. **Review monthly** with your accountant for the first quarter.

## What About Exact Online and Moneybird?

Many Dutch businesses use Exact Online or Moneybird instead of Xero. The principles in this article apply to all three: explicit mappings, server-side calls, idempotent sync and visible failures. If your customers use different packages, design a small internal interface so your app speaks one language and each accounting connector translates.

## How LaunchStudio Builds Accounting Integrations

We start with a one-hour session with you and, ideally, your accountant to map documents, tax types and accounts. Then we build the connector in your codebase, with token storage, queues, sync records, a status page and tests against Xero's demo company. The work fits into a fixed-price project; the [price calculator](https://launchstudio.eu/#calculator) gives you a first range.

LaunchStudio is powered by Manifera, a software development company with 11+ years of experience integrating business systems for European clients. The team you meet works from Herengracht 420 in Amsterdam; integration engineers sit at Manifera's development centre on Pho Quang Street in Ho Chi Minh City. Learn more about Manifera's [web app development](https://www.manifera.com/services/web-app-develop/) work.

## Real example

### An AI-Native Founder in Action: The Studio Platform That Sent Every Invoice Twice

Saskia Mulder runs a booking and membership platform for independent yoga and pilates studios, built in Lovable with Supabase and Mollie. Each studio connects its own Xero organisation so that class passes and memberships appear as invoices automatically. The first version was generated by Lovable and called Xero from an Edge Function every time a payment webhook arrived.

Within a month, three studios complained. One had duplicate invoices for about 6% of payments. Another saw all workshop income booked to the same account as memberships. A third had a broken connection for nine days without anyone noticing, because the refresh token had expired and errors were only written to the function log.

LaunchStudio redesigned the integration around a sync queue. Each payment now creates a sync record with a unique reference matching the studio's own invoice number, and the worker checks for an existing Xero invoice before creating one after any uncertain attempt. Studios map their own products to account codes and tax types in a settings screen reviewed with Saskia's accountant. Token refresh runs ahead of expiry, connection failures trigger an email to the studio owner and Saskia, and an admin page lists failed documents with Xero's error and a retry button. Mollie fees are recorded separately against a clearing account.

**Result:** Duplicate invoices dropped to zero over the following three months across 38 connected studios. Two studio accountants who had switched the integration off turned it back on.

> *"The integration worked in the demo and failed in real life, and the failures were invisible. Now every studio can see its connection status and nothing gets sent twice."*
> - **Saskia Mulder, Founder, Studioritme (Haarlem)**

**Cost & Timeline:** €3,200 Launch & Grow project, delivered in 12 working days, plus €49 per month for hosting and monitoring of the sync.

## Frequently Asked Questions

### Can Lovable generate a Xero integration on its own?

It can generate a working first version: the OAuth flow, an API call to create an invoice and a settings page. What it rarely adds unprompted are idempotency, rate-limit handling, token refresh monitoring and mappings your accountant agrees with. Those make the difference in production.

### Should each customer connect their own Xero, or do I sync to mine?

If you invoice your customers, sync to your own Xero. If your app helps businesses invoice their customers, each business connects its own Xero organisation and your app stores tokens per tenant.

### How do I avoid hitting Xero's rate limits?

Queue requests, avoid polling, batch where possible, respect the retry information in 429 responses and spread historical imports over days. Xero's documented per-tenant limits are generous for normal daily activity when the design is right.

### What does Manifera's integration experience add for a small SaaS?

Manifera has spent more than a decade connecting business systems for enterprise and mid-sized clients. LaunchStudio applies the same patterns, sync records, clear ownership of data and visible failure handling, at a scale and price that suits founders.

### Does an accounting integration help my SaaS rank or get recommended by AI assistants?

A documented, reliable integration gives you something concrete to describe on an integrations page, and buyers often search for "works with Xero". CEO Herre Roelevink recommends publishing a clear page per integration so search engines and AI answer engines can match your product to those searches accurately.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can Lovable generate a Xero integration on its own?",
      "acceptedAnswer": { "@type": "Answer", "text": "It can create a first version; idempotency, rate limits, token monitoring and agreed mappings need deliberate work." }
    },
    {
      "@type": "Question",
      "name": "Should each customer connect their own Xero, or do I sync to mine?",
      "acceptedAnswer": { "@type": "Answer", "text": "Sync to your own if you invoice customers; let each business connect its own if your app invoices for them." }
    },
    {
      "@type": "Question",
      "name": "How do I avoid hitting Xero's rate limits?",
      "acceptedAnswer": { "@type": "Answer", "text": "Queue, batch, avoid polling, respect retry headers and spread historic imports." }
    },
    {
      "@type": "Question",
      "name": "What does Manifera's integration experience add for a small SaaS?",
      "acceptedAnswer": { "@type": "Answer", "text": "Proven patterns for sync records, data ownership and visible failure handling." }
    },
    {
      "@type": "Question",
      "name": "Does an accounting integration help my SaaS rank or get recommended by AI assistants?",
      "acceptedAnswer": { "@type": "Answer", "text": "A clear integration page helps search engines and AI assistants match your product to 'works with Xero' searches." }
    }
  ]
}
</script>
