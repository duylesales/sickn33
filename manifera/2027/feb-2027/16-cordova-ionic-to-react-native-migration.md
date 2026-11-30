---
title: "Cordova and Ionic to React Native Migration: Moving Hybrid Apps to a Modern Native Stack"
keywords: "cordova to react native migration, ionic to react native, hybrid app modernization, capacitor vs react native, react native development company"
buyer_stage: "Consideration"
target_persona: "CTO / Mobile Product Owner"
---

# Cordova and Ionic to React Native Migration: Moving Hybrid Apps to a Modern Native Stack

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Cordova and Ionic to React Native Migration: Moving Hybrid Apps to a Modern Native Stack",
  "description": "A guide to migrating Cordova and Ionic hybrid apps: why hybrid apps age, the three main paths (Capacitor, React Native, Flutter or native), how to assess plugins and web code, reusing business logic, incremental migration with embedded web views, React Native architecture and Expo, offline data, authentication, testing, store release, performance and cost.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-08",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/cordova-ionic-to-react-native-migration"},
  "about": [{"@type": "SoftwareApplication", "name": "React Native"}, {"@type": "SoftwareApplication", "name": "Apache Cordova"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Apache Cordova", "url": "https://cordova.apache.org/"},
    {"@type": "CreativeWork", "name": "Capacitor documentation", "url": "https://capacitorjs.com/docs"},
    {"@type": "CreativeWork", "name": "React Native: Getting started", "url": "https://reactnative.dev/docs/getting-started"},
    {"@type": "CreativeWork", "name": "React Native: New Architecture", "url": "https://reactnative.dev/docs/the-new-architecture/landing-page"},
    {"@type": "CreativeWork", "name": "Expo documentation", "url": "https://docs.expo.dev/"}
  ]
}
</script>

Ten years ago, hybrid apps were a smart shortcut. A web team could wrap its HTML, CSS and JavaScript in Apache Cordova, add a few plugins for the camera and push notifications, style everything with Ionic components and publish to both app stores. Many companies built their first mobile app this way, and many of those apps are still in the stores today: membership apps, booking apps, field apps, customer portals.

Today these apps often show their age. Scrolling feels sluggish on mid-range Android phones, plugins are abandoned by their authors, a new iOS version breaks the file upload, and every store submission requires a developer who still remembers how the build works. Users compare the app with the native-feeling apps on the rest of their phone, and reviews reflect it. This guide explains the options for modernising a Cordova or Ionic app, why React Native is a common destination and how to migrate without disrupting existing users.

## Key Takeaways

- **Hybrid apps age through their plugins and web views**, not only through their code.
- **Three main paths exist**: move to Capacitor and keep the web code, rebuild in React Native, or rebuild in Flutter or native.
- **React Native suits teams with JavaScript and React skills** who want native user interface performance while sharing logic with web applications.
- **Assess plugins first**: they reveal the native features the app depends on and the hidden migration effort.
- **Migrate incrementally where possible**, for example by embedding existing web screens while rebuilding core flows natively.
- **Keep app identifiers and signing keys**, so the new app updates the old one seamlessly.

## Why Hybrid Apps Age

Cordova apps run a web application inside a native web view, with plugins bridging to native capabilities. Over time several problems accumulate:

- **Plugin decay**: community plugins for camera, file access, geolocation, push notifications or barcode scanning stop being maintained, and break with new OS versions.
- **Web view differences**: behaviour varies between iOS and Android web views and between OS versions.
- **Performance limits**: complex lists, animations and gestures feel less smooth than native components.
- **Build fragility**: old build tools, Gradle versions and Xcode settings make store submissions painful.
- **Outdated frameworks**: early Ionic versions were tied to AngularJS, itself long out of support.
- **Store requirements**: target API levels, privacy manifests and permission rules require updates that old setups struggle with.

Apache Cordova still exists as an open-source project, as its website shows, but the ecosystem has shrunk considerably, and many teams have moved to alternatives.

## The Three Main Paths

| Path | What it means | Best when |
| --- | --- | --- |
| Capacitor | Replace Cordova with Capacitor, keep web code, modernise gradually | Web code is reasonably modern, app is content- or form-heavy, budget is limited |
| React Native | Rebuild user interface with native components using React and JavaScript or TypeScript | Team knows React, app needs native feel and performance, logic can be shared with web |
| Flutter or native | Rebuild in Dart with Flutter, or in Swift and Kotlin | Team skills or product requirements favour these, or the app needs a full redesign |

### Capacitor: The Evolutionary Path

Capacitor, maintained by the Ionic team, is a modern native runtime for web apps, as described in its documentation. It supports many Cordova plugins, provides its own plugin API and treats native projects as first-class source files that developers can open in Xcode and Android Studio. Moving from Cordova to Capacitor is often a matter of weeks and can be combined with upgrading the web framework.

Capacitor is a good choice when the app is mainly forms, content and simple interactions, the web code is in a modern framework or can be upgraded, and the team wants to keep one web codebase for both web and mobile. It does not change the fundamental nature of a web view app, so performance-critical or highly interactive experiences may still feel less native.

### React Native: The Native UI Path

React Native renders real native components, driven by JavaScript or TypeScript using React. The React Native documentation describes how components map to native views, and its New Architecture improves performance and interoperability with native code. For teams that already build web applications in React, React Native offers a familiar programming model with native user interface quality.

React Native fits when users expect a native experience, the app has complex lists, gestures, animations or offline behaviour, and business logic can be shared with web applications in TypeScript.

### Flutter or Native

Flutter draws its own user interface with a rendering engine, giving consistent visuals and strong performance, but requires Dart skills and a full rewrite. Native development in Swift and Kotlin gives the best platform integration at the cost of two codebases. Both are valid choices when skills or product needs point that way.

## Step 1: Assess the Existing App

A structured assessment covers:

- **Framework versions**: Cordova version, Ionic version, underlying web framework such as AngularJS, Angular, React or Vue.
- **Plugins**: every plugin, its purpose, maintenance status and the native features it exposes.
- **Screens and flows**: number of screens, complexity and usage, ideally backed by analytics.
- **Business logic**: where it lives, how tightly it is coupled to the user interface and whether it can be reused.
- **Backend integration**: APIs, authentication, push notification services.
- **Offline behaviour**: local storage, synchronisation, conflict handling.
- **Build and release**: signing, build scripts, CI, store accounts.

The plugin list is particularly revealing. Each plugin represents a native capability that must be provided in the new stack, through a React Native library, an Expo module or custom native code.

## Step 2: Decide the Target and Scope

Base the decision on user needs, team skills and budget:

- **If users mostly fill in forms and read content**, and the web code is maintainable, Capacitor may deliver most of the benefit at lower cost.
- **If users complain about speed and feel**, or the app is central to the business, a React Native rebuild usually pays off.
- **If a redesign is planned anyway**, a rebuild avoids carrying old design decisions forward.

Define the scope explicitly: which screens are rebuilt, which are retired and which new capabilities are added. A migration is a chance to remove rarely used features.

## Reusing Business Logic

Not everything must be rewritten. In many hybrid apps, valuable logic sits in services: API clients, validation rules, pricing calculations, data transformations. If these are written in plain JavaScript or TypeScript without browser dependencies, they can often be reused in React Native, sometimes as a shared package used by both web and mobile.

Steps to maximise reuse:

- **Separate logic from views** in the existing code, if not already done.
- **Convert to TypeScript** where helpful, improving safety during migration.
- **Extract shared packages** for API clients, models and validation.
- **Write unit tests** for shared logic, so behaviour is preserved.

User interface code, styling and navigation are usually rewritten, because React Native uses native components rather than HTML and CSS.

## Incremental Migration With Embedded Web Views

A full rebuild with a single cut-over is risky for large apps. An incremental approach can reduce risk:

1. **Start a React Native app** with the same app identifiers, implementing navigation, authentication and the most important screens natively.
2. **Embed existing web screens** for less critical or rarely used functions inside a web view component, temporarily.
3. **Replace embedded screens** with native ones in subsequent releases, prioritised by usage and user feedback.
4. **Retire the web screens** once all important flows are native.

This approach requires careful handling of authentication and navigation between native and embedded screens, but it lets you release improvements sooner and spread the effort.

## React Native Architecture and Tooling

A modern React Native project typically uses:

- **TypeScript** for type safety.
- **Expo**, which provides a managed workflow, development tools, a large set of native modules and build and update services, as described in the Expo documentation. Expo supports custom native code through development builds, so it no longer limits apps that need native extensions.
- **A navigation library** for stacks, tabs and deep links.
- **State and data management**, for example a query library for server state and a lightweight store for local state.
- **Native modules** for capabilities not covered by libraries, written in Swift or Kotlin.
- **Testing tools** for unit, component and end-to-end tests.

Choose a stable, widely used set of libraries rather than the newest options. The goal is an app that can be maintained for years.

## Offline Data and Synchronisation

Many hybrid apps store data locally with web storage, IndexedDB or SQLite plugins. Migrating offline functionality requires:

- **Choosing a local database** for React Native, such as SQLite-based libraries or dedicated sync solutions.
- **Migrating existing on-device data** from the old app's storage during the first launch of the new version, where possible.
- **Reviewing synchronisation logic** and conflict handling.
- **Testing upgrades** from the old app with pending offline data, so users do not lose work.

On-device data migration is technically challenging because the storage formats differ. If migration is not feasible, ensure users can sync all pending data before updating, and communicate clearly.

## Authentication and Security

Authentication flows often need modernisation:

- **Use secure storage** for tokens, such as the iOS Keychain and Android Keystore, instead of web storage.
- **Adopt current OAuth flows** with system browser authentication rather than embedded login web views.
- **Support biometric unlock** where appropriate.
- **Review certificate pinning, jailbreak and root detection** needs, depending on the app's risk profile.
- **Test against mobile security guidance**, such as the OWASP Mobile Application Security Verification Standard.

## Push Notifications and Deep Links

Push notifications must continue to work across the transition. Plan:

- **Notification service integration** in React Native, with the same backend provider or a migration to a new one.
- **Token re-registration** when users update to the new app.
- **Deep links and universal links**, so links in emails and notifications open the right screen.
- **Notification permissions**, which on newer Android versions require explicit user consent.

## Testing and Quality

A rebuilt app needs thorough testing:

- **Unit tests** for shared logic and components.
- **End-to-end tests** for critical journeys on both platforms.
- **Device testing** on a matrix of iOS and Android versions and screen sizes.
- **Accessibility testing** with screen readers and large text.
- **Performance testing** of startup, lists and memory usage.
- **Beta programmes** through store testing tracks with real users.

Compare the new app against the old one feature by feature using a checklist derived from the assessment.

## Store Release Strategy

- **Keep the same bundle identifier and package name**, and sign with the existing keys, so the release is an update.
- **Use phased rollout** to release to a percentage of users first.
- **Monitor crash reporting and reviews** daily after release.
- **Prepare a fallback**, such as the ability to pause the rollout.
- **Update store listings** with new screenshots and descriptions.

## Sharing Code Between Web and Mobile

One of React Native's strongest arguments for companies with a web application is code sharing. A monorepo can hold the web frontend, the mobile app and shared packages for API clients, data models, validation, formatting and even design tokens such as colours and spacing. When the pricing rules or form validation change, they change once and both channels follow. This requires discipline: shared packages must avoid browser-only or mobile-only dependencies, have their own tests and be versioned carefully. Some teams go further with libraries that render React Native components on the web, but for most business apps sharing logic rather than screens gives the best balance between reuse and platform-appropriate user experience.

## Over-the-Air Updates

React Native apps can receive JavaScript updates without a full store release, through over-the-air update services such as those provided by Expo. This is valuable for quick fixes of non-native code, such as a wrong label or a bug in a calculation, and it shortens the time between finding and fixing a problem. Use it carefully: store policies limit what may change through such updates, native code changes still require a store release, and every update should go through the same testing and staged rollout as a normal release. Define who may publish over-the-air updates and log every update, so a quick fix never bypasses quality control.

## Design and User Experience Choices

Moving from a web-styled hybrid app to native components raises design questions. Should the app follow platform conventions, with iOS and Android each looking native, or present one brand-consistent design on both? Most business apps choose a middle path: a consistent brand, but platform-native navigation patterns, date pickers, sheets and gestures, so users feel at home on their device. Involve a designer early to define a component library in React Native, rather than recreating the old web styles screen by screen. A coherent design system speeds up development of the remaining screens and keeps the app consistent as it grows.

## Team Skills and Organisation

Web developers with React experience usually become productive in React Native quickly, but some skills are new: understanding the native build systems, debugging on devices, handling platform permissions and writing occasional native modules. Pair web developers with at least one engineer who knows iOS and Android internals, especially for the first months. Clear ownership of the mobile release process, including signing, store accounts and review responses, avoids the situation many Cordova apps ended up in, where only one person knew how to publish.

## Performance Expectations

Users notice performance first. React Native apps can feel fully native, but only with attention to detail: optimised lists, image caching, avoiding unnecessary re-renders and keeping heavy work off the main thread. Measure startup time and scrolling on representative Android devices, which are often less powerful than developers' phones.

## Cost and Timeline

Effort varies with app size and complexity. Moving from Cordova to Capacitor can take weeks. A React Native rebuild of a medium-sized business app, with authentication, offline data, push notifications and a few dozen screens, typically takes a few months. An assessment provides a reliable estimate and helps decide between paths. Include in the budget the maintenance that follows, because mobile frameworks and store requirements keep evolving.

## Common Mistakes

- Choosing a target framework before assessing plugins and native requirements.
- Rewriting business logic that could be reused.
- Changing app identifiers, forcing users to install a new app.
- Forgetting on-device data migration.
- Storing tokens in insecure storage.
- Big-bang releases without phased rollout.
- Recreating the old web styling in React Native instead of defining a proper component library.
- Leaving release knowledge with a single developer again.

A hybrid app that served users for years has earned a careful successor. Treat the migration as a product decision, measure what users value most and move step by step, and the new app will outlast the old one by a long way.

## How Manifera Modernises Hybrid Apps

Manifera migrates Cordova and Ionic apps to Capacitor, React Native or Flutter, depending on what fits the product and team. We start with an assessment of plugins, logic and usage, reuse business logic where possible and release incrementally with phased rollouts. Our mobile engineers in Ho Chi Minh City build and maintain React Native and Flutter apps for European clients, coordinated from our Amsterdam office at Herengracht 420. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO with an old Ionic app) Should we move to Capacitor or rebuild in React Native?

Choose Capacitor when the app is mostly forms and content and the web code is maintainable. Choose React Native when users expect native performance and feel, or when the app is central to your business and needs a redesign.

### (Scenario: Product owner planning scope) Can we migrate gradually instead of all at once?

Yes. Start a React Native app with core flows rebuilt natively and embed remaining web screens temporarily, replacing them in later releases.

### (Scenario: Developer reviewing code) How much of our existing JavaScript can we reuse?

Business logic such as API clients, models and validation can often be reused, especially if separated from views. User interface code is usually rewritten.

### (Scenario: Support manager) Will users lose their data or need to reinstall?

Not if the app keeps the same identifiers and signing keys and on-device data is migrated or synced before updating. Test upgrades with real data.

### (Scenario: Marketing manager tracking reviews) Will a rebuilt app improve our store ratings?

A faster, more reliable app usually improves ratings over time. CEO Herre Roelevink recommends refreshing store listings and website content at launch, because accurate descriptions and good reviews influence both app store search and AI assistant recommendations.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO with an old Ionic app) Should we move to Capacitor or rebuild in React Native?", "acceptedAnswer": {"@type": "Answer", "text": "Capacitor for form and content apps with maintainable web code; React Native when native performance and feel matter."}},
    {"@type": "Question", "name": "(Scenario: Product owner planning scope) Can we migrate gradually instead of all at once?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, rebuild core flows natively and embed remaining web screens temporarily."}},
    {"@type": "Question", "name": "(Scenario: Developer reviewing code) How much of our existing JavaScript can we reuse?", "acceptedAnswer": {"@type": "Answer", "text": "Business logic often; user interface code is usually rewritten."}},
    {"@type": "Question", "name": "(Scenario: Support manager) Will users lose their data or need to reinstall?", "acceptedAnswer": {"@type": "Answer", "text": "Not if identifiers and keys stay the same and data is migrated or synced."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager tracking reviews) Will a rebuilt app improve our store ratings?", "acceptedAnswer": {"@type": "Answer", "text": "Usually over time, as speed and reliability improve."}}
  ]
}
</script>
