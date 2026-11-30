---
title: "Mobile App Security With OWASP MASVS: What to Require, Build and Test in Business Apps"
keywords: "mobile app security owasp masvs, mobile application security testing, masvs requirements, secure mobile app development, mobile penetration testing"
buyer_stage: "Consideration"
target_persona: "CISO / Mobile Product Owner"
---

# Mobile App Security With OWASP MASVS: What to Require, Build and Test in Business Apps

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Mobile App Security With OWASP MASVS: What to Require, Build and Test in Business Apps",
  "description": "A practical guide to mobile app security using the OWASP Mobile Application Security Verification Standard (MASVS) and Testing Guide (MASTG): the mobile threat model, MASVS control groups, secure storage, cryptography, authentication, network security, platform interaction, code quality, resilience against tampering, privacy, backend security, testing approaches, using MASVS in contracts, release processes and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-02-26",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/mobile-app-security-owasp-masvs"},
  "about": [{"@type": "Thing", "name": "Mobile application security"}, {"@type": "Thing", "name": "OWASP MASVS"}],
  "citation": [
    {"@type": "CreativeWork", "name": "OWASP Mobile Application Security", "url": "https://mas.owasp.org/"},
    {"@type": "CreativeWork", "name": "OWASP MASVS", "url": "https://mas.owasp.org/MASVS/"},
    {"@type": "CreativeWork", "name": "OWASP MASTG", "url": "https://mas.owasp.org/MASTG/"},
    {"@type": "CreativeWork", "name": "OWASP MASWE", "url": "https://mas.owasp.org/MASWE/"},
    {"@type": "CreativeWork", "name": "Android Developers: Security risks", "url": "https://developer.android.com/privacy-and-security/risks"},
    {"@type": "CreativeWork", "name": "Apple Developer: Security", "url": "https://developer.apple.com/documentation/security"},
    {"@type": "CreativeWork", "name": "Android Developers: Play Integrity API", "url": "https://developer.android.com/google/play/integrity"}
  ]
}
</script>

A mobile app is software that you hand to strangers. Once installed, it runs on devices you do not control, possibly rooted or jailbroken, on networks you cannot trust, next to other apps of unknown intent. Anyone can download the app, decompile it, inspect its traffic, read its local files and modify its behaviour. For business apps that handle customer accounts, payments, health data, field operations or access to corporate systems, this exposure is a serious risk.

The OWASP Mobile Application Security project provides the most widely used framework for addressing it: the Mobile Application Security Verification Standard (MASVS), which defines security requirements, and the Mobile Application Security Testing Guide (MASTG), which explains how to test them. This guide explains how to use MASVS to define what a secure business app must do, how developers implement the controls and how to verify them before and after release.

## Key Takeaways

- **Assume the client is untrusted.** Security decisions belong on the server; the app protects data and users on the device.
- **MASVS defines control groups** for storage, cryptography, authentication, network, platform interaction, code quality, resilience and privacy.
- **MASTG provides test procedures**, and the MASWE catalogue describes mobile weaknesses in detail.
- **Secure storage and network security** are the most common gaps in business apps.
- **Resilience controls** against tampering and reverse engineering are valuable for high-risk apps, but never replace server-side security.
- **Use MASVS in requirements and contracts**, as ASVS is used for web applications.
- **Test continuously**: automated scanning in pipelines plus periodic expert testing.

## The Mobile Threat Model

Mobile apps face threats that web applications do not, and share many that they do:

| Threat | Example |
| --- | --- |
| Lost or stolen devices | Attacker reads locally stored data or tokens |
| Malicious apps on the same device | Other apps abuse exported components or shared storage |
| Untrusted networks | Traffic interception on public Wi-Fi |
| Reverse engineering | Attackers extract API keys, logic or endpoints from the binary |
| Tampering | Modified app bypasses client-side checks |
| Compromised devices | Rooted or jailbroken devices weaken platform protections |
| Insecure backend APIs | Attackers call APIs directly, bypassing the app |
| Privacy leakage | Excessive data collection, logs or analytics exposing personal data |

Android's security guidance on common risks and Apple's security documentation describe platform-specific risks and the protections each platform offers.

## MASVS Control Groups

MASVS, maintained on the OWASP MAS site, organises requirements into control groups, including:

- **Storage**: secure storage of sensitive data on the device.
- **Crypto**: correct use of cryptography and key management.
- **Auth**: secure authentication and authorisation mechanisms.
- **Network**: secure communication with backends.
- **Platform**: secure interaction with the mobile platform and other apps.
- **Code**: secure coding practices, dependency management and update mechanisms.
- **Resilience**: defences against reverse engineering and tampering.
- **Privacy**: protection of user privacy and data minimisation.

Each group contains controls that MASTG maps to concrete tests. Recent versions have also introduced testing profiles to help tailor verification to the app's risk level.

## Secure Storage

Many vulnerabilities come from storing data carelessly on the device:

- **Store as little as possible** locally; fetch sensitive data on demand.
- **Use platform secure storage** for secrets and tokens: the iOS Keychain and the Android Keystore system with encrypted storage.
- **Encrypt local databases** containing sensitive data.
- **Avoid sensitive data in logs**, crash reports, screenshots in the app switcher, clipboard and backups.
- **Clear data** on logout and when sessions expire.
- **Do not embed secrets in the app**, such as API keys with broad permissions; anything in the binary can be extracted.

## Cryptography

- **Use platform cryptography APIs** and well-reviewed libraries; never invent algorithms.
- **Use current algorithms and key sizes.**
- **Generate keys securely** and store them in hardware-backed keystores where available.
- **Avoid hard-coded keys and static initialisation vectors.**

## Authentication and Session Management

- **Authenticate against the backend**, using standard protocols such as OAuth 2.0 with authorisation code flow and PKCE through the system browser.
- **Store tokens securely** and use short-lived access tokens with refresh tokens.
- **Use biometrics** to unlock locally stored credentials, combined with cryptographic binding to the keystore rather than a simple yes or no check.
- **Support passkeys** where appropriate for phishing-resistant login.
- **Enforce authorisation on the server** for every request.
- **Invalidate sessions** on logout, password change and suspicious activity.

## Network Security

- **Use TLS for all traffic**, with platform defaults that reject insecure connections, such as App Transport Security on iOS and network security configuration on Android.
- **Validate certificates** properly; never disable validation in production builds.
- **Consider certificate pinning** for high-risk apps, with a robust rotation strategy to avoid locking users out.
- **Do not send sensitive data in URLs** where it may be logged.

## Platform Interaction

- **Restrict exported components** on Android, such as activities, services and content providers, to what is needed.
- **Validate deep links** and data received from other apps.
- **Request minimal permissions** and explain why they are needed.
- **Protect web views**: disable unnecessary JavaScript bridges, load only trusted content and validate URLs.
- **Handle inter-app communication** securely.

## Code Quality and Dependencies

- **Keep SDKs, frameworks and libraries updated.**
- **Scan dependencies** for known vulnerabilities, including third-party SDKs for analytics, advertising and crash reporting.
- **Use static analysis** suited to mobile code.
- **Remove debug code, test endpoints and verbose logging** from release builds.
- **Enforce app updates** for critical security fixes, for example with a minimum supported version check.

## Resilience Against Tampering and Reverse Engineering

For high-risk apps, such as banking, payments, high-value loyalty programmes or apps controlling physical access, additional resilience controls raise the cost of attacks:

- **Code obfuscation** to make reverse engineering harder.
- **Root and jailbreak detection**, used to adjust risk rather than as a hard guarantee.
- **Tamper and debugger detection.**
- **Device and app attestation** through platform services, such as the Play Integrity API on Android and App Attest and DeviceCheck on Apple platforms, allowing the backend to verify that requests come from genuine app instances on genuine devices.

Resilience controls slow attackers down; they do not make client-side security decisions safe. Combine them with strong server-side controls.

## Privacy

Privacy is part of mobile security:

- **Collect only necessary data**, and explain clearly why.
- **Review third-party SDKs** for data collection, as they often collect more than expected.
- **Honour platform privacy requirements**, such as privacy manifests and data safety disclosures in app stores.
- **Respect consent** for tracking and analytics.
- **Apply GDPR principles**: purpose limitation, minimisation, retention and data subject rights.

## The Backend Matters Most

Many mobile security incidents are actually backend incidents: APIs that trust the app, return too much data or lack authorisation checks. Attackers do not need the app; they call the API directly. Secure the backend with:

- **Server-side authorisation** on every endpoint.
- **Input validation and rate limiting.**
- **Minimal data in responses.**
- **Protection against abuse**, such as credential stuffing and automated account creation.
- **Requirements from OWASP ASVS** for the API layer.

## Testing Mobile Apps

MASTG describes testing techniques for each control. A practical approach combines:

- **Automated static analysis** of the app binary and source in the pipeline.
- **Dependency and SDK scanning.**
- **Dynamic testing** on real devices and emulators, inspecting traffic, storage and behaviour.
- **Manual expert testing** against MASVS controls, including reverse engineering and tampering attempts for high-risk apps.
- **API security testing** of the backend.
- **Regression testing** of security fixes.

Run automated checks on every build and expert tests before major releases and at least periodically for critical apps.

## Using MASVS in Requirements and Contracts

As with ASVS for web applications, MASVS gives a common language for commissioning mobile apps:

- **Specify MASVS controls and testing profile** appropriate to the app's risk in requirements and tenders.
- **Tailor requirements**, marking non-applicable controls and documenting reasons.
- **Agree on verification**: automated scans, independent testing and evidence.
- **Define remediation obligations** for findings before release.

A development partner should be able to explain how they implement and verify each relevant control.

## A Worked Example: A Field Service App for an Energy Company

An energy company commissions an app for technicians who access customer addresses, meter data and instructions for working on installations. Risk assessment places it at a high sensitivity level because of personal data and safety implications. MASVS requirements are tailored accordingly. Tokens are stored in the Keychain and Keystore, and the local job database is encrypted, with data older than the current work week deleted automatically. Login uses the company identity provider through the system browser with PKCE, and biometric unlock is bound to a key in the hardware-backed keystore. All traffic uses TLS with platform defaults; certificate pinning is added with a backup pin and a remote update mechanism. Android components are not exported unless needed, and deep links are validated. Analytics SDKs are reviewed and limited to crash reporting without personal data. App attestation lets the backend reject requests from tampered apps, while every API enforces the technician's permissions independently. Automated scans run on each build, and an independent tester verifies the MASVS controls before launch and after major changes. When a device is lost, mobile device management wipes the app data remotely, and the token is revoked on the server. The independent test before launch found two medium findings, an overly verbose error message and a debug flag left in a configuration file, both fixed and retested within a week, and both added to the review checklist.

## Cross-Platform Frameworks and Security

Many business apps are built with React Native, Flutter or .NET MAUI. These frameworks do not change the security model, but they add considerations. JavaScript bundles in React Native apps are easier to inspect than compiled native code, so never place secrets or sensitive logic in them. Plugins and native modules from the community may have uneven quality; review them like any dependency, including their permissions and data handling. Over-the-air update mechanisms must be signed and controlled, so attackers cannot push malicious code, and store policies on such updates must be respected. Secure storage, network configuration and platform interaction controls still need to be set up on both native sides; frameworks provide bridges, but developers must use them correctly. MASVS applies equally to cross-platform apps, and testers should examine both the shared code and the native layers.

## Enterprise Apps and Device Management

For apps used by employees, mobile device management and app management policies complement in-app controls. They can enforce device passcodes, encryption, minimum operating system versions and separation of work and personal data, block copy and paste of corporate data into personal apps and wipe corporate data remotely when a device is lost or an employee leaves. Combine these with conditional access in the identity provider, so only compliant devices can obtain tokens. For bring-your-own-device scenarios, app-level protection policies respect employee privacy while still protecting company data.

## Security Champions and Developer Training

Mobile security knowledge is specialised, and many web developers moving into mobile are unfamiliar with platform storage, exported components or keystore usage. Appoint a security champion in each mobile team, provide short training based on MASVS controls with examples from your own codebase, and maintain a checklist for code reviews covering storage, network, authentication and platform interaction. Lessons from penetration tests should flow back into the checklist, so the same issue is not found twice.

## Mobile Security for AI Features in Apps

Apps increasingly include AI features: chat assistants, document scanning with automatic extraction, voice input and on-device models. These bring their own considerations. Calls to AI services should go through your backend rather than directly from the app with embedded provider keys, so usage can be authenticated, limited and logged. Prompts may contain personal data from the device, such as photos of documents or messages, which requires clear consent and data minimisation. On-device models keep data local but can be extracted from the app package, so they should not contain confidential training data. Treat model outputs as untrusted input, especially when they trigger actions in the app, and apply the same guardrails you use on the server. Log AI requests on the backend with the same privacy rules as other personal data.

## Third-Party SDK Governance

Analytics, crash reporting, advertising, chat and payment SDKs run with your app's permissions and see much of its data. Keep an inventory of every SDK, its purpose, the data it collects and its version, review new SDKs before adoption and remove unused ones. Check platform privacy manifests and store disclosures for each SDK, because you are responsible for what they collect. Several security and privacy incidents in mobile apps have originated not in the app's own code but in a third-party SDK, which makes this governance as important as reviewing your own code.

## Release and Incident Processes

- **Secure build pipelines** with signing keys protected and restricted.
- **Store review readiness**, including privacy disclosures.
- **Phased rollouts** for monitoring.
- **Minimum version enforcement** for critical fixes.
- **Incident response** for compromised keys, vulnerable SDKs or exploited flaws, including the ability to revoke tokens and force updates.

## Common Mistakes

- Embedding secrets and broad API keys in the app.
- Storing tokens and personal data in plain local storage.
- Disabling certificate validation for testing and shipping it.
- Trusting client-side checks for authorisation or pricing.
- Unreviewed third-party SDKs collecting data.
- Relying on root detection as the main security control.
- Testing only the app and not the backend APIs.
- Placing secrets or pricing logic in JavaScript bundles of cross-platform apps.
- Pushing over-the-air updates without signing and review.
- Certificate pinning without a rotation plan, locking users out when certificates change.

Mobile security is a partnership between the app, the platform and the backend. MASVS gives that partnership a shared vocabulary and a checklist that teams, testers and buyers can rely on. Apply it early, test it continuously and keep the most important decisions on the server, where attackers cannot reach them.

## Choosing the Right Level of Assurance

Not every app needs the same depth of controls. A catalogue app without login has different risks from a banking app or an app that opens doors. Classify apps by the data they handle, the actions they enable and the impact of abuse, and choose MASVS controls and testing depth accordingly. Low-risk apps still need sound storage, network and dependency practices; high-risk apps add resilience controls, attestation, deeper manual testing and more frequent reassessment. Documenting this classification makes security spending explainable to management and auditors and prevents both under- and over-engineering. Revisit it whenever the app gains significant new capabilities, such as payments, document uploads or remote control of devices, because a feature added in a single sprint can move an app into a higher risk class overnight. A short security review as part of the definition of ready for such features keeps the classification honest and ensures the necessary controls are planned before development starts.

## How Manifera Secures Mobile Apps

Manifera builds iOS, Android and cross-platform apps with MASVS-aligned security from the start: secure storage, standard authentication flows, network security configuration, minimal permissions, dependency governance, attestation for high-risk apps and secure backend APIs. We integrate automated mobile security testing into pipelines and support independent penetration tests. Our mobile engineers in Ho Chi Minh City build and maintain the apps, while our Amsterdam office at Herengracht 420 works with your security and product teams. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: CISO commissioning an app) How do we specify security requirements for a mobile app?

Reference OWASP MASVS with a testing profile suited to the app's risk, tailor applicable controls, require verification according to MASTG and combine it with ASVS requirements for the backend APIs.

### (Scenario: Mobile product owner) Do we need root and jailbreak detection?

For high-risk apps it adds useful friction and risk signals, but it can be bypassed. Never rely on it alone; enforce security on the server and use attestation where appropriate.

### (Scenario: Developer) Where should we store access tokens?

In platform secure storage: the iOS Keychain and the Android Keystore with encrypted storage, never in plain preferences or files.

### (Scenario: Security tester) Is testing the app enough?

No. Attackers can call backend APIs directly, so test APIs for authorisation, input validation and data exposure as part of every mobile security assessment.

### (Scenario: Marketing manager with a consumer app) Do privacy disclosures in app stores matter?

Yes. Accurate privacy labels and data safety information build trust and are required by the stores. CEO Herre Roelevink stresses that transparent privacy practices also strengthen your brand reputation, which users and AI assistants increasingly weigh when recommending apps.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: CISO commissioning an app) How do we specify security requirements for a mobile app?", "acceptedAnswer": {"@type": "Answer", "text": "Reference MASVS with a suitable profile, tailor controls, verify via MASTG and add ASVS for APIs."}},
    {"@type": "Question", "name": "(Scenario: Mobile product owner) Do we need root and jailbreak detection?", "acceptedAnswer": {"@type": "Answer", "text": "Useful for high-risk apps, but never as the only control."}},
    {"@type": "Question", "name": "(Scenario: Developer) Where should we store access tokens?", "acceptedAnswer": {"@type": "Answer", "text": "In the iOS Keychain and Android Keystore-backed encrypted storage."}},
    {"@type": "Question", "name": "(Scenario: Security tester) Is testing the app enough?", "acceptedAnswer": {"@type": "Answer", "text": "No, test backend APIs as well."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager with a consumer app) Do privacy disclosures in app stores matter?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, they build trust and are required by the stores."}}
  ]
}
</script>
