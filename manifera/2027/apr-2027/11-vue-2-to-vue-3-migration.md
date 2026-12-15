---
title: "Vue 2 to Vue 3 Migration: A Practical Plan for Business-Critical Applications"
keywords: "vue 2 to vue 3 migration, vue 3 upgrade, vue 2 end of life, migration build vue compat, vuex to pinia"
buyer_stage: "Consideration"
target_persona: "CTO / Frontend Lead of a Company With a Vue 2 Application in Production"
---

# Vue 2 to Vue 3 Migration: A Practical Plan for Business-Critical Applications

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Vue 2 to Vue 3 Migration: A Practical Plan for Business-Critical Applications",
  "description": "A practical guide to Vue 2 to Vue 3 migration for business applications: Vue 2 end of life and its consequences, extended support, the breaking changes that matter, the migration build @vue/compat, moving from Vue CLI and webpack to Vite, from Vuex to Pinia, component libraries, the Composition API, testing, rollout strategies and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-06",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/vue-2-to-vue-3-migration"},
  "about": [{"@type": "Thing", "name": "Vue.js"}, {"@type": "Thing", "name": "Frontend migration"}, {"@type": "Thing", "name": "Web application development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Vue 2 Has Reached End of Life", "url": "https://v2.vuejs.org/eol/"},
    {"@type": "CreativeWork", "name": "Vue 3 Migration Guide", "url": "https://v3-migration.vuejs.org/"},
    {"@type": "CreativeWork", "name": "Vue 3 Migration Build", "url": "https://v3-migration.vuejs.org/migration-build.html"},
    {"@type": "CreativeWork", "name": "Vue 3 Breaking Changes", "url": "https://v3-migration.vuejs.org/breaking-changes/"},
    {"@type": "CreativeWork", "name": "Pinia introduction", "url": "https://pinia.vuejs.org/introduction.html"},
    {"@type": "CreativeWork", "name": "What is Vuex?", "url": "https://vuex.vuejs.org/"},
    {"@type": "CreativeWork", "name": "Vite guide", "url": "https://vite.dev/guide/"}
  ]
}
</script>

A Dutch insurance intermediary built its broker portal in Vue 2 in 2018. The application works: brokers request quotes, upload documents and follow their applications. But Vue 2 is no longer maintained, the component library used for forms has stopped releasing updates for Vue 2, the security team flags outdated dependencies in every audit and new frontend developers ask why the project still uses an old setup. The CTO needs a plan that upgrades the portal without stopping feature work for months.

Thousands of business applications are in the same position. Vue 2 was popular for internal tools, portals and SaaS products, and many of those applications are still in production. This guide explains what the end of life means, which changes affect a migration, how to use the official migration tools and how to plan a Vue 2 to Vue 3 migration that is safe for a business-critical application.

## Key Takeaways

- **Vue 2 reached end of life on 31 December 2023**: according to the Vue team it no longer receives new features, updates or fixes, although it remains available from package managers and CDNs.
- **Vue 2.7.16 is the final Vue 2 release** and the recommended starting point, whether you migrate or buy extended support.
- **Vue 3 has been the default version since 7 February 2022**, with better performance, TypeScript support and a Proxy-based reactivity system.
- **The migration build (@vue/compat) lets you run Vue 3 in Vue 2 mode** with runtime warnings, so you can migrate incrementally.
- **Dependencies decide the effort**: component libraries that rely on Vue 2 internals are often the largest blocker.
- **Pinia is now the official state management library**; Vuex 3 and 4 are maintained but unlikely to get new features.
- **Tests are your safety net**: invest in end-to-end tests for critical flows before migrating.

## What Vue 2 End of Life Means

The Vue team states that Vue 2 reached end of life on 31 December 2023 and no longer receives new features, updates or fixes. Existing versions remain available, so applications keep running. The practical consequences are:

- **Security**: vulnerabilities discovered in Vue 2 itself are not fixed by the core team.
- **Ecosystem**: libraries increasingly drop Vue 2 support, so bug fixes and new features in your dependencies are only available for Vue 3.
- **Compliance**: many organisations are not allowed to run unsupported software under contracts, audits or security policies. The Vue team explicitly mentions this situation.
- **Hiring**: new developers learn Vue 3; Vue 2 patterns such as the Options API with mixins and Vuex 3 become less familiar.

For organisations that cannot migrate in time, the Vue team points to commercial extended support from HeroDevs, which provides security patches for Vue 2. That can be a bridge, but it adds cost and does not resolve the ecosystem problem.

## What Changed in Vue 3

The Vue 3 Migration Guide lists the breaking changes. The ones that affect most business applications are:

| Area | Change | Impact |
|---|---|---|
| Global API | new Vue() replaced by createApp; global configuration per application instance | Changes in application bootstrap and plugins |
| v-model | Changed props and events for custom components | Custom form components need updating |
| Events API | $on, $off and $once removed | Event buses must be replaced |
| Filters | Removed | Replace with methods or computed properties |
| $listeners | Merged into $attrs | Wrapper components need review |
| Functional and async components | Changed syntax | Updates where used |
| Render functions | New API | Custom render functions need rewriting |
| v-if and v-for precedence | Changed | Templates combining both need review |
| Transition classes | Renamed | Animation styles need updating |

New features include the Composition API, the script setup syntax for single-file components, Teleport, Fragments and an emits option. Several of these were backported to Vue 2.7, which helps prepare the code base.

## Step 1: Assess the Application

Before planning, collect facts:

- **Size**: number of components, routes and stores.
- **Dependencies**: list every Vue-related dependency and check whether a Vue 3 compatible version exists. Component libraries, form libraries, chart wrappers and date pickers are the usual suspects.
- **Build setup**: Vue CLI, custom webpack or something else.
- **Patterns**: event buses, filters, mixins, custom render functions and direct use of internal APIs.
- **State management**: Vuex version and store structure.
- **Tests**: unit and end-to-end coverage of critical flows.
- **Browser requirements**: the migration build documentation notes that Vue 3 does not support Internet Explorer 11, so any remaining IE11 requirement must be dropped.

The migration build documentation warns that dependencies relying on Vue 2 internal APIs or undocumented behaviour may prevent an upgrade, and specifically mentions component libraries such as Vuetify, Quasar and ElementUI. For each such library, determine whether a Vue 3 version exists and how different it is.

## Step 2: Prepare on Vue 2.7

Upgrading to Vue 2.7.16 first is a low-risk step that pays off. The Vue team calls it the final release and says it improves type alignment with Vue 3. Version 2.7 supports the Composition API and script setup, so new code can already be written in a Vue 3 compatible style. Other preparation steps:

- Replace deprecated slot syntax with the current syntax.
- Remove filters and event bus usage where possible.
- Update dependencies to their latest Vue 2 versions.
- Add or improve end-to-end tests for critical user journeys.
- Fix existing console warnings so new warnings stand out.

## Step 3: Modernise the Build

Vue CLI projects are built on webpack. Many teams move to Vite during or before the migration. Vite is a build tool that offers a fast development server and an optimised production build, and it is the recommended tooling in the Vue 3 ecosystem. The migration build documentation also mentions upgrading vue-loader for custom webpack setups or upgrading Vue CLI, so moving to Vite is not mandatory. Separating the build migration from the framework migration keeps each step understandable: either move to Vite first on Vue 2.7, or upgrade Vue on the existing build and switch to Vite afterwards.

## Step 4: Use the Migration Build

The official migration build, @vue/compat, is a build of Vue 3 that provides configurable Vue 2 compatible behaviour. According to the documentation, it runs in Vue 2 mode by default, most public APIs behave exactly like Vue 2 and usage of changed or deprecated features emits runtime warnings. Compatibility can be switched on or off per component.

The documented workflow is roughly:

1. Update vue to Vue 3, install @vue/compat at the same version and replace vue-template-compiler with @vue/compiler-sfc.
2. Alias vue to @vue/compat in the build configuration.
3. Fix compile-time errors and then work through the runtime warnings, feature by feature.
4. Update dependencies to Vue 3 compatible versions.
5. When all warnings are resolved, remove the migration build and switch to standard Vue 3.

The documentation notes that an application running on the migration build can be shipped to production with a small performance and size overhead. That allows the migration to be delivered in increments instead of a long-running branch.

## State Management: Vuex to Pinia

The Vuex documentation states that Pinia is now the official state management library for Vue, that Pinia can be considered Vuex 5 with a different name and that Vuex 3 and 4 will still be maintained but are unlikely to receive new features. Vuex 4 works with Vue 3, so you do not need to switch immediately. A pragmatic approach:

- Upgrade Vuex 3 to Vuex 4 during the Vue 3 migration to limit changes.
- Introduce Pinia for new features; Vuex and Pinia can be installed in the same project.
- Migrate existing Vuex modules to Pinia stores gradually, starting with simple ones.

Pinia stores are simpler, have better TypeScript support and fit the Composition API naturally.

## Component Libraries: Often the Critical Path

If the application depends on a Vue 2 component library, its Vue 3 version is often a substantial rewrite with different component names, props and styling. Options:

| Option | When it fits |
|---|---|
| Upgrade to the library's Vue 3 version | A Vue 3 version exists and differences are manageable |
| Switch to another library | The old library has no maintained Vue 3 version |
| Build your own components on a headless library | You need full design control or already have a design system |

Wrapping library components in your own components before the migration reduces the number of places that need changes later.

## Router, Internationalisation and Other Ecosystem Libraries

Beyond component libraries, most business applications depend on a handful of ecosystem packages: the router, an internationalisation library, form validation, a data-fetching or HTTP layer, chart wrappers and analytics plugins. Each of these typically has a Vue 3 compatible major version with its own migration notes. Create a simple table with every package, its current version, the Vue 3 compatible version, the size of the API changes and the owner responsible for upgrading it. Packages with no Vue 3 version need a replacement decision early, because they can block the whole migration. Unmaintained small plugins are often easiest to replace with a few lines of your own code.

## Estimating the Effort

Effort depends far more on dependencies and patterns than on the number of components. A rough way to estimate:

- Count occurrences of removed or changed features: filters, event bus calls, $listeners, custom v-model implementations, render functions and functional components.
- Rate each dependency as drop-in upgrade, upgrade with changes, or replacement.
- Estimate the component library separately, because it often dominates the total.
- Add time for test improvements, the build migration and regression testing.

Run a short spike of one or two weeks on the migration build with a representative part of the application. The number and type of warnings and failures from that spike give a much better estimate than any desk analysis.

## Options API or Composition API?

Vue 3 still supports the Options API. Rewriting every component to the Composition API is not required for the migration and would increase risk. A sensible policy is: migrate existing components with minimal changes, write new components with the Composition API and script setup, and refactor existing components when you touch them for functional reasons. Replace mixins with composables over time, because composables make dependencies explicit and are easier to test.

## TypeScript

Vue 3 offers much better TypeScript support. Many teams introduce TypeScript gradually during or after the migration, starting with stores, API clients and shared composables. Strict typing of API responses catches many errors that previously reached production. Do not make full TypeScript adoption a precondition for the migration; it can follow incrementally.

## Testing Strategy

Testing determines how safely you can migrate:

- **End-to-end tests** for critical journeys, such as login, submitting a quote request and uploading documents, catch regressions regardless of internal changes.
- **Component tests** need updating to the Vue 3 version of Vue Test Utils.
- **Visual checks** help catch styling differences from component library upgrades and transition class changes.
- **Manual exploratory testing** by people who know the application.

Run the end-to-end suite on Vue 2.7 first to establish a baseline, then after each migration step.

## Rollout Strategies

| Strategy | Description | When it fits |
|---|---|---|
| In-place incremental | Migration build in production, warnings resolved step by step | Most applications |
| Big-bang branch | Long-running migration branch merged at once | Small applications only |
| Micro-frontend split | New Vue 3 parts alongside old Vue 2 parts | Very large applications with independent areas |
| Rewrite | New application replacing the old one | Only if the old code has deeper problems |

Long-running branches are the classic failure mode: feature work continues on the main branch, conflicts accumulate and the migration never finishes. The migration build exists precisely to avoid this.

## Planning Feature Work During the Migration

The business rarely accepts a feature freeze of several months. Plan the migration in small increments, reserve a fixed share of each sprint for migration work and agree that new features are written in Vue 3 compatible style from day one. Make progress visible, for example by tracking the number of remaining compat warnings and Vue 2-only dependencies.

## Security and Dependency Hygiene After the Migration

Once on Vue 3, keep the application current: automate dependency updates, monitor vulnerability advisories and upgrade minor versions regularly. Staying current in small steps is far cheaper than another large migration a few years later.

## A Worked Example: The Broker Portal

Return to the insurance intermediary. The team first upgrades to Vue 2.7.16, removes the event bus and filters, and adds end-to-end tests for the ten most important broker journeys. Their form component library has a Vue 3 version with different APIs, so the team wraps it in internal components before the switch. Next, they move to the migration build on the existing build setup and ship it to production, then resolve warnings module by module during regular sprints. Vuex is upgraded to version 4, and new features use Pinia. After the last warnings are resolved, the migration build is removed and the build moves to Vite. Feature delivery continues throughout, and the next security audit no longer flags an unsupported framework.

## Common Mistakes

- Starting without an inventory of Vue-dependent libraries.
- Migrating on a long-running branch while feature work continues elsewhere.
- Rewriting every component to the Composition API at the same time.
- Combining build tool, framework, state management and component library changes in one step.
- Migrating without end-to-end tests for critical flows.
- Ignoring console warnings from the migration build.
- Assuming extended support solves the ecosystem problem.

## How Manifera Upgrades Vue Applications

Manifera helps companies migrate Vue 2 applications to Vue 3: assessments, dependency analysis, migration build rollouts, Vite and Pinia adoption, component library replacement, TypeScript introduction and test automation, while feature development continues. Our engineers in Ho Chi Minh City carry out these upgrades, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Is our Vue 2 application unsafe now?

It keeps running, but Vue 2 no longer receives fixes since 31 December 2023 and dependencies are dropping support. Plan a migration or bridge with extended support.

### (Scenario: Frontend lead) Can we migrate step by step?

Yes. Upgrade to Vue 2.7, then use the migration build @vue/compat, which runs Vue 3 with Vue 2 compatible behaviour and warnings.

### (Scenario: Developer) Do we have to switch from Vuex to Pinia immediately?

No. Vuex 4 works with Vue 3. Introduce Pinia for new features and migrate stores gradually.

### (Scenario: Product owner) Will feature work stop during the migration?

It should not. Ship the migration build to production and reserve part of each sprint for migration work.

### (Scenario: Security officer) Is extended support for Vue 2 an alternative?

It can bridge compliance requirements, but it adds cost and does not solve the shrinking ecosystem.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Is our Vue 2 application unsafe now?", "acceptedAnswer": {"@type": "Answer", "text": "Vue 2 gets no fixes since 31 December 2023; plan a migration or bridge with extended support."}},
    {"@type": "Question", "name": "(Scenario: Frontend lead) Can we migrate step by step?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; upgrade to 2.7 and use the migration build @vue/compat."}},
    {"@type": "Question", "name": "(Scenario: Developer) Do we have to switch from Vuex to Pinia immediately?", "acceptedAnswer": {"@type": "Answer", "text": "No; Vuex 4 works with Vue 3, migrate gradually."}},
    {"@type": "Question", "name": "(Scenario: Product owner) Will feature work stop during the migration?", "acceptedAnswer": {"@type": "Answer", "text": "No; ship the migration build and migrate in sprints."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Is extended support for Vue 2 an alternative?", "acceptedAnswer": {"@type": "Answer", "text": "A bridge for compliance, not a solution for the ecosystem."}}
  ]
}
</script>
