---
Title: "Translating an AI-Built App: i18n for Dutch, English and German Without Rework"
Keywords: translating an ai-built app, i18n react lovable app, multilingual saas dutch german english, hreflang localized versions, react-i18next icu plurals, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: AI-Native Founder (Non-Technical)
---

# Translating an AI-Built App: i18n for Dutch, English and German Without Rework

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Translating an AI-Built App: i18n for Dutch, English and German Without Rework",
  "description": "A practical guide for founders who want their Lovable, Bolt or Cursor app in several languages: extracting hard-coded text, choosing an i18n library, plurals and formal address, dates, numbers and currencies, translating database content, emails and PDFs, URLs and hreflang for SEO, using AI for translation with human review, testing layouts with longer German text and keeping translations complete as the product changes.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-01-23",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/translating-ai-built-app-i18n" },
  "citation": [
    { "@type": "CreativeWork", "name": "react-i18next documentation", "url": "https://react.i18next.com/" },
    { "@type": "CreativeWork", "name": "ICU User Guide: Formatting Messages", "url": "https://unicode-org.github.io/icu/userguide/format_parse/messages/" },
    { "@type": "CreativeWork", "name": "MDN: Intl", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl" },
    { "@type": "CreativeWork", "name": "Google Search Central: Tell Google about localized versions of your page", "url": "https://developers.google.com/search/docs/specialty/international/localized-versions" }
  ]
}
</script>

Your app works in English. Your first customers are Dutch, your next market is Germany, and the obvious request is: "Can we have it in three languages?" With an AI tool, it is tempting to prompt "translate the app into Dutch and German" and watch it rewrite strings across hundreds of components. The result usually looks fine for a day. Then you change a button text and have to change it in three places, plurals read wrong, dates appear in American format and the German version breaks your layout. Translating an AI-built app properly means building internationalisation once, so adding languages becomes routine.

This guide explains the structure that avoids rework, the language-specific details that matter for Dutch, English and German, and how to handle SEO for multilingual pages.

## Key Takeaways

- **Separate text from code first.** All interface text moves into translation files with keys.
- **Use an established i18n library** with plural and formatting support rather than ad-hoc translation objects.
- **Formal or informal address is a product decision** per language: "je" or "u" in Dutch, "du" or "Sie" in German.
- **Format dates, numbers and currencies with locale-aware APIs**, not hand-written strings.
- **Translate more than the interface**: database content, emails, PDFs, error messages and legal texts.
- **Give each language its own URL** and declare alternatives with hreflang if public pages should rank.
- **Use AI for draft translations, people for review**, and track missing keys automatically.

## Why "Translate the App" Prompts Create Rework

When an AI tool translates in place, it often duplicates components or adds conditional text everywhere: `language === 'de' ? 'Termin buchen' : 'Book appointment'`. Every future text change must then be made in several places, and nothing tells you when one language is missing. The better approach is internationalisation (i18n) first, translation second.

## Step 1: Extract All Interface Text

Every visible string becomes a key in a translation file:

- `booking.cta` = "Book appointment" (en), "Afspraak maken" (nl), "Termin buchen" (de).
- `booking.confirmation.title`, `errors.network`, `settings.billing.cancel`, and so on.

AI tools are good at this extraction if you ask for it explicitly and review the result. Include placeholders for dynamic values, such as `"Hello {name}"`, instead of concatenating strings, because word order differs between languages.

## Step 2: Choose an i18n Library

For React apps, react-i18next is widely used and well documented, and other libraries offer similar capabilities. Look for:

- Loading translations per language and per section, so users do not download every language.
- Interpolation of variables.
- Plural rules per language.
- Fallback to a default language when a key is missing.
- Tooling to find missing or unused keys.

The ICU MessageFormat standard, described in the ICU user guide, is a robust way to express plurals and selections inside translation strings, and several libraries support it.

## Step 3: Plurals and Grammar

"You have 1 appointment" and "You have 3 appointments" look simple in English. Other languages have different plural rules, and some have more than two forms. Use the library's plural support rather than `count === 1 ? ... : ...` in code. For Dutch, English and German, two forms suffice for most cases, but writing them through the plural mechanism means you can add a language like Polish later without rewriting code.

Also avoid building sentences from fragments, such as "Your" + "appointment" + "is confirmed". German nouns have genders and cases that change surrounding words. Translate whole sentences.

## Step 4: Formal or Informal

Tone is a brand decision with legal and cultural nuances:

- **Dutch**: "je/jij" feels friendly and is common for consumer apps and startups; "u" is expected in healthcare, finance, government-adjacent and many B2B contexts.
- **German**: "Sie" remains the safe default for most business and healthcare products; "du" fits some consumer and lifestyle brands.
- **English**: no distinction, but tone still varies.

Decide per language and document it in a short style guide for translators and your AI tool. Mixing forms within one language looks careless.

## Step 5: Dates, Numbers and Currency

Use the browser's `Intl` APIs, documented on MDN, for formatting:

| Value | English | Dutch | German |
| --- | --- | --- | --- |
| Date | 23 January 2027 or 1/23/2027 depending on locale | 23 januari 2027 | 23. Januar 2027 |
| Time | 2:30 PM or 14:30 | 14:30 | 14:30 Uhr |
| Number | 1,234.56 | 1.234,56 | 1.234,56 |
| Currency | €1,234.56 | € 1.234,56 | 1.234,56 € |

Do not hard-code formats like `DD/MM/YYYY` or `€` + amount. Choose the locale carefully: British English formats dates differently from American English, which matters for European users.

## Step 6: Translate Database Content

Interface text is only part of what users read. Your database likely contains service names, categories, product descriptions, email templates and help texts. Options:

- **Translation columns** such as `name_nl`, `name_de`, simple for a few fields and languages.
- **A translations table** keyed by entity, field and language, flexible for many languages.
- **JSON fields per language**, convenient but harder to query and validate.

Decide which content is translated by you, by your customers or not at all. For B2B products, customers may need to enter their own content in several languages, which requires admin screens with language tabs.

## Step 7: Emails, PDFs, Notifications and Errors

Transactional emails, invoices, PDF reports, push notifications, SMS messages and validation errors all need translation. Store the user's preferred language and use it for every outgoing message, not the browser language at the moment an email is triggered by a background job. Error messages from your backend should return keys or codes that the frontend translates, rather than English sentences.

## Step 8: Legal Texts

Terms, privacy notices and cookie information in a user's language are often expected and sometimes required for consumers. Machine translation of legal texts without review by a qualified person is risky. Decide which language version prevails if there is a difference, and state it.

## Step 9: URLs and SEO

If public pages should rank in each language, give each language its own URL, for example `/nl/`, `/de/` and `/en/` paths or separate domains. Google's guidance on localized versions explains how to declare alternatives with hreflang annotations, so search engines show the right language to the right users. Avoid switching languages only through cookies or browser detection on the same URL, because crawlers may only ever see one version.

Translate page titles, meta descriptions and structured data too, and make sure each language version has substantial, natural content rather than a thin machine translation.

## Step 10: Language Detection and Switching

Detect the preferred language on first visit from the browser or the URL, let users change it easily with a visible switcher, remember their choice and never force a redirect that traps users or crawlers in one language.

## Using AI for Translation

AI translation is excellent for drafts, especially with context. Give the model your style guide, the formal or informal choice, a glossary of product terms and screenshots or descriptions of where each string appears. Then have a native speaker review, particularly for:

- Product terminology and consistency.
- Legal and payment-related text.
- Short labels where context is ambiguous, such as "Book" (verb or noun).
- Tone in error messages and onboarding.

## Right-to-Left and Future Languages

You may never need Arabic or Hebrew, but designing with logical CSS properties, such as margin-inline-start instead of margin-left, costs nothing now and keeps the door open.

## Layout and Text Length

German text is often noticeably longer than English. Buttons, table headers and navigation items that fit in English overflow in German. Test every screen in the longest language, allow wrapping or flexible widths and avoid fixed-width containers for text. Dutch compound words can also be long; CSS hyphenation can help for long words in narrow columns.

## Addresses, Names and Phone Numbers

Forms built for one country break for others. Dutch addresses use postcode plus house number, often with an addition such as "12A" or "12-3"; German addresses put the house number after the street; Belgian postcodes have four digits. Names may contain prefixes such as "van der" that affect sorting. Phone numbers need country codes. Make address and phone fields flexible, validate per country where it helps, store phone numbers in an international format and sort names according to each language's conventions, for example sorting "van der Berg" under B in Dutch contexts if that is what users expect.

## Time Zones, Holidays and Local Habits

Even within one time zone, local habits differ: public holidays in the Netherlands, Belgium and Germany do not match, and opening hours, school holidays and business days vary by region. If your product schedules things, store holidays per country or region rather than hard-coding one calendar. Small details like the first day of the week in calendars, Monday in most of Europe, also matter for a product to feel local.

## Translating Images and Media

Screenshots, onboarding videos, illustrations with text and marketing images often contain English. Keep text out of images where possible, or maintain localised versions. Alt text for images must be translated too, both for accessibility and for search engines in each language.

## Keeping Translations Complete

Translations decay as the product changes. Prevent it with:

- A check in your build or CI that fails when keys are missing in any language.
- A fallback to the default language, visibly marked in staging, so missing translations are noticed.
- A routine for new features: no release without translations for supported languages.
- Project rules for your AI tool: "Never hard-code user-facing text. Add keys to all language files."

## How LaunchStudio Helps

In a Launch Ready project, we extract all text into translation files, set up an i18n library with plurals and locale-aware formatting, add translatable database content and admin language tabs, translate emails and PDFs, create language-specific URLs with hreflang, draft translations with AI using your glossary and organise review, and add missing-key checks. Your design stays the same, now in three languages.

LaunchStudio is backed by Manifera, a software development company with 11+ years of experience delivering multilingual products for European and Asian markets from offices in Amsterdam at Herengracht 420, Singapore on Tras Street and Ho Chi Minh City on Pho Quang Street. See Manifera's [web app development](https://www.manifera.com/services/web-app-develop/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Dental Booking Platform Across Three Borders

Julia Brandt built an appointment booking platform for dental practices in the border region around Aachen, Maastricht and Eupen in Lovable with Supabase. Patients often live in one country and visit a practice in another, so the platform needed German, Dutch and English, with French planned. After a prompt to "add German and Dutch", the app contained conditional text in more than 140 components, some screens were still only in English and appointment confirmations were always sent in German, because the email job used a default.

Dates appeared in American format for some users, treatment names from the database were English only, and the German version's buttons overflowed on mobile. The public practice pages existed in one language under one URL, so Dutch patients searching for a dentist in Aachen found nothing in Dutch.

LaunchStudio extracted all interface text into translation files with react-i18next and ICU plurals, choosing "Sie" for German and "u" for Dutch after discussing the healthcare context with Julia. Dates, times and prices now use `Intl` formatting per locale. Treatment names and practice descriptions moved to a translations table, with language tabs in the practice admin. Patients choose their language at booking, and every email, reminder and PDF uses it. Public practice pages got language-specific URLs with hreflang annotations and translated titles and descriptions. AI drafted translations from a glossary of dental terms, reviewed by native speakers from two practices. Layouts were adjusted for German, and a CI check now blocks releases with missing keys.

**Result:** Dutch-speaking patients now book at Aachen practices in Dutch, and organic visits to Dutch practice pages started appearing within weeks. Adding French took two days instead of a second rewrite, because only translation files and database content were needed.

> *"My first attempt translated the app into a tangle of if-statements. Now every word lives in one place, every patient gets emails in their own language, and adding French was mostly a translation job."*
> - **Julia Brandt, Founder, Zahntermin Dreiländereck (Aachen)**

**Cost & Timeline:** €2,800 Launch Ready project, completed in 8 working days.

## Frequently Asked Questions

### Can my AI tool translate my app automatically?

It can draft translations quickly, but first ask it to extract text into translation files with an i18n library. In-place translation creates duplicated logic and missing strings. Have native speakers review the drafts.

### Should I use "je" or "u" in Dutch and "du" or "Sie" in German?

It depends on your audience and sector. Informal forms suit many consumer and startup products; formal forms are expected in healthcare, finance and many B2B contexts. Choose deliberately and apply it consistently.

### How do I make multilingual pages rank in search engines?

Give each language its own URL, translate titles, descriptions and content properly and declare language alternatives with hreflang annotations, as Google's guidance describes. Avoid serving different languages on the same URL based only on cookies.

### How does Manifera handle multilingual products?

Manifera's teams, working across the Netherlands, Singapore and Vietnam, build products with i18n from the start: translation files, locale-aware formatting, translatable content and review workflows. LaunchStudio applies this to founders' AI-built apps.

### Does translation help with AI search engines too?

Yes. AI answer engines respond in the user's language and draw on content in that language. CEO Herre Roelevink advises founders entering new markets to publish genuinely localised pages, not thin machine translations, so both search engines and AI assistants can recommend the product to local users.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can my AI tool translate my app automatically?",
      "acceptedAnswer": { "@type": "Answer", "text": "It drafts well, but extract text into an i18n setup first and review translations." }
    },
    {
      "@type": "Question",
      "name": "Should I use \"je\" or \"u\" in Dutch and \"du\" or \"Sie\" in German?",
      "acceptedAnswer": { "@type": "Answer", "text": "Depends on audience and sector; choose deliberately and apply consistently." }
    },
    {
      "@type": "Question",
      "name": "How do I make multilingual pages rank in search engines?",
      "acceptedAnswer": { "@type": "Answer", "text": "Separate URLs per language, real translations and hreflang annotations." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera handle multilingual products?",
      "acceptedAnswer": { "@type": "Answer", "text": "With i18n from the start, locale-aware formatting, translatable content and review workflows." }
    },
    {
      "@type": "Question",
      "name": "Does translation help with AI search engines too?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes; AI assistants draw on content in the user's language." }
    }
  ]
}
</script>
