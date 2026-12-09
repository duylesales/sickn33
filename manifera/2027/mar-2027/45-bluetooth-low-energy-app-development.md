---
title: "Bluetooth Low Energy App Development: Connecting Mobile Apps to Devices, Sensors and Machines"
keywords: "bluetooth low energy app development, ble mobile app, iot companion app, connected device app development, ble firmware integration"
buyer_stage: "Consideration"
target_persona: "Product Manager / CTO of a Hardware Company / Engineering Manager"
---

# Bluetooth Low Energy App Development: Connecting Mobile Apps to Devices, Sensors and Machines

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Bluetooth Low Energy App Development: Connecting Mobile Apps to Devices, Sensors and Machines",
  "description": "A practical guide to Bluetooth Low Energy app development for connected products: how BLE works with GATT services and characteristics, iOS and Android differences, permissions, background operation, pairing and security, firmware updates over the air, protocol design, testing on real devices, cloud connectivity, the Cyber Resilience Act and GDPR, architecture choices, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-23",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/bluetooth-low-energy-app-development"},
  "about": [{"@type": "Thing", "name": "Bluetooth Low Energy"}, {"@type": "Thing", "name": "Mobile app development"}, {"@type": "Thing", "name": "Connected devices"}],
  "citation": [
    {"@type": "CreativeWork", "name": "Bluetooth SIG: Technology overview", "url": "https://www.bluetooth.com/learn-about-bluetooth/tech-overview/"},
    {"@type": "CreativeWork", "name": "Bluetooth SIG: Specifications", "url": "https://www.bluetooth.com/specifications/specs/"},
    {"@type": "CreativeWork", "name": "Android Developers: Bluetooth Low Energy overview", "url": "https://developer.android.com/develop/connectivity/bluetooth/ble/ble-overview"},
    {"@type": "CreativeWork", "name": "Android Developers: Bluetooth permissions", "url": "https://developer.android.com/develop/connectivity/bluetooth/bt-permissions"},
    {"@type": "CreativeWork", "name": "Android Developers: Foreground services", "url": "https://developer.android.com/develop/background-work/services/fgs"},
    {"@type": "CreativeWork", "name": "Apple Developer: Core Bluetooth", "url": "https://developer.apple.com/documentation/corebluetooth"},
    {"@type": "CreativeWork", "name": "Apple: Core Bluetooth programming guide", "url": "https://developer.apple.com/library/archive/documentation/NetworkingInternetWeb/Conceptual/CoreBluetooth_concepts/AboutCoreBluetooth/Introduction.html"},
    {"@type": "CreativeWork", "name": "European Commission: Cyber Resilience Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act"},
    {"@type": "CreativeWork", "name": "Regulation (EU) 2024/2847 (Cyber Resilience Act)", "url": "https://eur-lex.europa.eu/eli/reg/2024/2847/oj"},
    {"@type": "CreativeWork", "name": "GDPR Article 25: Data protection by design and by default", "url": "https://gdpr-info.eu/art-25-gdpr/"}
  ]
}
</script>

A Dutch manufacturer of professional cleaning machines wants to modernise its service model. Its machines already contain a controller that logs operating hours, error codes and battery health, but technicians read this data with a cable and a laptop. The company wants a mobile app that connects to machines over Bluetooth, shows status and errors, lets operators adjust settings and sends usage data to the cloud for predictive maintenance and billing per operating hour. The hardware team knows the controller inside out, but nobody in the company has built a mobile app that talks to hardware, and early prototypes disconnect randomly and behave differently on every phone.

Bluetooth Low Energy, usually shortened to BLE, is the most common way to connect smartphones to devices, sensors and machines. It is also one of the trickier areas of mobile development, because it combines hardware, firmware, two very different mobile operating systems and real-world radio conditions. This guide explains how BLE works, what makes app development challenging and how to design a reliable, secure connected product.

## Key Takeaways

- **BLE is designed for low-power, short-range communication** between phones and devices, ideal for sensors, wearables, tools and machines.
- **Data is organised in GATT services and characteristics**, which the app reads, writes and subscribes to.
- **iOS and Android differ significantly** in permissions, background behaviour, connection handling and device-specific quirks.
- **Security requires more than pairing**: application-level authentication and encryption are often needed.
- **Firmware updates over the air** must be robust, resumable and verified.
- **Testing on many real devices** is essential, because emulators cannot reproduce radio behaviour.
- **The Cyber Resilience Act** brings cybersecurity obligations for products with digital elements sold in the EU.

## How Bluetooth Low Energy Works

The Bluetooth Special Interest Group describes Bluetooth Low Energy as a radio designed for very low power operation, transmitting data over the 2.4 GHz band. BLE has become ubiquitous in phones, wearables, medical devices, smart home products and industrial equipment.

BLE communication has two phases. In the advertising phase, a device broadcasts small packets announcing its presence and sometimes data, which phones can scan for. In the connected phase, a phone and a device establish a connection and exchange data using the Generic Attribute Profile, known as GATT.

| Concept | Meaning | Example |
| --- | --- | --- |
| Peripheral | The device that advertises and accepts connections | Cleaning machine controller |
| Central | The device that scans and connects | Smartphone app |
| Advertising | Broadcast packets with identity and small data | Machine name and model identifier |
| GATT service | A group of related data and functions | Machine status service |
| Characteristic | A single data item with properties | Battery level, error code, operating hours |
| Read, write, notify, indicate | Ways to exchange data with a characteristic | App subscribes to notifications of status changes |
| MTU | Maximum size of a data packet | Determines how much data fits in one write |

Standard services exist for common use cases, such as battery level or heart rate, and are defined in Bluetooth specifications. Most industrial products also define custom services for their specific data and commands.

## iOS and Android: Similar Concepts, Different Realities

Both platforms provide BLE frameworks: Core Bluetooth on Apple platforms and the Bluetooth LE APIs on Android. Apple's Core Bluetooth documentation and programming guide explain central and peripheral roles, scanning, connecting and interacting with services. Android's BLE overview covers the same concepts with different APIs.

In practice, differences matter more than similarities.

- **Permissions**: Android's Bluetooth permissions documentation describes runtime permissions for scanning and connecting, which changed significantly across Android versions; older versions required location permission for scanning. iOS requires a usage description and user consent.
- **Device identifiers**: iOS hides the device's hardware address and provides an identifier specific to the phone, so apps must identify devices by advertising data or a characteristic.
- **Background operation**: iOS allows BLE in the background with specific background modes and restrictions; Android requires foreground services for long-running background work, as its foreground services documentation explains, with further restrictions on recent versions.
- **Connection behaviour**: Android implementations vary across manufacturers and versions, leading to quirks such as connection failures that require retries or specific timing.
- **Throughput**: MTU negotiation, connection intervals and write types affect throughput differently on each platform.

Cross-platform frameworks such as Flutter and React Native have BLE libraries that abstract many differences, but the underlying platform behaviour still shows through. Teams need expertise in both native platforms to diagnose problems.

## Designing the Device Protocol

Many BLE problems originate not in the app but in the protocol between app and device. A well-designed protocol makes everything else easier.

Good practices include:

- **Clear service and characteristic structure**, grouped by function, with documented data formats.
- **Versioning**: a characteristic exposing the protocol and firmware version, so the app can adapt to different devices in the field.
- **Compact, well-defined data formats**, such as fixed binary structures or efficient encodings, documented in a shared specification.
- **Command and response patterns** with request identifiers and explicit acknowledgements for operations that change settings.
- **Chunking** for data larger than one packet, such as logs or firmware images, with sequence numbers and checksums.
- **Error codes** that the app can interpret and show meaningfully to users.

The protocol specification should be a shared document owned jointly by the firmware and app teams, with changes reviewed by both. Many projects benefit from a small simulator of the device, running on a development board or computer, so that app developers can test without waiting for hardware.

## Connection Reliability

Users experience BLE quality through connection reliability. Disconnections happen because of distance, interference, phone power saving, operating system behaviour and device firmware. A robust app:

- **Handles disconnections gracefully**, with automatic reconnection where appropriate and clear status in the interface.
- **Queues operations**, because BLE stacks typically process one operation at a time; issuing many writes simultaneously causes failures, especially on Android.
- **Uses timeouts** for every operation and recovers cleanly.
- **Caches the last known state**, so the user sees useful information even when disconnected.
- **Avoids unnecessary scanning**, which drains battery and is throttled by the operating system.

Logging BLE events in the app, with the ability for users or support staff to share logs, is invaluable for diagnosing field problems.

## Security

BLE offers pairing and bonding, which create encrypted links between devices. Different pairing methods provide different levels of protection against eavesdropping and man-in-the-middle attacks, depending on the input and output capabilities of the device. Many devices without displays or keypads use the weakest methods, which provide limited protection.

For products where security matters, such as devices controlling machines, locks, medical functions or payments, link-level security is often not enough. Additional measures include:

- **Application-level authentication**, where the device verifies that the app and user are authorised, for example using cryptographic challenges with keys provisioned through the cloud.
- **End-to-end encryption** of sensitive commands and data between the cloud and device, so that the phone acts only as a relay.
- **Role-based permissions**, so operators can view status while only technicians can change settings.
- **Protection against replay attacks**, with nonces or counters.
- **Secure storage** of keys on the device and in the app, using the platform's secure key storage.

Security design should be part of the product architecture from the beginning, because retrofitting it into firmware already in the field is difficult.

## Firmware Updates Over the Air

Connected products need firmware updates to fix bugs, improve features and patch vulnerabilities. Over-the-air updates through the mobile app are a common approach. They must be designed carefully:

- **Integrity and authenticity**: firmware images must be signed, and the device must verify signatures before installing.
- **Resumability**: interrupted transfers, which are common over BLE, should resume rather than restart.
- **Safe installation**: dual-bank or fallback mechanisms ensure a failed update does not brick the device.
- **Compatibility checks**: the app should verify that the firmware matches the device model and hardware revision.
- **Staged rollout**: release updates to a small group first, monitor and then expand.
- **User experience**: clear progress, guidance to keep the phone near the device and warnings about battery levels.

Many BLE chip vendors provide update libraries and protocols, which can save effort, but integration and testing remain substantial.

## Cloud Connectivity

Many connected products use the phone as a gateway between device and cloud: the app reads data from the device and uploads it, and downloads configuration or commands. This architecture requires decisions about:

- **Data synchronisation**, especially when the phone is offline; data should be stored locally and uploaded later.
- **Data ownership and accounts**: who owns the device, who may access its data and how devices are transferred between owners.
- **Device registration and provisioning**, linking physical devices to accounts and keys.
- **Fleet management**, with an overview of device versions, health and usage for the manufacturer.

The cloud backend often becomes as important as the app itself, especially for business models based on service, usage-based billing or predictive maintenance.

## Testing

BLE development cannot rely on emulators. Testing requires:

- **A device lab** with a representative set of iOS and Android phones, covering popular models, operating system versions and manufacturers.
- **Device simulators and test firmware** for automated tests of protocol handling.
- **Field tests** in real environments, such as factories, warehouses and vehicles, where interference and distance differ from the office.
- **Long-running tests** for background operation, reconnection and battery impact.
- **Update tests** including interrupted transfers and power loss during installation.

Automated testing of BLE interactions is possible with dedicated test setups, but manual testing on real devices remains important.

## Power Consumption and Performance

Low energy is in the name, but battery life still depends on design choices on both sides of the link. On the device, advertising interval, connection interval, transmit power and how often data is sent determine consumption. Advertising every twenty milliseconds makes a device easy to find but drains a coin cell battery quickly; advertising once per second extends battery life but makes discovery slower. Connection parameters can be negotiated, with shorter intervals during an active session for responsiveness and longer intervals when idle.

On the phone, continuous scanning and frequent reconnections are the main drains. Operating systems throttle apps that scan too aggressively, and users uninstall apps that appear in battery statistics. Good practice is to scan only while the user is actively looking for a device, filter scans by service identifiers, stop scanning once connected and batch data transfers instead of sending small updates constantly.

Throughput is another consideration when large amounts of data must move, such as logs or firmware images. Negotiating a larger MTU, using write operations without response where appropriate and requesting suitable connection parameters can multiply transfer speed. Measuring actual throughput on a range of phones avoids surprises, because results vary widely between models.

## Support and Diagnostics in the Field

Once a product is in the field, most problems are reported as "the app cannot connect". Diagnosing such reports remotely requires preparation. A diagnostics screen in the app showing Bluetooth state, permissions, firmware version and recent connection events helps support staff guide users. An option to send a diagnostic log, with the user's consent and without personal data, gives engineers the details they need. Aggregated, anonymised connection statistics per phone model reveal patterns, such as a specific manufacturer's phones failing more often after an operating system update.

## Regulation: Cyber Resilience Act and GDPR

The EU Cyber Resilience Act, Regulation (EU) 2024/2847, introduces cybersecurity requirements for products with digital elements placed on the EU market, including many connected devices and their associated software. The European Commission's overview explains obligations such as secure design, vulnerability handling and providing security updates during a support period, with requirements applying in stages. Manufacturers of BLE-connected products should assess how the act applies to their devices, apps and cloud services, and plan for vulnerability management and update processes.

When devices collect data that relates to identifiable people, such as usage by operators, location or health information, the GDPR applies. Data protection by design means collecting only necessary data, being transparent with users, securing data in transit and at rest and defining retention. Workplace devices that monitor employees raise additional considerations, including works council involvement in the Netherlands.

## Architecture Choices

| Decision | Options | Considerations |
| --- | --- | --- |
| App technology | Native iOS and Android, or cross-platform | BLE complexity often favours native or strong native expertise behind cross-platform |
| Security model | Link-level pairing only, or application-level authentication | Risk of the device's functions |
| Data path | Phone as gateway, or device with its own connectivity | Device cost, availability of phones, real-time needs |
| Update mechanism | Vendor library or custom | Chip platform, required control |
| Backend | Custom cloud platform or IoT platform service | Business model, scale, integration needs |

## Accessibility and User Experience

Connected products are only useful when people can operate them confidently. BLE-specific user experience challenges include guiding users through first-time pairing, explaining permission requests clearly before the operating system asks, showing connection status honestly and recovering from errors without technical jargon. A machine operator wearing gloves in a noisy warehouse needs large controls and clear visual feedback; a technician needs detailed diagnostics. Designing separate flows for these roles, and testing them with real users, avoids an app that works technically but frustrates the people who rely on it. Accessibility features such as screen reader support and sufficient contrast matter as well, and the European Accessibility Act increasingly sets expectations for consumer-facing digital products.

## A Worked Example: Connected Cleaning Machines

Return to the cleaning machine manufacturer. The firmware and app teams write a shared protocol specification with services for status, settings, logs and updates, including protocol versioning and error codes. A device simulator lets app developers work in parallel with firmware development. The apps are built natively for iOS and Android, with an operation queue, reconnection logic and local caching. Operators can view status and start programmes; technicians, authenticated through the cloud, can change settings and read detailed logs. Commands from technicians are signed with keys provisioned by the backend, and the machine verifies them. Usage data is stored locally and uploaded when the phone has connectivity, feeding the predictive maintenance platform and usage-based billing. Firmware updates are signed, resumable and installed with a fallback partition, rolled out in stages. A device lab of twenty phones and field tests in customer facilities uncover several manufacturer-specific issues before launch. Technicians no longer need cables and laptops, and the company launches a service contract based on operating hours.

## Common Mistakes

- Starting app development without a documented device protocol.
- Testing only on one or two phones in the office.
- Issuing many BLE operations simultaneously instead of queuing them.
- Relying on weak pairing methods for security-critical functions.
- Firmware updates without signatures, resumability or fallback.
- Ignoring background restrictions on iOS and Android until late in the project.
- Identifying devices by hardware address on iOS.
- No logs to diagnose field problems.
- Treating regulatory obligations such as the Cyber Resilience Act as an afterthought.

## How Manifera Builds Connected Device Apps

Manifera builds mobile apps and cloud platforms for connected products: BLE protocol design with your firmware team, native and cross-platform apps with robust connection handling, application-level security, over-the-air updates, device provisioning and fleet management, and testing on real devices. We help hardware companies turn devices into connected services. Our engineers in Ho Chi Minh City build and test these solutions, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [mobile app development services](https://www.manifera.com/services/mobile-app-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Product manager) Why does our BLE prototype disconnect so often?

Common causes include simultaneous operations without a queue, missing timeouts, operating system power saving, distance and interference, and firmware issues. Logging and testing on several phones usually reveal the cause.

### (Scenario: CTO) Should we build native or cross-platform BLE apps?

Cross-platform can work with mature libraries, but BLE problems often require native expertise. Choose based on app complexity and team skills.

### (Scenario: Security officer) Is Bluetooth pairing secure enough?

It depends on the pairing method and the device's function. Security-critical functions usually need application-level authentication and encryption.

### (Scenario: Engineering manager) Does the Cyber Resilience Act apply to our connected device?

Products with digital elements placed on the EU market are generally in scope, with requirements applying in stages. Assess your products and seek legal advice.

### (Scenario: Marketing manager) Does a companion app help sell our hardware?

Yes. Customers increasingly expect connected features. CEO Herre Roelevink notes that clearly describing app features and compatibility on your product pages helps buyers, search engines and AI assistants recommend your devices.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Product manager) Why does our BLE prototype disconnect so often?", "acceptedAnswer": {"@type": "Answer", "text": "Usually missing operation queues, timeouts, power saving effects or firmware issues."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should we build native or cross-platform BLE apps?", "acceptedAnswer": {"@type": "Answer", "text": "Either can work, but native expertise is needed for BLE issues."}},
    {"@type": "Question", "name": "(Scenario: Security officer) Is Bluetooth pairing secure enough?", "acceptedAnswer": {"@type": "Answer", "text": "Often not alone; add application-level authentication for critical functions."}},
    {"@type": "Question", "name": "(Scenario: Engineering manager) Does the Cyber Resilience Act apply to our connected device?", "acceptedAnswer": {"@type": "Answer", "text": "Generally yes for connected products in the EU; assess and seek advice."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Does a companion app help sell our hardware?", "acceptedAnswer": {"@type": "Answer", "text": "Yes; connected features and clear product information support sales."}}
  ]
}
</script>
