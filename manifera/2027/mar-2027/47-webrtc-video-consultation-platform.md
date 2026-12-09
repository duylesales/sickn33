---
title: "WebRTC Video Consultation Platform: Architecture, Privacy and Quality for Professional Services"
keywords: "webrtc video consultation platform, webrtc development, secure video calling software, sfu media server, telehealth video integration"
buyer_stage: "Consideration"
target_persona: "CTO / Product Manager / Healthcare or Legal Services IT Lead"
---

# WebRTC Video Consultation Platform: Architecture, Privacy and Quality for Professional Services

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "WebRTC Video Consultation Platform: Architecture, Privacy and Quality for Professional Services",
  "description": "A practical guide to building a WebRTC video consultation platform: how WebRTC works, signalling, STUN and TURN, peer-to-peer versus SFU and MCU architectures, open-source and managed media servers, quality and network resilience, recording and transcription, security and end-to-end encryption, GDPR and special category data, accessibility, integration with booking and records systems, testing, costs, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-24",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/webrtc-video-consultation-platform"},
  "about": [{"@type": "Thing", "name": "WebRTC"}, {"@type": "Thing", "name": "Video consultation"}, {"@type": "Thing", "name": "Real-time communication"}],
  "citation": [
    {"@type": "CreativeWork", "name": "WebRTC", "url": "https://webrtc.org/"},
    {"@type": "CreativeWork", "name": "MDN Web Docs: WebRTC API", "url": "https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API"},
    {"@type": "CreativeWork", "name": "MDN Web Docs: Introduction to WebRTC protocols", "url": "https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Protocols"},
    {"@type": "CreativeWork", "name": "MDN Web Docs: WebRTC connectivity", "url": "https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Connectivity"},
    {"@type": "CreativeWork", "name": "W3C: WebRTC: Real-Time Communication in Browsers", "url": "https://www.w3.org/TR/webrtc/"},
    {"@type": "CreativeWork", "name": "W3C: Media Capture and Streams", "url": "https://www.w3.org/TR/mediacapture-streams/"},
    {"@type": "CreativeWork", "name": "RFC 8825: Overview of Real-Time Protocols for Browser-Based Applications", "url": "https://www.rfc-editor.org/rfc/rfc8825"},
    {"@type": "CreativeWork", "name": "RFC 8656: Traversal Using Relays around NAT (TURN)", "url": "https://www.rfc-editor.org/rfc/rfc8656"},
    {"@type": "CreativeWork", "name": "RFC 8827: WebRTC Security Architecture", "url": "https://www.rfc-editor.org/rfc/rfc8827"},
    {"@type": "CreativeWork", "name": "coturn TURN server", "url": "https://github.com/coturn/coturn"},
    {"@type": "CreativeWork", "name": "LiveKit", "url": "https://livekit.io/"},
    {"@type": "CreativeWork", "name": "Jitsi", "url": "https://jitsi.org/"},
    {"@type": "CreativeWork", "name": "GDPR Article 9: Processing of special categories of personal data", "url": "https://gdpr-info.eu/art-9-gdpr/"}
  ]
}
</script>

A Dutch network of physiotherapy practices started offering video consultations during a period when patients could not visit in person. It used a general-purpose video meeting tool: therapists sent links by email, patients struggled with downloads and accounts, and nobody was quite sure where recordings and chat messages were stored. Now the network wants video to become a permanent part of its service, integrated with its booking system and patient records, with a simple join experience in the browser and clear answers to privacy questions from patients and insurers. The IT lead is asked whether to keep using a generic tool, embed a video service or build its own platform on WebRTC.

WebRTC, short for Web Real-Time Communication, is the open standard that powers video calling in browsers and many apps. It makes it possible to build tailored video experiences without plugins, but real-world quality, security and compliance depend on architecture choices that are not obvious from a simple demo. This guide explains how WebRTC works, which architectures fit consultation scenarios and what to consider for privacy, quality and integration.

## Key Takeaways

- **WebRTC enables real-time audio, video and data in browsers and apps** without plugins, using open standards from the W3C and IETF.
- **Signalling is not part of WebRTC**; you build or choose a signalling service to set up calls.
- **STUN and TURN servers are essential** for connecting users behind firewalls and NAT; without TURN, a significant share of calls fails.
- **Peer-to-peer works for one-to-one calls**, while selective forwarding units scale to group calls, recording and better quality control.
- **Media is always encrypted in WebRTC**, but servers in the media path can access it unless end-to-end encryption is added.
- **Health and legal consultations involve sensitive data**, requiring careful GDPR compliance, data location and processor agreements.
- **A great join experience and network resilience matter more to users than feature lists.**

## How WebRTC Works

The W3C WebRTC specification defines browser APIs for real-time communication, and the IETF defines the protocols underneath, summarised in RFC 8825. MDN's overview of the WebRTC API explains the main building blocks:

- **Media capture**: the Media Capture and Streams API gives access to cameras and microphones, with user permission.
- **Peer connections**: RTCPeerConnection manages the connection between participants, including codecs, encryption and network paths.
- **Data channels**: arbitrary data, such as chat messages or file transfers, can be sent alongside media.

When two participants connect, they exchange session descriptions describing media capabilities, and network candidates describing possible addresses. This exchange, called signalling, happens through a server of your choice, typically over WebSockets. WebRTC deliberately does not specify signalling, leaving it to the application.

## NAT Traversal: STUN and TURN

Most devices sit behind routers and firewalls that hide their real network addresses. MDN's explanation of WebRTC connectivity and protocols describes how ICE, Interactive Connectivity Establishment, finds a working path between participants.

| Component | Role | When it is used |
| --- | --- | --- |
| ICE | Framework for gathering and testing possible network paths | Every connection |
| STUN | Lets a client discover its public address | Most connections through typical home routers |
| TURN | Relays media through a server when direct paths fail | Restrictive corporate networks, symmetric NAT, some mobile networks |

TURN, specified in RFC 8656, is crucial for reliability. In practice, a portion of calls cannot connect directly, especially from hospital, corporate or public networks. Without TURN servers, those calls simply fail. Open-source servers such as coturn are widely used, and TURN over TLS on port 443 helps traverse firewalls that block other traffic. TURN relays consume bandwidth, so capacity planning and geographic placement matter.

## Architectures: Peer-to-Peer, SFU and MCU

How media flows between participants is the central architecture decision.

| Architecture | How it works | Strengths | Weaknesses |
| --- | --- | --- | --- |
| Peer-to-peer (mesh) | Each participant sends media directly to every other participant | No media server, lowest latency for two people | Does not scale beyond a few participants, uploads multiply, no server-side recording |
| Selective Forwarding Unit (SFU) | Participants send one stream to a server, which forwards streams to others | Scales to groups, supports simulcast and quality adaptation, enables recording | Requires media servers, server can access media unless end-to-end encrypted |
| Multipoint Control Unit (MCU) | Server decodes, mixes and re-encodes streams into one | Low client load, simple for legacy endpoints | High server cost, added latency, less flexible layouts |

For one-to-one consultations, peer-to-peer can work well and keeps media off servers when a direct path exists. However, many platforms use an SFU even for one-to-one calls, because it gives consistent quality control, supports adding interpreters or family members, enables recording when consented and simplifies monitoring. MCUs are less common in modern WebRTC platforms but still appear in integrations with traditional video conferencing systems.

## Media Servers: Build, Open Source or Managed

Teams can choose between building on open-source media servers, using managed video APIs or combining both.

- **Open-source SFUs and platforms**, such as LiveKit and Jitsi, provide mature media servers, client SDKs and features like simulcast, recording and room management. They can be self-hosted in a chosen region, giving control over data location.
- **Managed video APIs** offer media infrastructure as a service with SDKs, reducing operational work, at a per-minute cost and with data processing by the provider.
- **Custom implementations** on lower-level libraries give maximum control but require deep real-time media expertise and are rarely justified for consultation platforms.

For organisations in healthcare, legal and financial services, data location and the legal position of the provider often weigh heavily. Self-hosting open-source software in an EU data centre, or choosing a provider with EU hosting and suitable agreements, are common approaches.

## Quality and Network Resilience

Users judge a video platform on whether the call works and sounds good. Technical measures that improve quality include:

- **Simulcast and scalable video coding**, where senders produce several quality layers and the SFU forwards the best layer each receiver can handle.
- **Bandwidth estimation and adaptation**, which WebRTC performs automatically, reducing resolution before audio suffers.
- **Audio priority**: in consultations, clear audio matters more than high-resolution video. Opus, WebRTC's standard audio codec, handles variable networks well.
- **Reconnection logic** that restores calls after network changes, such as moving from Wi-Fi to mobile data.
- **Pre-call checks** that test camera, microphone and connectivity before the consultation starts.
- **Quality monitoring**, collecting statistics such as packet loss, jitter and round-trip time per call to identify problems.

Testing under poor network conditions, with bandwidth limits and packet loss simulated, reveals how the platform behaves for patients on weak home connections. Equally important is testing on older, cheaper phones, because encoding video in real time is demanding for their processors and batteries, and many patients use such devices.

## The Join Experience

For consultations, the most important moment is joining. A patient who cannot get the video working in the first two minutes may give up. Good practice includes:

- **No installation**: joining from a browser link on phone or computer.
- **No account required for guests**, with secure, time-limited links or codes.
- **A clear waiting room** showing that the professional will join shortly.
- **Guided permission requests** explaining why camera and microphone access is needed.
- **Fallback options**, such as switching to audio only or a phone dial-in when video fails.
- **Support for common browsers and devices**, tested regularly.

Professionals need a different experience: a dashboard with today's appointments, one-click start, patient context alongside the video and tools such as screen sharing or document sharing.

## Recording and Transcription

Some services want to record consultations or generate transcripts and summaries, for documentation, quality or training. These features raise significant privacy and legal questions. Recording usually requires explicit, informed consent from all participants, secure storage with strict access controls and retention limits. AI-generated summaries add questions about accuracy, data processing by AI providers and the professional's responsibility to review output. Many consultation platforms choose not to record by default and offer recording only for specific, consented purposes.

## Security and End-to-End Encryption

WebRTC mandates encryption of media and data channels. RFC 8827, the WebRTC security architecture, describes how keys are negotiated using DTLS and media is protected with SRTP. This protects media on the network between participants and servers.

However, when media flows through an SFU, the server decrypts and re-encrypts packets for forwarding, so the server operator could technically access media. End-to-end encryption, where media is encrypted with keys known only to participants, is possible through insertable streams in modern browsers and is supported by several media servers. It prevents server-side access but also limits server-side recording and processing.

Other security essentials include strong authentication for professionals, unguessable and expiring links for guests, waiting rooms so that only expected participants join, protection of signalling servers, regular updates and penetration testing.

## Privacy and the GDPR

Video consultations in healthcare involve health data, a special category under Article 9 of the GDPR, and legal or financial consultations may involve confidential information. Key considerations include:

- **Legal basis and transparency**: patients and clients must understand how video is processed.
- **Data minimisation**: avoid storing media, chat or metadata longer than necessary.
- **Processor agreements** with hosting and video providers, and assessment of transfers outside the EU.
- **Data protection impact assessment** for platforms processing health data at scale.
- **Sector requirements**: healthcare providers in the Netherlands work with information security standards and professional guidelines that influence platform requirements.

Choosing EU-based infrastructure and keeping media off servers where possible simplifies compliance. Document these choices in plain language for patients and clients, because trust in the service depends on understanding them.

## Accessibility and Inclusion

Video consultations should be usable by people with disabilities and limited digital skills. Accessible controls, keyboard navigation, screen reader support, high-contrast options, captions where feasible and the ability to invite an interpreter or family member make the service inclusive. Testing with older users and people with low digital literacy, who are often the main users of healthcare services, reveals practical barriers.

## Integration with Booking and Records

A consultation platform delivers the most value when it is part of the workflow rather than a separate tool. Typical integrations include:

- **Booking systems** that create a video appointment and send the link automatically.
- **Calendars** of professionals, with consultation links in appointments.
- **Electronic records**, where the professional can document the consultation alongside the video.
- **Identity providers** for professional single sign-on.
- **Notifications** by SMS or email reminding participants and providing join links.

APIs and webhooks from the video platform, such as events when a consultation starts or ends, enable these integrations.

## Mobile Apps and Embedded Video

Browsers on modern phones support WebRTC, so many consultation platforms work well without a dedicated app. Native apps still have advantages in some situations: more reliable background behaviour, push notifications that ring like a phone call, better control over audio routing to headsets and speakers, and integration with the platform's call interfaces. Organisations that already offer a patient or client app often embed video directly into it, using the native WebRTC libraries or the mobile SDKs provided by media server projects.

Embedding video in an existing app or portal changes the experience considerably. The patient opens the app they already know, sees the appointment and taps to join, without links in emails or new interfaces to learn. The professional sees the same appointment in their own system. This integrated experience is usually the strongest argument for building on WebRTC rather than sending links to a separate meeting tool.

## Operations and Support

A video platform is a live service in which problems are immediately visible to users. Operational readiness includes monitoring of signalling and media servers, alerting on rising failure rates or degraded quality, capacity headroom for peak hours, such as Monday mornings, and a clear support process. Support staff need tools to look up a specific consultation and see what happened: whether the participants connected, which network path was used, and whether packet loss or reconnections occurred. With this information, they can tell a patient to switch networks or a professional to close bandwidth-heavy applications, instead of guessing. Regular browser updates occasionally change media behaviour, so a short automated test suite that runs against new browser versions before they reach users prevents unpleasant surprises.

## Costs

Costs depend heavily on architecture. Peer-to-peer calls are cheap for the operator except for TURN relays. SFU-based platforms require media servers sized for peak concurrent participants and bandwidth for forwarding streams; video traffic is bandwidth-intensive, so data transfer pricing at the hosting provider matters. Managed video APIs charge per participant minute, which is predictable but adds up at scale. Development and operations, including monitoring, updates and support, often outweigh infrastructure costs for small and medium platforms.

## Testing

Real-time media needs specialised testing:

- **Cross-browser and cross-device testing** on the browsers and phones patients actually use.
- **Network condition testing** with simulated packet loss, latency and bandwidth limits.
- **Load testing** of signalling and media servers with realistic numbers of concurrent calls.
- **Firewall testing** from restrictive networks to verify TURN fallback.
- **Usability testing** of the join flow with real users.

Automated tests can cover signalling and basic media setup using headless browsers with fake media devices, while manual testing remains essential for quality perception.

## A Worked Example: Video Physiotherapy Consultations

Return to the physiotherapy network. The team chooses an open-source SFU platform, self-hosted in an EU data centre, with TURN servers offering TLS on port 443. The booking system creates video appointments through an API and sends patients an expiring link by email and SMS. Patients join in the browser without an account, pass a pre-call device check and wait in a virtual waiting room. Therapists start consultations from their appointment list with single sign-on and see the patient's exercise plan beside the video. Audio is prioritised, simulcast adapts video to patients' connections and calls fall back to audio when bandwidth drops. Recording is off by default. A data protection impact assessment documents processing, retention and providers. Quality statistics are monitored per call, and the team improves guidance for patients whose calls show frequent reconnections. Patient satisfaction with video consultations rises, and therapists no longer spend the first five minutes of every call troubleshooting.

## Common Mistakes

- Launching without TURN servers, so calls fail from restrictive networks.
- Using peer-to-peer mesh for group calls with many participants.
- Requiring downloads or accounts from patients and clients.
- Assuming WebRTC encryption means no server can access media.
- Recording by default without explicit consent and retention rules.
- Testing only on fast office networks and the latest browsers.
- No quality monitoring, so problems are known only from complaints.
- Treating video as a separate tool instead of integrating it with booking and records.
- No support tooling, so staff cannot see why a specific consultation failed.
- Ignoring browser updates that change media behaviour until users complain.

## How Manifera Builds Video Platforms

Manifera builds WebRTC-based video consultation and collaboration platforms: architecture selection, self-hosted or managed media servers, TURN infrastructure, browser and mobile clients, integration with booking, calendars and records, and privacy-by-design for sensitive sectors. We focus on reliable join experiences and quality under real-world network conditions. Our engineers in Ho Chi Minh City design, build and operate these platforms, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [web application development services](https://www.manifera.com/services/web-app-develop/).

## Frequently Asked Questions (FAQ)

### (Scenario: CTO) Should we build on WebRTC or use an existing meeting tool?

Existing tools work for general meetings. A WebRTC-based platform makes sense when you need a tailored join experience, integration with your workflows and control over data location.

### (Scenario: IT lead) Why do some patients fail to connect?

Often restrictive networks block direct connections. TURN servers, including TURN over TLS on port 443, solve most of these cases.

### (Scenario: Privacy officer) Is WebRTC video encrypted?

Yes, media is always encrypted in transit. With an SFU, the server can access media unless end-to-end encryption is added.

### (Scenario: Product manager) Do we need an SFU for one-to-one calls?

Not strictly, but an SFU gives consistent quality control, easier recording and the option to add participants such as interpreters.

### (Scenario: Marketing manager) Does offering video consultations attract new clients?

It can, by making services accessible regardless of location. CEO Herre Roelevink notes that clearly describing how video consultations work and how privacy is protected helps prospective clients, search engines and AI assistants understand your service.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CTO) Should we build on WebRTC or use an existing meeting tool?", "acceptedAnswer": {"@type": "Answer", "text": "Build on WebRTC when integration, tailored UX and data control matter."}},
    {"@type": "Question", "name": "(Scenario: IT lead) Why do some patients fail to connect?", "acceptedAnswer": {"@type": "Answer", "text": "Restrictive networks; TURN servers over TLS solve most cases."}},
    {"@type": "Question", "name": "(Scenario: Privacy officer) Is WebRTC video encrypted?", "acceptedAnswer": {"@type": "Answer", "text": "Yes in transit; add end-to-end encryption to prevent server access."}},
    {"@type": "Question", "name": "(Scenario: Product manager) Do we need an SFU for one-to-one calls?", "acceptedAnswer": {"@type": "Answer", "text": "Not strictly, but it adds quality control and flexibility."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does offering video consultations attract new clients?", "acceptedAnswer": {"@type": "Answer", "text": "It can, by making services accessible; explain it clearly online."}}
  ]
}
</script>
