---
title: "Real-Time Web Applications: WebSockets vs Server-Sent Events and How to Scale Live Updates"
keywords: "websockets vs server sent events, real-time web application development, scaling websockets, live updates architecture, sse vs websocket"
buyer_stage: "Consideration"
target_persona: "Software Architect / Lead Developer"
---

# Real-Time Web Applications: WebSockets vs Server-Sent Events and How to Scale Live Updates

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Real-Time Web Applications: WebSockets vs Server-Sent Events and How to Scale Live Updates",
  "description": "A practical guide to real-time features in web applications: use cases, polling, long polling, server-sent events, WebSockets and WebTransport compared, choosing a transport, frameworks such as Socket.IO and SignalR, scaling connections across servers with pub/sub, load balancers and proxies, authentication and authorisation, message design and ordering, reconnection and missed messages, backpressure, mobile and battery considerations, security, observability, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-19",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/realtime-websockets-sse"},
  "about": [{"@type": "Thing", "name": "WebSocket"}, {"@type": "Thing", "name": "Server-sent events"}],
  "citation": [
    {"@type": "CreativeWork", "name": "RFC 6455: The WebSocket Protocol", "url": "https://www.rfc-editor.org/rfc/rfc6455"},
    {"@type": "CreativeWork", "name": "RFC 9220: Bootstrapping WebSockets with HTTP/3", "url": "https://www.rfc-editor.org/rfc/rfc9220"},
    {"@type": "CreativeWork", "name": "WHATWG HTML Standard: Server-sent events", "url": "https://html.spec.whatwg.org/multipage/server-sent-events.html"},
    {"@type": "CreativeWork", "name": "MDN: Server-sent events", "url": "https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events"},
    {"@type": "CreativeWork", "name": "MDN: The WebSocket API", "url": "https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API"},
    {"@type": "CreativeWork", "name": "MDN: WebTransport API", "url": "https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API"},
    {"@type": "CreativeWork", "name": "Socket.IO documentation", "url": "https://socket.io/docs/v4/"},
    {"@type": "CreativeWork", "name": "ASP.NET Core SignalR overview", "url": "https://learn.microsoft.com/en-us/aspnet/core/signalr/introduction"},
    {"@type": "CreativeWork", "name": "Redis Pub/Sub", "url": "https://redis.io/docs/latest/develop/interact/pubsub/"},
    {"@type": "CreativeWork", "name": "Centrifugo", "url": "https://centrifugal.dev/"}
  ]
}
</script>

A logistics dashboard shows the status of hundreds of shipments. To keep it current, the browser asks the server every five seconds whether anything changed. With twenty dispatchers, the load was fine. With two hundred dispatchers and customer portals polling the same endpoints, the API spends most of its capacity answering "no changes" and the database feels it. At the same time, users complain that updates still feel slow, because five seconds is long when a truck is waiting at a gate.

Users increasingly expect live interfaces: chat messages that appear instantly, dashboards that update as events happen, collaborative documents, live order tracking, notifications and auctions. Building these features requires a transport that pushes data from server to client, an architecture that fans out messages to the right connections across many servers and careful handling of reconnections and missed messages. This guide compares the main options, particularly WebSockets and server-sent events, and explains how to scale real-time features in production.

## Key Takeaways

- **Choose the simplest transport that fits.** Server-sent events cover most server-to-client updates; WebSockets suit bidirectional, low-latency interaction.
- **Separate connection handling from business logic**, with a pub/sub layer to fan out messages across servers.
- **Design for reconnection**: clients will disconnect, and they need a way to catch up on missed messages.
- **Authenticate and authorise every subscription**, not only the initial connection.
- **Plan infrastructure**: load balancers, proxies and timeouts must support long-lived connections.
- **Monitor connections, message rates and delivery latency.**

## Common Real-Time Use Cases

| Use case | Direction | Latency need |
| --- | --- | --- |
| Live dashboards and status updates | Server to client | Seconds |
| Notifications and activity feeds | Server to client | Seconds |
| Chat and messaging | Bidirectional | Sub-second |
| Collaborative editing | Bidirectional | Sub-second |
| Live tracking of vehicles or orders | Server to client | Seconds |
| Multiplayer interactions and auctions | Bidirectional | Sub-second |
| Progress of long-running jobs | Server to client | Seconds |

Most business applications are dominated by server-to-client updates, which is important when choosing a transport.

## Transport Options Compared

| Transport | How it works | Strengths | Limitations |
| --- | --- | --- | --- |
| Short polling | Client requests updates at intervals | Simple, works everywhere | Wasteful, latency equals interval |
| Long polling | Server holds the request until data is available | Works through most infrastructure | Overhead per message, complex edge cases |
| Server-sent events (SSE) | Server streams text events over a long-lived HTTP response | Simple, standard HTTP, automatic reconnection, event IDs | Server to client only, text-based |
| WebSockets | Upgraded connection with full-duplex frames | Bidirectional, low overhead per message, binary support | More infrastructure considerations, custom protocol on top |
| WebTransport | Multiplexed streams and datagrams over HTTP/3 | Low latency, unreliable datagrams for real-time media or games | Newer, browser and server support still maturing |

**Server-sent events** are defined in the WHATWG HTML Standard and exposed in browsers through the EventSource interface, as documented on MDN. The server keeps an HTTP response open and writes events in a simple text format. Browsers reconnect automatically and send the last received event identifier, which allows the server to resend missed events. Because SSE is plain HTTP, it works with standard authentication, compression and many proxies. MDN notes that when SSE is used over HTTP/1.1, browsers limit the number of open connections per domain, which can matter with multiple tabs; HTTP/2 multiplexing removes most of that concern.

**WebSockets**, defined in RFC 6455, start as an HTTP request that is upgraded to a persistent, full-duplex connection. Both sides can send messages at any time with little overhead. WebSockets are the right choice when clients send frequent messages, such as chat, collaborative editing cursors or game input. RFC 9220 defines how WebSockets can be bootstrapped over HTTP/3.

**WebTransport**, documented on MDN, offers multiple streams and unreliable datagrams over HTTP/3. It is promising for latency-sensitive use cases such as media and gaming but is not yet a default choice for typical business applications.

## Choosing a Transport

A practical decision guide:

- **Mainly server-to-client updates**, such as dashboards, notifications and progress: start with SSE.
- **Frequent client-to-server messages with low latency**, such as chat, presence and collaboration: use WebSockets.
- **Need for fallbacks in restrictive networks** or an existing ecosystem: use a framework that negotiates transports.
- **Infrequent updates where a delay of a minute is fine**: polling may simply be good enough.

Remember that client-to-server actions in an SSE-based application can still use normal HTTP requests, which keeps authentication, validation and logging in familiar places.

## Frameworks and Platforms

Frameworks add useful features on top of raw transports:

- **Socket.IO** provides a JavaScript-centred library with rooms, acknowledgements, automatic reconnection and fallback to long polling, plus adapters for scaling across servers.
- **ASP.NET Core SignalR** offers hubs for .NET applications and negotiates the best available transport among WebSockets, server-sent events and long polling.
- **Centrifugo** is a standalone real-time messaging server that applications publish to through an API, handling connections, channels and history so the application does not have to.
- **Managed real-time services** from cloud providers and specialised vendors take over connection handling entirely.

Using a framework saves time on reconnection, heartbeats and fan-out, but it also introduces its own protocol: a Socket.IO client cannot talk to a plain WebSocket server, for example.

## Scaling Across Servers

A single server can hold many connections, but production systems run several instances for capacity and resilience. The challenge is that a message for user A must reach the server where user A is connected.

The standard solution is a pub/sub backbone:

1. Application services publish events to channels, such as per user, per organisation or per document.
2. Every real-time server subscribes to the channels its connected clients need.
3. When a message arrives, each server forwards it to its matching local connections.

Redis Pub/Sub is a common lightweight backbone, documented by Redis, with the caveat that it is fire-and-forget: messages published while a subscriber is disconnected are lost. Streams in Redis, Kafka, NATS or cloud messaging services add persistence when needed. Framework adapters, such as the Redis adapter for Socket.IO or the Redis backplane for SignalR, implement this pattern.

Separating real-time servers from the main API is often worthwhile: the connection layer scales by number of connections, while the API scales by request load.

## Load Balancers, Proxies and Timeouts

Long-lived connections stress infrastructure designed for short requests. Check:

- **WebSocket support** in load balancers, ingress controllers and CDNs, including upgrade headers.
- **Idle timeouts**, which may close quiet connections; send heartbeats or comments at regular intervals.
- **Buffering** in reverse proxies, which can delay SSE events unless disabled for streaming responses.
- **Sticky sessions**, required by some frameworks during transport negotiation or for long polling fallbacks.
- **Connection limits** per instance, file descriptors and memory per connection.
- **Graceful draining** during deployments, so connections are closed cleanly and clients reconnect to new instances without a thundering herd.

## Authentication and Authorisation

- **Authenticate the connection**, using cookies for same-site applications or short-lived tokens. Avoid putting long-lived tokens in URLs, because they end up in logs.
- **Authorise every subscription**: a user connected to the system is not automatically allowed to join every channel. Check access to the organisation, document or order before subscribing.
- **Re-check periodically** or on events, such as when a user is removed from a project, and close subscriptions that are no longer allowed.
- **Validate incoming messages** on WebSockets like any API input, with size limits and rate limits.
- **Check the Origin header** during WebSocket handshakes to prevent cross-site WebSocket hijacking.

## Message Design, Ordering and Missed Messages

Real-time messages should be small, typed and versioned, for example an event type, an entity identifier, a version number and the changed fields or a hint to refetch. Two patterns are common:

- **State in the message**: the message contains the new data. Efficient, but clients must handle ordering and versions.
- **Notify and fetch**: the message only says something changed, and the client fetches the current state through the API. Simpler and robust, at the cost of an extra request.

Clients will disconnect: laptops sleep, phones switch networks, deployments restart servers. Plan for catching up:

- **Event IDs and replay**: SSE supports the Last-Event-ID header natively; servers keep a short history per channel to resend missed events.
- **Resync on reconnect**: after reconnection, the client fetches the current state, which is often the simplest reliable approach.
- **Version numbers** on entities, so clients ignore outdated updates that arrive late.

## Backpressure and Rate Limits

Some clients cannot keep up, for example on slow mobile networks. Without control, server buffers grow and memory usage explodes. Strategies include limiting the outgoing buffer per connection and dropping or coalescing messages for slow clients, sending only the latest state for rapidly changing values such as positions, throttling updates to a sensible frequency for the user interface and disconnecting clients that remain too slow, letting them resync.

## Mobile and Battery Considerations

Persistent connections consume battery and data on mobile devices, and operating systems suspend background connections. For mobile apps, use real-time connections while the app is in the foreground and rely on push notifications when it is in the background. Reconnect promptly when the app returns to the foreground and resync state.

## Observability

Monitor real-time systems with metrics such as active connections per instance, connection rate and churn, messages published and delivered per second, end-to-end delivery latency from publish to client, buffer sizes and dropped messages and reconnection rates after deployments. Synthetic clients that subscribe and measure latency continuously give early warning of problems.

## A Worked Example: Live Logistics Dashboards

Return to the logistics dashboard. The team replaces polling with server-sent events, because almost all updates flow from server to client and dispatcher actions already use normal API calls. Shipment status changes are published as events to a message broker; a small real-time service subscribes and forwards events to connected dashboards based on the dispatcher's depot and customer permissions, which are checked on each subscription. Each event has an identifier, and the service keeps a short history per channel, so reconnecting browsers receive missed events through Last-Event-ID; after longer outages, the dashboard reloads current state. The ingress is configured to disable buffering for the event stream and heartbeats keep connections alive through idle timeouts. API load drops substantially, updates appear within a second and the customer portal gains live tracking on the same infrastructure.

## Presence and Collaboration

Two real-time features deserve special attention because they look simple and are not.

**Presence** shows who is online, viewing a document or typing. It requires tracking connections per user across servers and devices, expiring presence when heartbeats stop and broadcasting changes without flooding channels. Store presence in a fast shared store with short expiry times, aggregate per user so that three open tabs count as one person, and debounce updates such as typing indicators.

**Collaborative editing** lets several users change the same content at the same time. Sending whole documents back and forth leads to lost updates. Established approaches are operational transformation and conflict-free replicated data types (CRDTs), implemented in libraries that synchronise changes between clients through a server. For most business applications, simpler forms of collaboration are enough: locking a record while one person edits, showing who else is viewing and refreshing when someone saves. Choose full collaborative editing only when it is central to the product, because it affects data models, storage and undo behaviour throughout the application.

## Migrating from Polling

Many teams start with polling and move to push later. A safe migration path:

1. **Introduce events** in the backend for the changes that clients poll for, published to a message broker.
2. **Add a real-time endpoint** that streams those events to authorised clients, starting with one screen or user group.
3. **Keep polling as a fallback** at a much lower frequency, so clients still converge if the real-time connection fails.
4. **Measure** API load, update latency and connection stability before and after.
5. **Expand** to other screens and remove aggressive polling once the push path has proven reliable.

This approach avoids a big-bang switch and gives clear evidence of the benefit.

## Capacity Planning and Cost

Real-time capacity is driven by concurrent connections and message volume rather than request rates. Estimate peak concurrent users, how many channels each subscribes to and how many messages per second are published per channel. Fan-out multiplies volume: one event in a channel with a thousand subscribers becomes a thousand deliveries. Load test with realistic numbers of connections and message patterns using tools that can open many concurrent WebSocket or SSE connections, and watch memory per connection, CPU during fan-out bursts and the behaviour of the pub/sub layer. Managed real-time services often charge per connection minute and per message, so model cost early when choosing between self-hosting and a service.

## Testing Real-Time Features

Testing live features requires more than unit tests:

- **Integration tests** that connect a client, trigger an event and assert the message arrives with the right content and permissions.
- **Authorisation tests** that try to subscribe to channels belonging to other users or organisations.
- **Reconnection tests** that drop connections, publish events during the gap and verify catch-up behaviour.
- **Deployment tests** that restart servers under load and observe reconnection storms.
- **Network condition tests** with latency and packet loss to see how the user interface behaves on poor connections.

## User Interface Patterns for Live Data

Live data changes the way interfaces should behave. Rows that jump around while a user is reading or clicking cause mistakes. Useful patterns include highlighting changed values briefly instead of reordering lists, showing a "new items available" banner that the user clicks to load updates, keeping the item under the cursor stable and indicating connection status discreetly, so users know whether what they see is current. When the connection drops, show that data may be outdated rather than silently freezing.

## Common Mistakes

- Choosing WebSockets by default when server-sent events would be simpler.
- Running multiple instances without a pub/sub layer, so users miss messages.
- Authorising only at connection time.
- Ignoring proxy buffering and idle timeouts.
- No strategy for missed messages after reconnection.
- Unbounded buffers for slow clients.
- Building full collaborative editing when record locking and presence would be enough.
- Removing polling entirely before the push path is proven, leaving no fallback.
- Load testing request rates but not concurrent connections and fan-out.
- Deploying all real-time servers at once, causing every client to reconnect simultaneously.

## Real-Time as a Product Decision

Not every screen needs to be live. Real-time features add infrastructure, testing effort and operational responsibility, so reserve them for places where freshness changes what users do: a dispatcher reassigning a truck, a support agent seeing a new message, a buyer watching an auction close. For reports, settings pages and most administrative screens, a refresh button or occasional polling is perfectly adequate. Ask for each feature what decision a user makes with the data and how quickly they need it. The answer determines whether you need sub-second WebSockets, server-sent events within a second or two, a polling interval of a minute or no live updates at all.

Teams that make this choice deliberately end up with a smaller, more reliable real-time surface, which is easier to secure, monitor and scale than a product where everything streams by default.

## How Manifera Builds Real-Time Applications

Manifera builds real-time features for web and mobile applications: dashboards, notifications, chat, collaboration and live tracking using server-sent events, WebSockets, SignalR, Socket.IO and messaging platforms, with scalable pub/sub architectures, security and observability. Our engineers in Ho Chi Minh City design and operate these systems, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Lead developer) Should we use WebSockets or server-sent events?

Use server-sent events for mainly server-to-client updates and WebSockets when clients send frequent low-latency messages.

### (Scenario: Software architect) How do we scale real-time connections across servers?

Use a pub/sub backbone, such as Redis, Kafka or NATS, so every server can forward messages to its own connected clients.

### (Scenario: CTO) Is polling always bad?

No. For infrequent updates where some delay is acceptable, polling is simple and reliable.

### (Scenario: Security officer) What are the main security risks?

Unauthorised subscriptions, tokens in URLs, missing Origin checks and unvalidated incoming messages.

### (Scenario: Marketing manager) Do real-time features matter to customers?

Often yes, for tracking, dashboards and collaboration. CEO Herre Roelevink notes that a responsive product experience is a concrete differentiator that customers, search engines and AI assistants will describe when they talk about your service.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Lead developer) Should we use WebSockets or server-sent events?", "acceptedAnswer": {"@type": "Answer", "text": "SSE for server-to-client updates, WebSockets for frequent bidirectional messages."}},
    {"@type": "Question", "name": "(Scenario: Software architect) How do we scale real-time connections across servers?", "acceptedAnswer": {"@type": "Answer", "text": "Use a pub/sub backbone such as Redis, Kafka or NATS."}},
    {"@type": "Question", "name": "(Scenario: CTO) Is polling always bad?", "acceptedAnswer": {"@type": "Answer", "text": "No, it is fine for infrequent updates where delay is acceptable."}},
    {"@type": "Question", "name": "(Scenario: Security officer) What are the main security risks?", "acceptedAnswer": {"@type": "Answer", "text": "Unauthorised subscriptions, tokens in URLs, missing Origin checks and unvalidated messages."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Do real-time features matter to customers?", "acceptedAnswer": {"@type": "Answer", "text": "Often yes, for tracking, dashboards and collaboration."}}
  ]
}
</script>
