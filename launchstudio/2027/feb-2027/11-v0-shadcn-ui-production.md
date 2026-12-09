---
Title: "v0 and shadcn/ui in Production: Owning, Theming and Maintaining Generated Components"
Keywords: v0 and shadcn/ui in production, shadcn ui production, v0 generated components, shadcn theming css variables, shadcn accessibility radix, LaunchStudio, Manifera
Buyer Stage: Consideration
Target Persona: Technical Solo Founder / Indie Hacker
---

# v0 and shadcn/ui in Production: Owning, Theming and Maintaining Generated Components

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "v0 and shadcn/ui in Production: Owning, Theming and Maintaining Generated Components",
  "description": "What founders need to know about running v0 and shadcn/ui in production: why shadcn components live in your codebase, how to keep generated components consistent, theme with CSS variables, preserve accessibility from Radix primitives, avoid duplicated variants, update components safely and keep a growing interface maintainable.",
  "author": { "@type": "Organization", "name": "LaunchStudio", "url": "https://launchstudio.eu/en/" },
  "publisher": { "@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com" },
  "datePublished": "2027-02-05",
  "inLanguage": "en",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://launchstudio.eu/en/blog/v0-shadcn-ui-production" },
  "citation": [
    { "@type": "CreativeWork", "name": "shadcn/ui Docs", "url": "https://ui.shadcn.com/docs" },
    { "@type": "CreativeWork", "name": "shadcn/ui Docs: Theming", "url": "https://ui.shadcn.com/docs/theming" },
    { "@type": "CreativeWork", "name": "shadcn/ui Docs: CLI", "url": "https://ui.shadcn.com/docs/cli" },
    { "@type": "CreativeWork", "name": "shadcn/ui Docs: components.json", "url": "https://ui.shadcn.com/docs/components-json" },
    { "@type": "CreativeWork", "name": "Radix Primitives: Accessibility", "url": "https://www.radix-ui.com/primitives/docs/overview/accessibility" },
    { "@type": "CreativeWork", "name": "v0 Docs", "url": "https://v0.app/docs" }
  ]
}
</script>

Running v0 and shadcn/ui in production is where many founders' interfaces start to show cracks. v0 produces beautiful screens quickly, built on shadcn/ui components and Tailwind, and the first version of the product looks more polished than most hand-built MVPs. Six months and two hundred prompts later, the same app has four different button styles, three slightly different dialog implementations, colours hard-coded in dozens of places, a dark mode that half works and keyboard navigation broken in the most important form.

This guide explains how shadcn/ui actually works, why that matters for maintenance, and the practices that keep a v0-generated interface consistent, accessible and easy to change as your product grows.

## Key Takeaways

- **shadcn/ui is code you own, not a dependency you update.** Components are copied into your project and become your responsibility.
- **Keep one source of truth** for each component in `components/ui`, and stop v0 from generating near-duplicates.
- **Theme with CSS variables**, not hard-coded Tailwind colours, so brand and dark mode changes happen in one place.
- **Preserve the accessibility** that Radix primitives provide. Generated customisations often break it.
- **Build product-level components** on top of the primitives for repeated patterns.
- **Review and update components deliberately**, using the CLI and diffs, not by regenerating blindly.

## How shadcn/ui Is Different

The shadcn/ui documentation describes it not as a component library you install, but as a way to build your own component library. The CLI copies component source code into your project, typically under `components/ui`, configured by a `components.json` file. You then edit those files directly.

This has big advantages: full control, no version lock-in, easy customisation. It also means there is no `npm update` that fixes bugs or improves accessibility across your app. If v0 or a developer changes your `Button` file, every button changes. If v0 creates a new file with a slightly different button, you now have two.

| Aspect | Traditional component library | shadcn/ui |
| --- | --- | --- |
| Where the code lives | In `node_modules` | In your repository |
| Customisation | Through props and theme config | By editing source |
| Updates | Package upgrade | Manual, per component, with the CLI and diffs |
| Consistency risk | Low | Depends on your discipline |
| Ownership | Library maintainers | You |

## Step 1: Audit What You Have

Before changing anything, take stock. In a typical v0-generated project after months of iteration, an audit finds:

- Several components that duplicate a base component with small changes, such as `PrimaryButton`, `ActionButton` and inline styled buttons.
- Hard-coded colours like `bg-blue-600` and hex values scattered through pages.
- Copies of dialog, dropdown or popover logic built without the Radix-based primitives.
- Unused components added for experiments.
- Different spacing and typography scales on different pages.

List each component in `components/ui`, search the code for where each pattern is used and note duplicates. This list becomes your consolidation plan.

## Step 2: Consolidate to One Source of Truth

For each base component, keep one implementation and express variations as variants. shadcn components commonly use a variants helper so a `Button` can have `variant="destructive"` or `size="sm"` without separate files. Move each duplicate's unique styling into a variant if it is needed, or drop it if it was an accident.

Then replace usages across the app. This is mechanical work that AI tools are actually good at, once you give them a precise instruction: "Replace all ActionButton usages with Button variant='secondary' size='sm'". Review the diff and test key screens visually.

Finally, tell v0 and your coding assistant about the rule in project instructions: "Use components from components/ui. Do not create new base components or style buttons, inputs or dialogs inline."

## Step 3: Theme With CSS Variables

The shadcn/ui theming documentation describes using CSS variables for colours such as background, foreground, primary, secondary, muted, accent, destructive and border, referenced by Tailwind classes. Changing a variable updates every component that uses it, and dark mode is a second set of values.

Generated code often bypasses this with direct colours like `text-gray-500` or `bg-[#1e40af]`. Each one is a place where a brand change or dark mode will not apply.

To fix:

1. Define your brand palette in the CSS variables, for both light and dark modes.
2. Replace hard-coded colours with semantic classes like `text-muted-foreground` and `bg-primary`.
3. Add any missing semantic tokens your product needs, such as `success` or `warning`, rather than using raw colours.
4. Check contrast for text and interactive elements against accessibility guidelines.

## Step 4: Keep Accessibility Intact

Many shadcn components are built on Radix primitives. The Radix accessibility documentation explains that primitives handle keyboard navigation, focus management and ARIA attributes following established patterns. A dialog traps focus and returns it when closed; a dropdown supports arrow keys; a select announces its value to screen readers.

These benefits disappear when generated code:

- Replaces the primitive with a custom `div` that looks the same.
- Removes the trigger element or wraps it in another clickable element.
- Hides labels visually and from screen readers at the same time.
- Disables focus outlines for aesthetic reasons.
- Builds custom comboboxes or date pickers from scratch.

Test critical flows with the keyboard only: sign-up, checkout, main forms and dialogs. Can you reach every control with Tab, operate it with Enter, Space or arrows and see where focus is? Run an automated accessibility checker as well, but do not rely on it alone. With the European Accessibility Act applying to many consumer-facing digital services, accessibility is not only good practice.

## Step 5: Build Product Components on Top

Base components are building blocks. Your product has repeated patterns: a page header with title and actions, a data table with filters, an empty state, a confirmation dialog for destructive actions, a form section. Without product components, v0 regenerates these patterns slightly differently on each page.

Create a small set of product components in a separate folder, such as `components/app`, built from the base components. Then instruct your AI tools to use them. Pages become shorter, consistent and easier to change: improving the empty state once improves it everywhere.

## Forms, Validation and Error Messages

Forms are where inconsistency hurts most, because they are where customers enter data and make mistakes. v0 often generates each form with its own approach: some validate on submit, some on blur, some not at all; error messages appear in different places and styles; required fields are marked differently.

Standardise on one form pattern built from the shadcn form components with a schema library for validation. Each field has a visible label, an optional description, an error message linked to the input for screen readers and a consistent required marker. Validation messages are written in plain language, in the customer's language, and say how to fix the problem rather than just "invalid". Submit buttons show a loading state and are disabled while submitting, so double submissions do not create duplicate records.

Once the pattern exists, new forms are faster to build, and users learn one way of interacting with your product.

## Step 6: Update Components Deliberately

Because shadcn components live in your repository, improvements upstream do not reach you automatically. The shadcn CLI can add components and help you compare with the latest versions. Treat updates like any code change: run the CLI in a branch, review the diff against your customised version, keep your intended changes, test and merge.

Do not regenerate all components at once to "get the latest". That overwrites customisations and can introduce subtle behaviour changes throughout the app. Update components when there is a reason, such as an accessibility fix or a bug you are experiencing.

## Step 7: Performance and Bundle Size

Each Radix primitive and icon library adds JavaScript. v0 projects can accumulate imports for components used on a single page, icons imported from large packages and client-side rendering for content that could be static. In Next.js, keep components that do not need interactivity as server components, mark only interactive parts with `"use client"` and import icons individually. Remove unused components and dependencies during your audit.

## A Worked Example: A Settings Area With Five Dialog Styles

A SaaS settings area generated over several months had five confirmation dialogs, each built differently: two with the shadcn `AlertDialog`, one with a custom modal, one with a browser `confirm()` and one using a `Dialog` without focus trapping. Delete actions in two of them could be triggered by pressing Enter while focus was elsewhere.

The consolidation created one `ConfirmDialog` product component built on `AlertDialog`, with props for title, description, confirm label and a destructive style. All five places were replaced, keyboard behaviour was tested and the browser `confirm()` disappeared. The settings code shrank by several hundred lines.

## Document the System, Briefly

A design system nobody knows about does not stay consistent. You do not need a large documentation site. A single page in your repository, or a simple internal route in the app, listing the base components, their variants, the product components and the colour tokens with examples, is enough. Include short rules: which button variant to use for primary actions, how destructive actions are confirmed, how empty states are written.

Point your AI tools at this page in their project instructions, and point new developers or freelancers at it on their first day. It turns "make it look like the rest" from guesswork into a checklist, and it makes reviewing generated code much faster.

## Working With v0 After the Cleanup

v0 remains valuable for exploring new screens. Use it with your design system in mind: provide your components and tokens as context, ask for layouts using existing components and review generated code before merging. Treat v0 output as a proposal, not as final code. When v0 introduces a new pattern you like, add it deliberately as a product component instead of letting it appear in one page only.

## Common Mistakes With v0 and shadcn/ui

- Treating `components/ui` as untouchable library code and creating copies instead of variants.
- Hard-coded colours that ignore the theme.
- Custom replacements for Radix-based components that lose keyboard and screen reader support.
- Regenerating all components to update, overwriting customisations.
- Making every component a client component in Next.js.

## How LaunchStudio Helps

In a Launch Ready project, we audit your v0 and shadcn interface, consolidate duplicate components into variants, move colours to theme tokens with working dark mode, restore accessibility in key flows, create product components for repeated patterns and add project instructions so your AI tools keep things consistent.

LaunchStudio is backed by Manifera's 120+ engineers, who build and maintain design systems for client platforms. Meet us at Herengracht 420 in Amsterdam; development happens at Manifera's centre on Pho Quang Street in Ho Chi Minh City. Browse [Manifera's web app development services](https://www.manifera.com/services/web-app-develop/) or [plan a 15-minute call](https://launchstudio.eu/en/).

## Real example

### An AI-Native Founder in Action: A Rebrand That Touched 300 Files

Bram Hofstede built a project management tool for architecture firms around Delft and Rotterdam with v0 and Next.js. The product looked sharp, and firms liked it. When Bram secured a larger customer, he decided to rebrand from blue to a deep green and add dark mode, which architects had requested for late evenings. A quick search showed blue colour classes in more than 300 files, and v0's attempts at dark mode left unreadable grey text on dark backgrounds.

LaunchStudio's audit found seven button variants spread across separate files, three different table implementations, hard-coded colours almost everywhere and a project picker built as a custom dropdown that could not be operated with the keyboard. The bundle included several large icon packages because icons were imported in different ways.

The team consolidated buttons, inputs and tables into shadcn base components with variants, introduced semantic colour tokens for light and dark themes, replaced hard-coded colours with tokens and rebuilt the project picker on the Radix-based combobox pattern. Product components for page headers, filter bars and empty states replaced repeated page code. Icons were imported individually and many components became server components.

**Result:** The rebrand became a change to a dozen CSS variables, dark mode works across the app and the main client bundle shrank by about a third. Keyboard users can now complete every core task.

> *"The rebrand I feared would take weeks turned into an afternoon of picking colours, because everything finally uses the same components."*
> - **Bram Hofstede, Founder, Bouwbord (Delft)**

**Cost & Timeline:** €3,900 Launch & Grow project, delivered in 3 weeks, plus €49 per month for hosting, monitoring and updates.

## Frequently Asked Questions

### Do shadcn/ui components update automatically?

No. shadcn/ui copies component source into your project, so you own and maintain it. Update components deliberately with the CLI and review diffs against your customisations.

### How do I stop v0 from creating duplicate components?

Consolidate to one component per pattern with variants, create product components for repeated layouts and add project instructions telling v0 and coding assistants to use existing components.

### Are shadcn/ui components accessible?

Many are built on Radix primitives that handle keyboard and screen reader behaviour. Accessibility is preserved only if generated customisations keep those primitives intact, so test key flows with the keyboard.

### How does Manifera manage design systems in client projects?

Manifera's engineers maintain shared component libraries with tokens, variants, accessibility testing and code review. LaunchStudio brings the same discipline to v0 and shadcn projects.

### Does a consistent design system help SEO?

Indirectly. CEO Herre Roelevink notes that consistent, accessible and lightweight pages load faster and are easier for search engines and AI systems to parse, which supports visibility.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Do shadcn/ui components update automatically?",
      "acceptedAnswer": { "@type": "Answer", "text": "No, the code lives in your project and must be updated deliberately." }
    },
    {
      "@type": "Question",
      "name": "How do I stop v0 from creating duplicate components?",
      "acceptedAnswer": { "@type": "Answer", "text": "Consolidate into variants, add product components and give AI tools clear instructions." }
    },
    {
      "@type": "Question",
      "name": "Are shadcn/ui components accessible?",
      "acceptedAnswer": { "@type": "Answer", "text": "Largely, via Radix primitives, as long as customisations keep them intact." }
    },
    {
      "@type": "Question",
      "name": "How does Manifera manage design systems in client projects?",
      "acceptedAnswer": { "@type": "Answer", "text": "Shared components with tokens, variants, accessibility testing and review." }
    },
    {
      "@type": "Question",
      "name": "Does a consistent design system help SEO?",
      "acceptedAnswer": { "@type": "Answer", "text": "Indirectly, through faster, accessible and well-structured pages." }
    }
  ]
}
</script>