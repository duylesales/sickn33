---
title: "Real-Time Collaborative Editing: How CRDTs Let Users Work on the Same Data Together"
keywords: "real-time collaborative editing, crdt, conflict-free replicated data types, yjs, automerge, local-first software"
buyer_stage: "Consideration"
target_persona: "CTO / Product Lead of a SaaS Company Adding Multi-User Collaboration"
---

# Real-Time Collaborative Editing: How CRDTs Let Users Work on the Same Data Together

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Real-Time Collaborative Editing: How CRDTs Let Users Work on the Same Data Together",
  "description": "A practical guide to real-time collaborative editing with CRDTs: why concurrent edits are hard, strong consistency versus optimistic replication, what conflict-free replicated data types do, central-server approaches versus CRDTs, Yjs and Automerge, editor bindings, presence, offline support, persistence, permissions, history, scaling and when collaboration is worth building.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-04-09",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/real-time-collaborative-editing-crdt"},
  "about": [{"@type": "Thing", "name": "Collaborative editing"}, {"@type": "Thing", "name": "CRDT"}, {"@type": "Thing", "name": "Local-first software"}],
  "citation": [
    {"@type": "CreativeWork", "name": "About CRDTs", "url": "https://crdt.tech/"},
    {"@type": "CreativeWork", "name": "Yjs documentation", "url": "https://docs.yjs.dev/"},
    {"@type": "CreativeWork", "name": "Automerge", "url": "https://automerge.org/"}
  ]
}
</script>

A Dutch software company builds a planning tool for construction projects. Project managers, site supervisors and subcontractors all edit the same schedules, checklists and notes. Today, the last person to save wins: a supervisor updates a task on a tablet in a basement without connectivity, a project manager changes the same schedule at the office, and when the tablet syncs one set of changes silently disappears. Customers ask for "Google Docs-style" collaboration: see each other's changes live, work offline and never lose edits. The product team has heard that CRDTs are the modern answer and wants to understand what that means.

Real-time collaboration has become an expectation in business software, from documents and whiteboards to planning tools, forms and design applications. This guide explains the core problem, how conflict-free replicated data types (CRDTs) solve it, the main open source libraries and what it takes to build collaboration into a product.

## Key Takeaways

- **Concurrent edits on different devices create conflicts** that last-write-wins handles by silently discarding work.
- **CRDTs merge concurrent changes automatically** into a consistent state, without special conflict resolution code, according to crdt.tech.
- **CRDTs support decentralised and offline operation**: they do not assume a single server, unlike the server-based algorithms behind many well-known collaborative tools.
- **Yjs and Automerge are the best-known open source CRDT libraries**, with bindings for popular editors and frameworks.
- **The library is only part of the solution**: persistence, permissions, presence, history, scaling and data modelling need design.
- **Not every feature needs real-time collaboration**; target the parts of the product where simultaneous editing actually happens.
- **Converged data is not always correct data**: business rules still need validation on top of automatic merges.

## Why Concurrent Editing Is Hard

When two people edit the same data at the same time on different devices, each device holds its own copy. The crdt.tech site, maintained by researchers in the field, describes two ways systems deal with this:

- **Strongly consistent replication**: replicas coordinate before applying changes, enabling strong consistency such as serializable transactions. This coordination costs performance, and a replica that is disconnected, such as a mobile device without connectivity, cannot make changes.
- **Optimistic replication**: users modify any replica independently, even offline, which maximises performance and availability but leads to conflicts when users modify the same data concurrently. Those conflicts must be resolved when replicas communicate.

Most business applications use a simple form of optimistic replication without proper conflict resolution: last write wins. That works when conflicts are rare and the loss of an edit is acceptable. It fails for collaborative products where conflicts are normal.

## What CRDTs Do

Conflict-free replicated data types are data structures designed for optimistic replication. Crdt.tech explains that CRDTs ensure that, no matter what modifications are made on different replicas, the data can always be merged into a consistent state, automatically and without special conflict resolution code or user intervention. An important characteristic is that they support decentralised operation: they do not assume a single server and can work peer-to-peer.

In practice, a CRDT library gives you data types, such as maps, lists and text, that behave like normal data structures but record changes in a way that lets any two copies merge deterministically. When two users edit different parts, both edits survive. When they edit the same part, the library applies a deterministic rule so every device ends up with the same result.

## CRDTs Versus Server-Based Collaboration

Crdt.tech notes that CRDTs differ from the algorithms used by tools such as Google Docs, Trello and Figma, which require all communication between users to flow through a server. Server-based approaches, such as operational transformation, rely on a central authority to order and transform operations.

| Aspect | Server-based approach | CRDT approach |
|---|---|---|
| Source of truth | Central server orders operations | Every replica can merge independently |
| Offline editing | Limited or complex | Natural; changes merge on reconnect |
| Peer-to-peer | Not supported | Possible |
| Server role | Essential for conflict resolution | Relay, persistence and access control |
| Implementation | Mature in large products, complex to build | Available as libraries |

For product teams, the practical advantage of CRDT libraries is that the hard algorithmic work is packaged, and offline support comes almost for free.

## Yjs

Yjs describes itself as a high-performance CRDT for building collaborative applications that sync automatically. It exposes its CRDT model as shared types, similar to common types such as Map and Array, which can be manipulated concurrently, fire events on changes and merge automatically without conflicts. Key points from its documentation:

- **Editor support**: bindings for ProseMirror, Tiptap, Monaco, Quill, CodeMirror and Remirror.
- **Network agnostic**: as long as all changes eventually arrive, documents sync, and the order in which updates are applied does not matter.
- **No central source of truth needed**, which, according to Yjs, enables backend designs based on distributed systems ideas.
- **Ecosystem**: connection providers, database providers, awareness and presence, and offline support. Several providers offer Yjs as a hosted service.

Yjs is widely used for collaborative text and rich-text editing in web applications.

## Automerge

Automerge presents itself as a library for building collaborative applications with local-first principles. Its site highlights:

- **Consistent merging** of overlapping edits that prevents data loss, with tools to control the outcome.
- **Offline support**: changes queue up offline and sync on reconnect, with all users converging on the same result.
- **Full history**: Automerge remembers every change and keeps the document history locally, enabling branching and experimentation.
- **Compactness**: support for millions of changes in a document using a compressed columnar format.
- **Languages**: built for JavaScript and Rust, with ports or bindings for Swift, Python, C, Java and more.
- **Network flexibility**: peer-to-peer, client-server or even files, and Automerge Repo provides a sync server out of the box.

Automerge is often chosen for structured, JSON-like application data and local-first applications where history and offline operation matter.

## Choosing Between Libraries

| Consideration | Yjs | Automerge |
|---|---|---|
| Typical strength | Collaborative text and rich-text editors in the browser | Structured documents, local-first apps, history |
| Editor bindings | Many popular editors | Plugins for ProseMirror, CodeMirror and others |
| Languages | JavaScript first, with ports | JavaScript and Rust, bindings for several languages |
| Server | Providers or your own backend | Automerge Repo sync server or your own backend |

Prototype the specific feature with both if unsure. Performance characteristics, document sizes and the fit with your editor and data model matter more than general comparisons.

## Modelling Your Data for Collaboration

CRDTs merge at the level of the data structure you choose. Modelling decisions determine the user experience:

- **Granularity**: a schedule stored as one big value means concurrent edits conflict; a schedule stored as a list of tasks with fields means edits to different tasks merge cleanly.
- **Text versus values**: use text types for free text where character-level merging makes sense, and simple values for fields like dates or statuses.
- **Ordering**: use list types for ordered items, so concurrent inserts keep a sensible order.
- **Identifiers**: use stable IDs for entities rather than positions.

## Presence and Awareness

Collaboration feels real when users see each other: cursors, selections, avatars on the document and indicators of who is editing what. Yjs documents "awareness and presence" as part of its ecosystem. Presence data is ephemeral and should not be stored in the document itself. Good presence design reduces conflicts socially: people avoid editing the same paragraph when they see someone else working on it.

## Offline Support

Offline editing is a natural fit for CRDTs: local changes are stored on the device and merged when connectivity returns. For the construction planning tool, this is exactly what site supervisors need. Practical considerations:

- Persist local state on the device, for example in browser storage or a mobile database.
- Show users clearly whether they are online and whether changes have synced.
- Handle long offline periods: large accumulated changes should still merge efficiently.
- Decide what happens when permissions change while a user is offline.

## Persistence and the Server

Even without a central conflict-resolution authority, most products need a server: to relay updates between users, store documents durably, enforce access control, run integrations and index content for search. Common designs store the CRDT document state in a database or object storage, keep a snapshot plus incremental updates, and periodically compact the update log. Also store a plain representation, such as JSON, for search, reporting and integrations that do not understand the CRDT format.

## Permissions and Validation

CRDTs merge whatever changes arrive. Business software, however, has rules: a subcontractor may edit their own tasks but not the budget, a closed checklist may not be changed and a date may not be before the project start. Because merges happen automatically, enforce rules in two places:

- **Before accepting updates on the server**: check that the user may change the affected parts of the document.
- **After merging**: validate the resulting state against business rules and flag or correct violations.

Converged data is consistent across replicas, but it is not automatically valid for the business. Plan this layer explicitly.

## History, Undo and Audit

Users expect undo, and businesses often need an audit trail. Undo in a collaborative context should usually undo the user's own changes, not everyone's. Automerge keeps full history; Yjs includes an UndoManager in its API for managing undo and redo. For audit requirements, also record who made which change and when in a form your compliance processes can use, which may mean storing additional metadata alongside the CRDT updates.

## Scaling

Most collaborative sessions involve a few users per document, which is easy to handle. Challenges appear with many documents, many concurrent connections and large documents. Yjs notes that scaling shared editing backends is not trivial and mentions approaches based on distributed systems architecture. Plan for horizontal scaling of relay servers, routing all users of a document to the same server or using a shared pub/sub layer, and monitor document sizes and connection counts.

## Integration With the Rest of the Product

Collaborative documents rarely live in isolation. Tasks in a schedule trigger notifications, appear in reports and sync with ERP systems. Define how changes in collaborative documents flow to the rest of the system, for example through server-side observers that translate document changes into domain events, and how external changes, such as an ERP update, are written into documents without conflicting with users.

## Migrating Existing Data Into Collaborative Documents

Products that add collaboration rarely start from scratch. Existing records, such as schedules stored in relational tables, must be converted into collaborative documents, or the collaborative layer must sit alongside the existing data. Two common approaches:

- **Document as source of truth**: convert existing records into CRDT documents and derive relational data from them for reporting and integration. This gives the cleanest collaboration but requires a careful one-time migration.
- **Relational data as source of truth with collaborative sessions**: load a document from the database when a session starts, collaborate in real time and write changes back as transactions. This fits products where only a few screens are collaborative, but the write-back logic must handle concurrent sessions and offline changes carefully.

Choose deliberately, because switching later is costly.

## Testing Collaborative Features

Collaborative features fail in ways ordinary features do not. Include in your test strategy:

- Automated tests that apply the same set of concurrent changes in different orders and assert that all replicas converge to the same state.
- Simulations of offline periods with many accumulated changes on several devices.
- Tests for permission enforcement when a user without rights sends updates.
- Performance tests with large documents and long histories.
- Manual sessions with several testers editing the same document while network conditions vary.

Network simulation tools that introduce latency and disconnections reveal problems long before customers do.

## Security and Privacy

Collaborative data passes through relays and is stored on devices. Encrypt connections, authenticate every connection to a document, enforce authorisation on the server and consider how local copies on lost devices are protected. When documents contain personal data, include local replicas in your GDPR assessment, including how deletion requests reach offline copies.

## When Collaboration Is Worth Building

Real-time collaboration adds complexity. It is worth it when users genuinely edit the same data simultaneously or offline, when lost edits cause real business harm, or when collaboration is a key differentiator. For features where users rarely overlap, simpler approaches such as optimistic locking with clear conflict messages are often sufficient. Many products combine both: CRDT-based collaboration for documents and planning boards, conventional transactions for financial and administrative data.

## A Worked Example: Construction Schedules

Return to the construction planning tool. The team models schedules as lists of tasks with stable IDs, each with fields for dates, status and assignee, and notes as collaborative rich text. A CRDT library handles merging, local persistence on tablets enables offline work in basements, and a relay server stores documents and enforces permissions per role. After each merge, server-side validation checks rules such as dates within the project period and flags violations to the project manager. Presence indicators show who is editing which part of the schedule. Supervisors now work offline all day, their changes merge on reconnect and the complaints about lost edits disappear.

## Common Mistakes

- Treating CRDTs as a complete solution instead of a building block.
- Modelling data too coarsely, so concurrent edits still overwrite each other.
- Forgetting permissions and business validation on merged data.
- Storing presence information in the persistent document.
- Letting update logs grow without compaction.
- Adding real-time collaboration to features where nobody edits simultaneously.
- Ignoring offline replicas in security and privacy assessments.

## How Manifera Builds Collaborative Applications

Manifera builds web and mobile applications with real-time collaboration and offline support: data modelling for CRDTs, integration of libraries such as Yjs and Automerge, editor bindings, presence, relay and persistence backends, permissions and validation, and integration with existing systems. Our engineers in Ho Chi Minh City build these applications, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Do CRDTs remove the need for a server?

Not in most products. CRDTs do not need a central authority to merge, but you still need a server for relay, storage, access control and integrations.

### (Scenario: Product lead) Will users ever lose edits with CRDTs?

Concurrent edits are merged rather than discarded. When two users change the same value, a deterministic rule decides, so model data at the right granularity.

### (Scenario: Developer) Yjs or Automerge?

Yjs is strong for collaborative rich-text editing in the browser; Automerge for structured, local-first documents with history. Prototype your feature with both if unsure.

### (Scenario: Security officer) How do we enforce permissions if merges are automatic?

Check updates on the server before accepting them and validate merged state against business rules.

### (Scenario: Site supervisor) Can I keep working without connectivity?

Yes. Changes are stored locally and merged automatically when the device reconnects.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Do CRDTs remove the need for a server?", "acceptedAnswer": {"@type": "Answer", "text": "No; a server still handles relay, storage, access control and integrations."}},
    {"@type": "Question", "name": "(Scenario: Product lead) Will users ever lose edits with CRDTs?", "acceptedAnswer": {"@type": "Answer", "text": "Concurrent edits merge; model data at the right granularity."}},
    {"@type": "Question", "name": "(Scenario: Developer) Yjs or Automerge?", "acceptedAnswer": {"@type": "Answer", "text": "Yjs for rich-text editing, Automerge for structured local-first documents."}},
    {"@type": "Question", "name": "(Scenario: Security officer) How do we enforce permissions if merges are automatic?", "acceptedAnswer": {"@type": "Answer", "text": "Check updates on the server and validate merged state."}},
    {"@type": "Question", "name": "(Scenario: Site supervisor) Can I keep working without connectivity?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; changes merge on reconnect."}}
  ]
}
</script>
