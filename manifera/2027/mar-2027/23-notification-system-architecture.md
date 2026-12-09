---
title: "Notification System Architecture: Designing Multi-Channel Notifications for Email, Push, SMS and In-App"
keywords: "notification system architecture, multi-channel notification service, push notification backend, in-app notification design, notification preferences system"
buyer_stage: "Consideration"
target_persona: "Software Architect / Product Manager"
---

# Notification System Architecture: Designing Multi-Channel Notifications for Email, Push, SMS and In-App

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Notification System Architecture: Designing Multi-Channel Notifications for Email, Push, SMS and In-App",
  "description": "An architecture guide to multi-channel notification systems: notification types, a central notification service, event ingestion with publish-subscribe, routing and channel selection, user preferences and consent, templates and localisation, mobile push via FCM and APNs, Web Push, SMS, in-app inboxes and real-time delivery, batching and digests, rate limits and quiet hours, reliability with queues and idempotency, tracking, privacy, build versus buy, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-12",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/notification-system-architecture"},
  "about": [{"@type": "Thing", "name": "Notification system"}, {"@type": "Thing", "name": "Push notifications"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Firebase Cloud Messaging", "url": "https://firebase.google.com/docs/cloud-messaging"},
    {"@type": "CreativeWork", "name": "Apple Developer: User Notifications", "url": "https://developer.apple.com/documentation/usernotifications"},
    {"@type": "CreativeWork", "name": "W3C Push API", "url": "https://www.w3.org/TR/push-api/"},
    {"@type": "CreativeWork", "name": "RFC 8030: Generic Event Delivery Using HTTP Push", "url": "https://www.rfc-editor.org/rfc/rfc8030"},
    {"@type": "CreativeWork", "name": "RFC 8292: VAPID for Web Push", "url": "https://www.rfc-editor.org/rfc/rfc8292"},
    {"@type": "CreativeWork", "name": "MDN: Notifications API", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API"},
    {"@type": "CreativeWork", "name": "MDN: Server-sent events", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events"},
    {"@type": "CreativeWork", "name": "Azure Architecture Center: Publisher-Subscriber pattern", "url": "https://learn.microsoft.com/en-us/azure/architecture/patterns/publisher-subscriber"},
    {"@type": "CreativeWork", "name": "Novu documentation", "url": "https://docs.novu.co/"},
    {"@type": "CreativeWork", "name": "GDPR Article 5", "url": "https://gdpr-info.eu/art-5-gdpr/"}
  ]
}
</script>

The product started with a single email: "Your order has shipped." Then came a push notification for the mobile app, an SMS for delivery windows, an in-app bell icon, a weekly digest, Slack alerts for business customers and reminder emails for abandoned carts. Each was added by a different team, directly in the code of the feature that triggered it. Now users complain about receiving the same message three times, some cannot turn off notifications they do not want, the marketing team cannot change texts without a release and nobody knows how many messages a single user receives per day.

Notifications are how software reaches people outside the moment they are using it. Done well, they bring users back at the right time with the right information. Done badly, they become noise that users mute, unsubscribe from or report as spam, and the channel loses its value. Behind good notifications is an architecture that centralises routing, preferences, templates and delivery. This guide explains how to design such a notification system, covering email, mobile push, Web Push, SMS and in-app messages.

## Key Takeaways

- **Centralise notifications in a dedicated service** instead of scattering sending logic across features.
- **Separate events from notifications**: features publish business events, the notification service decides who is told what, where and when.
- **Make preferences first-class**, per notification category and channel, with consent for marketing messages.
- **Use the right channel for each message**, with fallbacks and deduplication across channels.
- **Respect attention**: batching, digests, rate limits and quiet hours.
- **Build for reliability** with queues, idempotency, retries and delivery tracking.

## Types of Notifications

| Type | Examples | Characteristics |
| --- | --- | --- |
| Security and account | Login codes, password changes, new device sign-ins | Critical, immediate, cannot be disabled |
| Transactional | Order confirmations, payment receipts, booking changes | Expected, user-initiated, high importance |
| Activity | Comments, mentions, task assignments, approvals | Collaborative, can be frequent, benefit from batching |
| Alerts | Threshold breaches, failed jobs, stock warnings | Time-sensitive, often for operational users |
| Reminders | Appointments, renewals, unfinished actions | Scheduled, should be cancelled when no longer relevant |
| Marketing | Promotions, newsletters, product announcements | Requires consent, easy opt-out, lower priority |

The category determines default channels, whether users can opt out, priority and retention.

## Core Architecture

A notification system typically consists of these components:

1. **Event ingestion.** Business services publish events, such as order shipped or comment added, to a message broker using the publish-subscribe pattern described in the Azure Architecture Center. Producers do not know about channels or templates.
2. **Notification rules.** The notification service subscribes to events and maps them to notification types, determining recipients, for example the order's customer or all watchers of a task.
3. **Preference and consent check.** For each recipient, the service checks preferences per category and channel, consent for marketing, quiet hours and suppression lists.
4. **Channel routing.** It selects channels: in-app always, push if the user has a registered device and has opted in, email as fallback or for records, SMS only for specific urgent types.
5. **Rendering.** Templates per notification type, channel and language are rendered with event data.
6. **Delivery.** Channel-specific workers send through providers: email service providers, push services, SMS gateways and the in-app store.
7. **Tracking.** Delivery, open and click events are recorded; failures update device tokens and suppression lists.

Queues between stages make the system resilient to provider outages and spikes, and allow separate scaling per channel.

## Preferences and Consent

Users must be able to control what they receive. A preference model usually has categories, such as account and security, orders, activity, reminders and marketing, crossed with channels such as email, push, SMS and in-app. Some combinations are locked, for example security alerts by email, and some are opt-in, for example marketing.

Design considerations:

- **Sensible defaults** that avoid overwhelming new users.
- **A preference centre** in the app and reachable from every email via a link.
- **Granular but understandable categories**; ten clear categories are better than fifty obscure toggles.
- **Consent records** for marketing messages, with time, source and wording, because marketing generally requires consent or another valid legal basis.
- **Organisation-level settings** in B2B products, where admins can set defaults for their users.
- **Immediate effect**: a change in preferences must apply to messages already queued.

Under the GDPR, data minimisation and purpose limitation from Article 5 apply: collect phone numbers only when SMS is needed and use device tokens only for notifications.

## Mobile Push Notifications

Mobile push is delivered through platform services. Firebase Cloud Messaging delivers messages to Android devices and can also be used for iOS and web, while Apple Push Notification service delivers notifications to Apple devices, with the User Notifications framework handling permission requests and display on iOS.

Key engineering points:

- **Device token management.** Apps register tokens with your backend after the user grants permission. Tokens change and expire; remove tokens that the push service reports as invalid.
- **Multiple devices per user.** Send to all active devices or the most recent one, depending on the notification type.
- **Permission timing.** Ask for permission when the value is clear, for example after a user books an appointment, rather than at first launch.
- **Payload design.** Keep payloads small, avoid sensitive data in the visible text and use deep links to open the right screen.
- **Notification channels and categories** on Android and iOS let users control types at the operating system level; align them with your preference categories.
- **Silent or data messages** to update app content in the background, used sparingly because platforms restrict them.

## Web Push

Browsers support push notifications through the W3C Push API and the Notifications API, using service workers. The protocol is based on RFC 8030, and VAPID, defined in RFC 8292, lets application servers identify themselves to push services. Web Push suits web applications where users want alerts without installing an app, such as dashboards or collaboration tools. Browsers increasingly require a user gesture before requesting permission, which aligns with good practice: ask only when users understand why.

## SMS

SMS is expensive and intrusive, but reaches people without a smartphone app and works for urgent messages such as delivery windows, appointment reminders and one-time codes. Use SMS sparingly, verify phone numbers, handle opt-out keywords and delivery reports from your SMS gateway and consider costs per country. For authentication codes, consider stronger alternatives such as passkeys or authenticator apps, because SMS can be intercepted or redirected through SIM swapping.

## In-App Notifications and Real-Time Delivery

An in-app inbox, often shown behind a bell icon, stores notifications for users to review later. It needs:

- **A persistent store** of notifications per user, with read and unread status, actions and expiry.
- **Real-time updates** when the user is online, using server-sent events or WebSockets, so new notifications appear without refreshing. Server-sent events, documented on MDN, are a simple fit for one-way updates.
- **Unread counters** that are fast to compute.
- **Actions** such as approve, reply or view, linked to deep links in the application.
- **Cross-channel synchronisation**: if a user reads a message in the app, related push notifications can be cleared and email reminders cancelled.

## Batching, Digests and Rate Limits

Attention is limited. Techniques to reduce noise:

- **Batching**: combine multiple events of the same type within a short window, for example "5 new comments on your document".
- **Digests**: daily or weekly summaries for activity notifications, configurable by the user.
- **Rate limits** per user and channel, such as a maximum number of push notifications per day for non-critical types.
- **Quiet hours** based on the user's time zone, holding non-urgent notifications until morning.
- **Cancellation**: reminders are cancelled when the underlying action is completed, for example a payment reminder after payment.
- **Deduplication** across channels so a user does not receive identical messages by email, push and SMS at the same moment.

## Templates and Localisation

Store templates per notification type, channel and language. Each channel has its own constraints: push titles and bodies are short, SMS has length limits per message segment, email allows rich layouts and in-app messages need concise text with actions. A template system with variables, previews and versioning lets product and content teams change texts without code changes, while developers own the data passed to templates.

## Reliability and Idempotency

Notifications must be delivered once, not zero or three times. Practices:

- **Idempotency keys** derived from event identifiers and notification type, so retried events do not create duplicates.
- **Retries with backoff** for provider failures, with dead letter queues for persistent errors.
- **Expiry** for time-sensitive notifications, such as a login code or a "your driver is arriving" message.
- **Ordering** where it matters, for example a cancellation after a confirmation.
- **Fallback channels** for critical notifications, such as email when push fails.

## Tracking and Analytics

Track per notification: created, suppressed by preferences, sent, delivered, opened or clicked and failed, by channel and type. These metrics show which notifications users value and which they ignore or disable. A rising opt-out rate for a category is a strong signal to reduce frequency or improve relevance. Respect privacy rules for tracking pixels and links in emails and consent requirements where applicable.

## Build Versus Buy

Notification infrastructure products and open source platforms such as Novu provide workflows, preference management, templates and provider integrations. They can accelerate delivery, especially for in-app inboxes and multi-channel workflows. Building your own makes sense when notifications are deeply tied to domain logic, when data must stay within specific infrastructure or when scale and cost require it. A common middle path is to build the event and rules layer in-house and use providers for channel delivery.

## A Worked Example: A Field Service Platform Calms Its Notifications

A field service platform sends notifications to customers, technicians and dispatchers. Before the redesign, each feature sent its own emails and SMS. The team introduces a notification service subscribed to domain events such as appointment booked, technician en route and job completed. Customers get an appointment confirmation by email, a reminder by push or SMS the day before, and a technician en route message only through the most effective channel, with no duplicates. Technicians receive job assignments by push with deep links and an in-app inbox; dispatchers get alerts in the web dashboard through server-sent events. Preferences are managed in a preference centre, quiet hours hold non-urgent messages, and reminders are cancelled automatically when an appointment is rescheduled. Support calls about confusing or duplicate messages fall noticeably, and the share of customers opting out of reminders decreases.

## Data Model for a Notification Service

A clear data model keeps the service understandable as it grows. Typical entities are:

| Entity | Purpose |
| --- | --- |
| Notification type | Defines category, default channels, priority, whether users can opt out, expiry and templates |
| Recipient | User or contact with locale, time zone, channels and verified addresses |
| Device | Push tokens per device and platform, with last seen time and status |
| Preference | Opt-in or opt-out per recipient, category and channel, with timestamps |
| Consent record | Evidence of marketing consent with source and wording |
| Notification | One logical message for one recipient, linked to the originating event |
| Delivery attempt | One attempt on one channel, with provider identifier, status and error |
| Inbox item | The in-app representation, with read status and actions |

Separating the logical notification from delivery attempts makes deduplication, fallbacks and reporting straightforward: one notification can have an in-app item, a push attempt that failed and an email attempt that succeeded, and all of them trace back to the same event.

## B2B Specifics: Teams, Roles and Integrations

Business software adds complications that consumer apps rarely face.

**Role-based recipients.** Many notifications go to a role rather than a named person: the finance contact receives invoice notices, the approver of a purchase order receives approval requests. Resolve recipients at send time from current role assignments, so that changes in responsibility take effect immediately.

**Escalation.** If nobody acts on an approval request or critical alert within a defined time, escalate to a deputy or manager. Escalation chains should be configurable per organisation.

**Workspace channels.** Business users often prefer alerts in collaboration tools such as Slack or Microsoft Teams. Treat these as additional channels with their own templates, delivered through the platforms' APIs or incoming webhooks, and give organisation admins control over which events are posted where.

**Webhooks for customers.** Some customers want machine-readable events in their own systems instead of human notifications. Offer outbound webhooks with signatures, retries and a delivery log, as a sibling of the notification service that subscribes to the same events.

**Admin defaults and policies.** Organisation administrators may need to enforce certain notifications, such as security alerts, or set default digests for all users in their organisation.

## Testing Notifications

Notification bugs are visible and embarrassing: wrong names, wrong languages, duplicates or messages at three in the morning. A testing approach that works:

- **Unit tests for rules**: given an event and recipient preferences, which notifications and channels should be produced.
- **Template tests** that render every template in every language with realistic sample data, including long names and missing optional fields.
- **Contract tests** for event schemas between producing services and the notification service.
- **Sandbox providers** for email, push and SMS in test environments, so nothing reaches real users.
- **End-to-end tests** for critical flows such as password reset and appointment reminders.
- **Time-based tests** for quiet hours, digests and reminders, using controllable clocks rather than waiting.

## Scaling Considerations

Notification volume is spiky. A single event, such as a schedule change affecting thousands of users or a marketing announcement, can create a burst of messages. Fan-out should happen in the notification service with batched processing, rather than in the producing service. Channel workers should respect provider rate limits and scale independently. Large broadcasts should be throttled and prioritised below transactional traffic so that password resets are never delayed by a campaign. Store inbox items efficiently, archiving or deleting old items according to a retention period, because inbox tables grow quickly.

## Common Mistakes

- Sending notifications directly from feature code, without central rules or preferences.
- One preference toggle for everything, leading users to disable all notifications.
- Asking for push permission on first app launch.
- No deduplication across channels.
- Ignoring invalid device tokens and bounces.
- No expiry for time-sensitive messages.
- Measuring sent volumes rather than engagement and opt-outs.
- Resolving role-based recipients at event time instead of send time, so messages reach people who changed roles.
- Letting marketing broadcasts compete with transactional traffic for the same workers.
- Testing only in English, so translated templates break in production.

## Getting Started

Teams rarely build a full notification platform in one go. A pragmatic sequence is to start by inventorying every notification the product sends today, with its trigger, channel, audience and owner. Next, introduce the central service for one high-value category, such as order or appointment notifications, with preferences and in-app delivery. Then migrate the remaining notifications category by category, removing sending code from feature services as you go, and add digests, quiet hours and analytics once the foundation is stable. Each step reduces noise for users and complexity for developers, and the inventory itself often reveals duplicate or forgotten messages that can simply be switched off.

## How Manifera Builds Notification Systems

Manifera designs and builds notification systems for web and mobile products: event-driven notification services, preference centres, templates and localisation, integrations with email providers, push services and SMS gateways, in-app inboxes with real-time updates, batching and analytics. Our engineers in Ho Chi Minh City build these systems alongside your product team, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Software architect) Should each microservice send its own notifications?

No. Services should publish events, and a central notification service should handle rules, preferences, templates and delivery.

### (Scenario: Product manager) How many notification categories should we offer?

Enough for users to control what matters, typically a handful of clear categories per product, with locked categories for security and essential transactional messages.

### (Scenario: Mobile developer) When should the app ask for push permission?

When the value is clear to the user, for example after an action that benefits from updates, not at first launch.

### (Scenario: CTO) Should we build or buy notification infrastructure?

Consider platforms for speed, especially for in-app inboxes and workflows; build where domain coupling, data location or scale demand it.

### (Scenario: Marketing manager) Can marketing use the same notification system?

Yes, with consent management and separate categories. CEO Herre Roelevink notes that relevant, well-timed messages strengthen customer relationships and the brand reputation that search engines and AI assistants reflect.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Software architect) Should each microservice send its own notifications?", "acceptedAnswer": {"@type": "Answer", "text": "No, publish events and centralise notification logic."}},
    {"@type": "Question", "name": "(Scenario: Product manager) How many notification categories should we offer?", "acceptedAnswer": {"@type": "Answer", "text": "A handful of clear categories, with locked categories for essential messages."}},
    {"@type": "Question", "name": "(Scenario: Mobile developer) When should the app ask for push permission?", "acceptedAnswer": {"@type": "Answer", "text": "When the value is clear, not at first launch."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we build or buy notification infrastructure?", "acceptedAnswer": {"@type": "Answer", "text": "Platforms for speed; build where domain coupling, data location or scale demand it."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Can marketing use the same notification system?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with consent management and separate categories."}}
  ]
}
</script>
