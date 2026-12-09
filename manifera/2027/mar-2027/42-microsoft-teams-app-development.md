---
title: "Microsoft Teams App Development: Bringing Business Processes Into the Place People Already Work"
keywords: "microsoft teams app development, teams bot development, adaptive cards, microsoft graph integration, custom teams app"
buyer_stage: "Consideration"
target_persona: "IT Director / Digital Workplace Manager / CTO"
---

# Microsoft Teams App Development: Bringing Business Processes Into the Place People Already Work

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Microsoft Teams App Development: Bringing Business Processes Into the Place People Already Work",
  "description": "A practical guide to Microsoft Teams app development for business processes: why build inside Teams, the building blocks of tabs, bots, message extensions, Adaptive Cards and notifications, single sign-on with Microsoft Entra ID, Microsoft Graph, extending apps across Microsoft 365 and Copilot, architecture, security and governance, publishing and lifecycle, measuring adoption, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-22",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/microsoft-teams-app-development"},
  "about": [{"@type": "Thing", "name": "Microsoft Teams"}, {"@type": "Thing", "name": "Workplace applications"}, {"@type": "Thing", "name": "Microsoft 365 development"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Microsoft Teams platform overview", "url": "https://learn.microsoft.com/en-us/microsoftteams/platform/overview"},
    {"@type": "CreativeWork", "name": "Microsoft Teams: Build tabs", "url": "https://learn.microsoft.com/en-us/microsoftteams/platform/tabs/what-are-tabs"},
    {"@type": "CreativeWork", "name": "Microsoft Teams: Message extensions", "url": "https://learn.microsoft.com/en-us/microsoftteams/platform/messaging-extensions/what-are-messaging-extensions"},
    {"@type": "CreativeWork", "name": "Microsoft Teams: Cards", "url": "https://learn.microsoft.com/en-us/microsoftteams/platform/task-modules-and-cards/what-are-cards"},
    {"@type": "CreativeWork", "name": "Microsoft Teams: Send proactive messages", "url": "https://learn.microsoft.com/en-us/microsoftteams/platform/bots/how-to/conversations/send-proactive-messages"},
    {"@type": "CreativeWork", "name": "Microsoft Teams: Enable SSO for tab apps", "url": "https://learn.microsoft.com/en-us/microsoftteams/platform/tabs/how-to/authentication/tab-sso-overview"},
    {"@type": "CreativeWork", "name": "Microsoft Teams: Distribute your app", "url": "https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/deploy-and-publish/apps-publish-overview"},
    {"@type": "CreativeWork", "name": "Microsoft Teams: Extend Teams apps across Microsoft 365", "url": "https://learn.microsoft.com/en-us/microsoftteams/platform/m365-apps/overview"},
    {"@type": "CreativeWork", "name": "Adaptive Cards", "url": "https://adaptivecards.microsoft.com/"},
    {"@type": "CreativeWork", "name": "Microsoft Graph overview", "url": "https://learn.microsoft.com/en-us/graph/overview"},
    {"@type": "CreativeWork", "name": "Microsoft 365 Copilot extensibility", "url": "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/"}
  ]
}
</script>

A Dutch engineering firm with eight hundred employees runs its approvals through email. Purchase requests, holiday requests, project budget changes and document reviews all arrive as messages with attachments, get forwarded, lost and chased. The firm already uses Microsoft Teams for chat and meetings, and employees spend most of their day there. The digital workplace manager asks a simple question: why make people leave Teams to open five different systems, when the requests could come to them, be approved with one click and be tracked automatically?

Microsoft Teams is no longer only a chat tool. It is a platform on which organisations can build apps that bring business processes into the conversation. This guide explains the building blocks of Teams apps, when custom development makes sense compared with low-code tools, how to design for security and adoption and how to avoid the common mistakes that leave Teams apps unused.

## Key Takeaways

- **Teams apps bring processes to where people already work**, reducing context switching and speeding up approvals and collaboration.
- **The main building blocks are tabs, bots, message extensions, Adaptive Cards and notifications.**
- **Single sign-on with Microsoft Entra ID** gives a seamless, secure experience without separate logins.
- **Microsoft Graph connects apps to Microsoft 365 data**, such as users, calendars, files and Teams itself.
- **Teams apps can extend to Outlook, the Microsoft 365 app and Copilot**, reaching users in more places.
- **Governance matters**: app permissions, admin approval, data handling and lifecycle need clear ownership.
- **Adoption depends on solving real friction**, not on adding another icon to the sidebar.

## Why Build Inside Teams

The argument for Teams apps is about attention and friction. When work requires opening a separate system, logging in, finding the right record and returning to the conversation, many small tasks are postponed or forgotten. Bringing the task into Teams, as a card in a chat, a tab in a channel or a bot that answers questions, removes that friction.

Typical business scenarios include:

- **Approvals**: purchase requests, leave, expenses, contract reviews and budget changes approved from a card.
- **Notifications**: alerts from business systems delivered to the right person or channel with actions attached.
- **Dashboards and tools in channels**: a project status tab in each project channel, a sales pipeline view for the sales team.
- **Self-service bots**: answering HR, IT or policy questions, creating tickets and checking order status.
- **Field and frontline work**: shift swaps, checklists and incident reports from mobile Teams.
- **Meeting apps**: agendas, polls, decisions and follow-ups captured during meetings.

## The Building Blocks

The Teams platform overview describes several ways to extend Teams. Most business apps combine more than one.

| Building block | What it is | Typical use |
| --- | --- | --- |
| Tab | A web page embedded in Teams, in a personal app, channel, chat or meeting | Dashboards, forms, project views, line-of-business screens |
| Bot | A conversational app that users chat with and that can send messages | Self-service questions, guided processes, notifications |
| Message extension | Lets users search or act on external systems from the compose box or a message | Insert a customer record or product card into a chat, create a ticket from a message |
| Adaptive Card | A platform-agnostic, JSON-defined card with text, images, inputs and actions | Approval cards, forms, status updates |
| Proactive message | A message sent by the app without the user asking first | Notifications from business systems, reminders |
| Meeting extension | Apps inside meetings, before, during and after | Agendas, polls, notes, action items |
| Webhooks and connectors | Simple ways to post messages into channels | Basic notifications from other systems |

## Tabs

Tabs are web applications displayed inside Teams. The documentation on tabs explains that they can be personal, appearing as an app for each user, or shared in channels, chats and meetings. Because a tab is a web page, any web technology can be used, and existing web applications can often be surfaced in Teams with modest changes, such as adapting layout, using the Teams JavaScript library for context and theme and enabling single sign-on.

Tabs suit rich interfaces: dashboards, data entry forms, project views and planning tools. A project channel with a tab showing that project's status, budget and risks gives team members context without leaving the conversation.

## Bots and Proactive Messages

Bots are conversational interfaces. Users can ask questions, start processes and receive guidance. Modern bots increasingly combine structured flows with natural language understanding, and some organisations connect them to AI models with retrieval from approved knowledge sources.

Proactive messaging, described in the Teams documentation, allows an app to send messages without the user initiating the conversation, for example to notify a manager that a request awaits approval. Proactive messages are powerful but must be used sparingly: too many notifications and users mute the app. Each notification should be relevant, actionable and sent to the right person.

## Message Extensions

Message extensions let users interact with external systems from the message compose area or from an existing message. A sales representative can search the CRM and insert a customer card into a chat, or a support engineer can turn a message into a ticket in the service management tool. The documentation describes search-based and action-based extensions. These integrations make information shareable in context, which is where conversations about it already happen.

## Adaptive Cards

Adaptive Cards are a format for card-based user interfaces defined in JSON, rendered natively by the host application. In Teams, they are the standard way to present structured information with actions: an approval request with details and Approve and Reject buttons, a form with input fields or a status summary with a link to details.

Adaptive Cards can be refreshed and updated, so that when one approver acts, the card updates for everyone, showing who approved and when. This creates a visible, auditable trail inside the conversation. The Adaptive Cards designer allows building and previewing cards before implementation.

## Single Sign-On and Identity

A good Teams app does not ask users to log in again. The Teams documentation on single sign-on for tabs explains how apps obtain a token for the signed-in user through Microsoft Entra ID, which can be exchanged for access to the app's backend and, with consent, Microsoft Graph. Bots and message extensions have similar mechanisms.

Identity is also the foundation of authorisation. The app knows who the user is, and can apply the same roles and permissions as the underlying business system. For apps that connect to non-Microsoft systems, mapping Entra ID identities to accounts in those systems needs deliberate design.

## Microsoft Graph

Microsoft Graph is the API for Microsoft 365 data and services. Its overview describes access to users, groups, mail, calendars, files in OneDrive and SharePoint, Teams channels and chats and much more. Teams apps use Graph to, for example, look up a user's manager for approval routing, create a channel for a new project, post messages, schedule meetings or store documents.

Graph permissions follow the principle of least privilege. Delegated permissions act on behalf of the signed-in user, while application permissions act as the app itself, often with broad access that requires administrator consent. Requesting only the permissions needed, and explaining why, speeds up approval by IT and security teams.

## Beyond Teams: Microsoft 365 and Copilot

Microsoft has extended the Teams app model so that apps can run in other Microsoft 365 hosts. The documentation on extending Teams apps across Microsoft 365 describes how tabs, message extensions and other capabilities can appear in Outlook and the Microsoft 365 app. This means one investment can reach users in more places.

Microsoft 365 Copilot extensibility allows organisations to make their data and actions available to Copilot through connectors, plugins and agents. A message extension or API that already exposes business data to Teams can, with additional work, let Copilot answer questions or perform actions involving that data, subject to permissions. For organisations investing in Copilot, designing Teams apps with clear APIs and good descriptions prepares them for this next step.

## Designing for Mobile and Frontline Workers

Many employees use Teams mainly on their phones: technicians, warehouse staff, nurses, store employees and managers on the move. A Teams app that works well on a desktop but poorly on a phone misses a large part of its audience. Tabs should be responsive and touch-friendly, with large controls, short forms and minimal typing. Adaptive Cards render on mobile automatically, but long cards with many fields become hard to use on small screens, so keep them focused on the decision at hand and link to a tab for details.

Frontline scenarios bring further considerations. Shared devices may be used by several employees, so sign-out and session handling matter. Connectivity can be unreliable in warehouses, basements and rural locations, which calls for clear feedback when an action has not yet been saved. Camera access enables scanning barcodes or photographing defects directly into a report. Testing with real users in their real environment, rather than only in the office, reveals problems that no design review will catch.

## Accessibility and Language

Teams is used by everyone in the organisation, including employees who rely on screen readers, keyboard navigation or high-contrast themes. Teams provides theme information, including dark and high-contrast modes, that tabs should follow. Adaptive Cards benefit from clear labels and logical order. For international organisations, apps should support the languages employees use, with localised card texts and date formats. These details are easy to add at the start and expensive to retrofit, and they determine whether an app feels like a natural part of Teams or an awkward add-on.

## Custom Development or Low-Code

Not every Teams scenario needs custom code. Microsoft's low-code tools, such as Power Automate for workflows and Power Apps for simple applications, integrate with Teams and handle many approval and notification scenarios well. Custom development makes sense when:

- The process integrates deeply with line-of-business systems that lack ready connectors.
- The user experience must be tailored beyond what low-code components allow.
- Volume, performance or reliability requirements exceed low-code limits.
- The app is a product for customers or many organisations, not only internal use.
- Complex logic, testing and version control are needed for long-term maintainability.

Many organisations combine both: low-code for simple internal flows, custom apps for core processes and customer-facing scenarios.

## Architecture

A typical custom Teams app consists of:

- **A Teams app package** with a manifest describing capabilities, permissions and icons.
- **A web front end** for tabs, often a single-page or server-rendered web application.
- **A bot service** registered with Azure Bot Service, handling conversations and card actions.
- **A backend API** that implements business logic and connects to line-of-business systems.
- **Identity configuration** in Microsoft Entra ID for single sign-on and Graph permissions.
- **Storage** for app state, conversation references for proactive messages and audit logs.
- **Monitoring** for errors, performance and usage.

Microsoft provides development tools that scaffold projects, configure identity and deploy to Azure, which shortens the initial setup. Hosting outside Azure is also possible, as long as the endpoints are reachable and secure.

## Security, Privacy and Governance

Teams apps handle business data in a collaboration environment, which raises specific questions:

- **Permissions**: request minimal Graph and Teams permissions and document them.
- **Data residency**: know where the app's backend stores data, especially for European organisations.
- **Information exposure**: cards posted in channels are visible to all members; do not post sensitive data where it does not belong.
- **Admin control**: Teams administrators control which apps are allowed, for whom, and can require approval for custom apps.
- **Audit**: log approvals and actions in the backend, not only in chat history.
- **Lifecycle**: assign an owner for each app, with processes for updates, credential rotation and retirement.

Involving IT security and the Microsoft 365 administrators early prevents delays at deployment. A short security description of the app, listing its permissions, data flows, storage locations and owners, answers most of their questions in one document and can be reused for audits.

## Publishing and Distribution

The Teams documentation on distributing apps describes several routes: uploading a custom app for testing, publishing to the organisation's app catalogue for internal apps, and publishing to the Microsoft Teams Store for apps offered to other organisations, which requires validation against Microsoft's requirements. Internal apps can be pinned for specific groups through admin policies, ensuring that the people who need them see them.

## Measuring Adoption and Value

An app that nobody uses delivers no value. Define success measures before building: approval lead time, number of requests handled in Teams, reduction in email volume, user satisfaction or time saved per process. Teams admin reports show basic usage, and the app's own telemetry can show completion rates and drop-offs. Gather feedback from users early with a pilot group, and iterate. Communication and short training, such as a one-minute video in the relevant channel, make a significant difference. Review the measures again three months after launch to decide what to improve, extend or retire.

## A Worked Example: Approvals Without Email

Return to the engineering firm. The team builds a Teams app for four approval types. Requests start from a personal tab with forms that read the employee's details through single sign-on and Microsoft Graph. The backend determines the approver from the organisation structure and the request type, and sends an Adaptive Card through a proactive message. Approvers act directly from the card; the card updates for all participants, and the backend records the decision with a timestamp in an audit log and writes the result to the ERP or HR system. A message extension lets project managers insert the status of a budget change into a project channel conversation. Graph permissions are limited to reading user profiles and organisation structure. After a pilot with one department and some adjustments to card layouts, the app rolls out company-wide. Average approval time drops from several days to under one day, and the inbox of department heads becomes noticeably quieter.

## Common Mistakes

- Building a Teams app for a process nobody finds painful.
- Embedding an existing web application in a tab without adapting it to Teams.
- Asking users to log in separately instead of using single sign-on.
- Requesting broad application permissions in Microsoft Graph without justification.
- Sending too many notifications, so users mute the app.
- Posting sensitive data in channel cards visible to many people.
- No owner or lifecycle plan for the app after launch.
- Ignoring low-code options for simple flows, or forcing complex processes into them.
- Skipping a pilot and rolling out to the whole organisation at once.
- Designing only for desktop while many users work on phones.
- Ignoring Teams themes, so tabs are unreadable in dark or high-contrast mode.

## How Manifera Builds Teams Apps

Manifera builds Microsoft Teams and Microsoft 365 apps that bring business processes into the flow of work: approval apps with Adaptive Cards, tabs for line-of-business tools, bots and message extensions connected to ERP, CRM and HR systems, single sign-on with Microsoft Entra ID and Microsoft Graph integration, and preparation for Copilot extensibility. We work with your Microsoft 365 administrators and security team from the start. Our engineers in Ho Chi Minh City design, build and maintain these apps, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: IT director) Should we build a custom Teams app or use Power Automate?

Use Power Automate for simple internal flows with standard connectors. Build a custom app when deep integration, tailored user experience, scale or long-term maintainability require it.

### (Scenario: Digital workplace manager) Can users approve requests directly in a chat?

Yes. Adaptive Cards with actions let approvers act from the chat, and the card updates to show the decision to everyone involved.

### (Scenario: Security officer) What access does a Teams app need to our Microsoft 365 data?

Only what it requests through Microsoft Graph permissions, which administrators approve. Apps should follow least privilege and document each permission.

### (Scenario: CTO) Can our Teams app also work in Outlook and Copilot?

Many Teams app capabilities can extend to Outlook and the Microsoft 365 app, and APIs and message extensions can be adapted for Copilot extensibility.

### (Scenario: Marketing manager) Can a Teams app help us reach business customers?

Yes, if offered in the Teams Store to other organisations. CEO Herre Roelevink notes that a clear public product page describing your app's capabilities also helps buyers, search engines and AI assistants find and recommend it.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: IT director) Should we build a custom Teams app or use Power Automate?", "acceptedAnswer": {"@type": "Answer", "text": "Low-code for simple flows; custom apps for deep integration, tailored UX and scale."}},
    {"@type": "Question", "name": "(Scenario: Digital workplace manager) Can users approve requests directly in a chat?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, with Adaptive Cards that update after the decision."}},
    {"@type": "Question", "name": "(Scenario: Security officer) What access does a Teams app need to our Microsoft 365 data?", "acceptedAnswer": {"@type": "Answer", "text": "Only approved Graph permissions, following least privilege."}},
    {"@type": "Question", "name": "(Scenario: CTO) Can our Teams app also work in Outlook and Copilot?", "acceptedAnswer": {"@type": "Answer", "text": "Often yes; capabilities extend across Microsoft 365 and can be adapted for Copilot."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Can a Teams app help us reach business customers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, through the Teams Store and clear public product information."}}
  ]
}
</script>
