---
title: "IoT Software Development: Device Fleets, OTA Updates and Cloud Backends"
keywords: "iot software development, iot platform development, ota firmware updates, iot device management, iot cloud backend"
buyer_stage: "Consideration"
target_persona: "CTO / Product Manager of a hardware company"
---

# IoT Software Development: Device Fleets, OTA Updates and Cloud Backends

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "IoT Software Development: Device Fleets, OTA Updates and Cloud Backends",
  "description": "A guide to IoT software development for European manufacturers and service companies: the layers of an IoT solution, device software and connectivity, protocols such as MQTT, device identity and provisioning, fleet management, over-the-air updates, the cloud backend and data pipelines, user applications, security by design, the Cyber Resilience Act, the Radio Equipment Directive and the Data Act, testing, operations, costs and a delivery roadmap.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-01-21",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/iot-software-development"},
  "citation": [
    {"@type": "CreativeWork", "name": "MQTT: The Standard for IoT Messaging", "url": "https://mqtt.org/"},
    {"@type": "CreativeWork", "name": "European Commission: Cyber Resilience Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act"},
    {"@type": "CreativeWork", "name": "European Commission: Data Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/data-act"},
    {"@type": "CreativeWork", "name": "ETSI: Consumer IoT security, EN 303 645", "url": "https://www.etsi.org/technologies/consumer-iot-security"}
  ]
}
</script>

Connected products are now common in almost every industry: heat pumps and charging stations, industrial sensors, smart meters, cold-chain trackers, agricultural equipment, medical devices and building systems. The hardware gets the attention, but the software decides whether the product succeeds: firmware that runs reliably for years, connectivity that survives poor networks, updates that can be delivered safely to thousands of devices and a cloud platform that turns data into value for customers and service teams.

IoT software development spans embedded engineering, networking, cloud architecture, data processing and user applications, and in Europe it increasingly involves regulation as well. This guide explains the layers of an IoT solution, the critical design decisions and the regulatory context for products sold in the EU.

## Key Takeaways

- **An IoT solution has several layers**: device software, connectivity, cloud backend, data pipelines and user applications.
- **Device identity, secure provisioning and over-the-air updates** are foundations, not features to add later.
- **MQTT is a common protocol** for device-to-cloud messaging, but the choice depends on device constraints and networks.
- **Fleet management** must handle thousands of devices with different versions, states and connectivity.
- **Security by design is now a legal requirement** under the Cyber Resilience Act and the Radio Equipment Directive's cybersecurity rules.
- **The Data Act gives users rights to data** from connected products placed on the market after 12 September 2026.
- **Plan operations and lifecycle costs** for the full product lifetime.

## The Layers of an IoT Solution

| Layer | Responsibilities |
| --- | --- |
| Device hardware and firmware | Sensors, actuators, local logic, power management, secure boot |
| Edge or gateway software | Aggregation, protocol translation, local processing, buffering |
| Connectivity | Wi-Fi, cellular such as LTE-M and NB-IoT, LoRaWAN, Ethernet, Bluetooth |
| Device management | Identity, provisioning, configuration, monitoring, OTA updates |
| Cloud backend | Message ingestion, device state, business logic, APIs, storage |
| Data platform | Time series storage, analytics, machine learning, reporting |
| Applications | Customer apps, service portals, dashboards, integrations with ERP and CRM |

Each layer is a discipline in itself. A successful project aligns them early, because decisions in one layer constrain others: for example, battery-powered devices on narrowband networks cannot send data every second, which shapes the backend and application design.

## Device Software

Device firmware runs on microcontrollers or embedded Linux systems, often with strict limits on memory, power and processing. Key considerations:

- **Operating system choice**: bare metal, real-time operating systems such as Zephyr or FreeRTOS, or embedded Linux for more capable devices.
- **Reliability**: watchdogs, safe handling of power loss, robust error recovery.
- **Power management** for battery devices, balancing measurement frequency, connectivity and lifetime.
- **Local buffering** of data when connectivity is lost.
- **Secure boot and firmware signing**, so only authentic firmware runs.
- **Configuration** that can be changed remotely without new firmware.

Firmware quality matters more than in many other software, because a bug can require a site visit or, in the worst case, a product recall.

## Connectivity and Protocols

Connectivity choices depend on range, power, bandwidth, cost and deployment environment. Common protocols for device-to-cloud communication include:

- **MQTT**: a lightweight publish-subscribe protocol standardised by OASIS, widely supported by cloud IoT services and suitable for constrained devices and unreliable networks.
- **HTTPS**: simple and universal, suitable for devices that connect occasionally and have enough resources.
- **CoAP and LwM2M**: designed for very constrained devices and device management.
- **LoRaWAN**: a low-power wide-area network technology with its own network servers and data flows.

Design for intermittent connectivity: devices should buffer data, retry with backoff and synchronise state when reconnecting. The cloud should handle late and out-of-order data gracefully.

## Device Identity and Provisioning

Every device needs a unique, trustworthy identity:

- **Unique credentials per device**, such as X.509 certificates or keys stored in secure hardware elements, never shared default passwords.
- **Secure provisioning** during manufacturing or first use, registering the device with the cloud platform.
- **Ownership transfer** when a device is sold, installed or reassigned to a customer.
- **Revocation** when a device is decommissioned or compromised.

The ETSI EN 303 645 standard for consumer IoT security includes requirements such as no universal default passwords, which reflects common attack patterns. Plan the provisioning process together with manufacturing, because it affects production lines and logistics.

## Fleet Management

As fleets grow from tens to thousands of devices, manual management becomes impossible. A device management capability should provide:

- **Inventory**: device identities, models, hardware revisions, firmware versions, locations and owners.
- **State and health**: last contact, battery, signal strength, errors.
- **Configuration management**: pushing settings to individual devices or groups.
- **Grouping and targeting**: by customer, region, model or firmware version.
- **Remote diagnostics**: logs, commands and tests.
- **Alerting** for offline devices or abnormal behaviour.

Cloud IoT services offer building blocks for these functions, and dedicated device management platforms exist. Choose based on device types, scale and integration needs.

## Over-the-Air Updates

OTA updates are essential: they fix bugs and vulnerabilities, add features and extend product life. They are also risky, because a failed update can disable devices remotely. A robust OTA design includes:

- **Signed firmware images** verified by the device before installation.
- **A/B partitions or fallback mechanisms**, so devices can roll back if a new version fails to start.
- **Staged rollouts**: test devices first, then a small percentage of the fleet, then gradual expansion while monitoring.
- **Delta updates** for constrained networks, sending only changes.
- **Resumable downloads** for unreliable connections.
- **Update scheduling** to avoid disrupting device operation, for example outside working hours.
- **Version tracking** so you always know which devices run which version.

Under the Cyber Resilience Act, manufacturers must provide security updates throughout the support period, which makes reliable OTA a regulatory necessity as well as an operational one.

## The Cloud Backend

The backend receives device messages, maintains device state and implements business logic:

- **Ingestion** through an IoT hub or MQTT broker, scaling to the expected message rate.
- **Device twins or shadows**, representing reported and desired state of each device.
- **Rules and processing**, such as alarms when thresholds are exceeded.
- **APIs** for applications and integrations.
- **Multi-tenancy** when devices belong to different customers.
- **Storage** in time series databases for telemetry and relational databases for business data.

Cloud providers offer managed IoT services, and open-source brokers and platforms can be self-hosted. For European customers, choose EU regions and consider data sovereignty requirements.

## Data Pipelines and Analytics

The value of IoT often lies in data: usage patterns, predictive maintenance, energy optimisation or service planning. Design pipelines that:

- **Clean and validate** incoming data, handling gaps, duplicates and sensor errors.
- **Store raw and processed data** with appropriate retention.
- **Aggregate** for dashboards and reports.
- **Feed analytics and machine learning**, for example for anomaly detection.
- **Expose data** to customers through apps, portals or exports.

Data quality starts at the device: calibration, timestamps and units must be consistent.

## User Applications

Different users need different applications:

- **End customers**: mobile or web apps to view status, receive alerts and control devices.
- **Installers**: commissioning apps to provision and configure devices on site, often via Bluetooth.
- **Service teams**: portals for fleet monitoring, diagnostics and remote support.
- **Business systems**: integrations with ERP, CRM and field service management for orders, warranty and service tickets.

Commissioning is often underestimated; a smooth installer experience reduces support calls and failed installations.

## Security by Design

IoT devices are attractive targets: they are numerous, often long-lived and sometimes physically accessible. Security measures across layers include:

- **Secure boot, signed firmware and protected keys** on devices.
- **Encrypted communication** with mutual authentication.
- **Minimal attack surface**: disable unused services and ports.
- **Least privilege** in cloud permissions for devices and applications.
- **Vulnerability management**: SBOMs, monitoring of components and a process for coordinated vulnerability disclosure.
- **Logging and anomaly detection** to identify compromised devices.

## The Regulatory Landscape in the EU

Several EU rules affect connected products:

- **Radio Equipment Directive cybersecurity requirements**: a delegated act requiring cybersecurity, data protection and fraud protection measures for many internet-connected radio devices applies from 1 August 2025, supported by harmonised standards in the EN 18031 series.
- **Cyber Resilience Act**: applies to products with digital elements. Reporting obligations for actively exploited vulnerabilities and severe incidents apply from 11 September 2026, and the full requirements, including security by design, vulnerability handling and security updates, apply from 11 December 2027.
- **Data Act**: products placed on the market after 12 September 2026 must be designed so that users can access the data generated by their use, and users can share it with third parties. This affects data architecture, APIs and contracts.
- **GDPR**: device data linked to people, such as usage patterns in homes, is personal data.
- **Sector rules**: for example, medical device regulation for health devices.

Address these requirements in the architecture phase, because retrofitting data access or update mechanisms is costly.

## Testing IoT Systems

Testing must cover hardware, firmware, connectivity and cloud:

- **Unit and integration tests** for firmware and backend services.
- **Hardware-in-the-loop testing** with real devices in automated test rigs.
- **Network simulation**: poor signal, packet loss, intermittent connectivity.
- **Scale testing** of the backend with simulated device fleets.
- **OTA testing**, including failure and rollback scenarios.
- **Security testing**, including penetration tests of devices and cloud interfaces.
- **Field pilots** before mass rollout.

## Operations Over the Product Lifetime

Connected products may operate for ten years or more. Plan for:

- **Monitoring and incident response** for devices and cloud.
- **Regular security updates** during the support period.
- **Cloud cost management**, since message volumes and storage grow with the fleet.
- **Technology changes**, such as network sunsets of older cellular technologies.
- **End of life**: what happens to devices and data when support ends.

## Edge Processing

Not all data needs to travel to the cloud. Edge processing on gateways or capable devices can filter noise, aggregate readings, detect events locally and keep critical functions running when connectivity fails. A factory gateway might compute machine states from raw signals and send only state changes and hourly summaries, reducing data volume and cloud costs while improving response times for local alarms. Edge logic needs the same engineering discipline as cloud code: version control, testing, remote updates and monitoring. Decide deliberately which logic runs where, based on latency requirements, connectivity, cost and the need for central oversight.

## Integrating IoT With Business Processes

Connected products create value when device data triggers business actions: a service ticket when a fault is detected, a replacement order when consumables run low, a warranty check when a part fails or an invoice line for usage-based pricing. These flows require integration with ERP, CRM and field service systems, with clear rules about which events create which actions and who confirms them. Start with one or two high-value flows, such as automatic fault tickets with diagnostic data attached, and measure their effect on service costs and response times.

## Costs

IoT costs include hardware engineering, firmware, cloud development, applications, certification, connectivity fees, cloud running costs and long-term maintenance. A business case should include recurring costs per device per year, such as connectivity, cloud usage and support, and compare them with revenue models such as service contracts, subscriptions or reduced service visits.

## A Delivery Roadmap

1. **Discovery**: use cases, device constraints, connectivity, users and regulation.
2. **Architecture**: layers, protocols, identity, OTA, data flows and compliance.
3. **Prototype**: a small set of devices connected end to end with basic applications.
4. **Pilot**: field deployment with real users, monitoring and OTA tested.
5. **Industrialisation**: manufacturing provisioning, scale testing, certification and support processes.
6. **Rollout and operations**: staged deployment, monitoring and continuous improvement.

## Common Mistakes

- Treating OTA updates as a later feature.
- Shared default credentials across devices.
- Designing cloud systems that assume constant connectivity.
- Ignoring installer and service workflows.
- Underestimating long-term cloud and connectivity costs.
- Discovering CRA and Data Act requirements after the design is fixed.

## How Manifera Supports IoT Software Development

Manifera builds the cloud backends, device management, data pipelines and user applications that turn connected hardware into complete products. Since 2014 we have delivered more than 160 projects for over 120 clients, and we work with hardware and firmware partners to align device and cloud design. We implement secure provisioning, OTA workflows, multi-tenant backends in EU regions, mobile commissioning apps and integrations with ERP and service systems, with CRA and Data Act requirements in mind. Our team at Herengracht 420 in Amsterdam coordinates projects delivered by our development centre in Ho Chi Minh City. See our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Hardware manufacturer adding connectivity) Where should we start with IoT software?

Start with use cases and device constraints, then design identity, OTA and data flows end to end before building, and validate with a small prototype fleet.

### (Scenario: CTO planning updates) Why are OTA updates so important?

They fix bugs and vulnerabilities and add features without site visits. Under the Cyber Resilience Act, security updates during the support period are mandatory.

### (Scenario: Product manager reviewing regulation) How does the Data Act affect our product?

Products placed on the market after 12 September 2026 must allow users to access data generated by their use and share it with third parties, which affects APIs and contracts.

### (Scenario: Operations director estimating costs) What recurring costs should we expect per device?

Connectivity fees, cloud processing and storage, support and maintenance. Calculate them per device per year and include them in pricing.

### (Scenario: Marketing manager focused on AI visibility) How can we communicate our connected product online?

Publish clear information about features, security practices and update policies. CEO Herre Roelevink advises transparent update and data access policies, which build trust and help search engines and AI answer engines describe the product correctly.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Hardware manufacturer adding connectivity) Where should we start with IoT software?", "acceptedAnswer": {"@type": "Answer", "text": "With use cases and constraints, designing identity, OTA and data flows end to end."}},
    {"@type": "Question", "name": "(Scenario: CTO planning updates) Why are OTA updates so important?", "acceptedAnswer": {"@type": "Answer", "text": "They fix issues remotely and are required for security updates under the CRA."}},
    {"@type": "Question", "name": "(Scenario: Product manager reviewing regulation) How does the Data Act affect our product?", "acceptedAnswer": {"@type": "Answer", "text": "Users must be able to access and share data from products placed on the market after 12 September 2026."}},
    {"@type": "Question", "name": "(Scenario: Operations director estimating costs) What recurring costs should we expect per device?", "acceptedAnswer": {"@type": "Answer", "text": "Connectivity, cloud usage, support and maintenance per device per year."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager focused on AI visibility) How can we communicate our connected product online?", "acceptedAnswer": {"@type": "Answer", "text": "Publish clear feature, security and update policies."}}
  ]
}
</script>
