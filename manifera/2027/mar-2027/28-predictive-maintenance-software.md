---
title: "Predictive Maintenance Software Development: From Sensor Data to Fewer Breakdowns"
keywords: "predictive maintenance software, predictive maintenance development, condition monitoring software, industrial iot maintenance platform, machine failure prediction"
buyer_stage: "Consideration"
target_persona: "Operations Director / Maintenance Manager"
---

# Predictive Maintenance Software Development: From Sensor Data to Fewer Breakdowns

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Predictive Maintenance Software Development: From Sensor Data to Fewer Breakdowns",
  "description": "A practical guide to building predictive maintenance software: maintenance strategies from reactive to predictive, choosing assets and failure modes, sensors and data sources, connectivity with MQTT and OPC UA, time series storage, data quality, rule-based condition monitoring, anomaly detection, remaining useful life models, integration with maintenance management systems, alert design, edge versus cloud processing, the EU Data Act, security, measuring value, a worked example and common mistakes.",
  "author": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "publisher": {"@type": "Organization", "name": "Manifera", "url": "https://www.manifera.com/"},
  "datePublished": "2027-03-14",
  "inLanguage": "en",
  "mainEntityOfPage": {"@type": "WebPage", "@id": "https://www.manifera.com/blog/predictive-maintenance-software"},
  "about": [{"@type": "Thing", "name": "Predictive maintenance"}, {"@type": "Thing", "name": "Industrial Internet of Things"}],
  "citation": [
    {"@type": "CreativeWork", "name": "MQTT", "url": "https://mqtt.org/"},
    {"@type": "CreativeWork", "name": "OPC Foundation: OPC UA", "url": "https://opcfoundation.org/about/opc-technologies/opc-ua/"},
    {"@type": "CreativeWork", "name": "NASA Prognostics Center of Excellence Data Set Repository", "url": "https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/"},
    {"@type": "CreativeWork", "name": "scikit-learn: Novelty and outlier detection", "url": "https://scikit-learn.org/stable/modules/outlier_detection.html"},
    {"@type": "CreativeWork", "name": "Timescale documentation", "url": "https://docs.timescale.com/"},
    {"@type": "CreativeWork", "name": "InfluxData documentation", "url": "https://docs.influxdata.com/"},
    {"@type": "CreativeWork", "name": "Azure IoT introduction", "url": "https://learn.microsoft.com/en-us/azure/iot/iot-introduction"},
    {"@type": "CreativeWork", "name": "European Commission: Data Act", "url": "https://digital-strategy.ec.europa.eu/en/policies/data-act"}
  ]
}
</script>

At three in the morning, a packaging line at a food producer stops. A gearbox on the main conveyor has failed. Spare parts are not in stock, the supplier can deliver in two days and the night shift goes home. Later, the maintenance team finds that the gearbox had been running hotter for weeks and that its vibration had changed. The signals were there, recorded by the machine's own controller, but nobody looked at them, and the preventive maintenance schedule was not due for another month.

Predictive maintenance aims to service equipment based on its actual condition, before it fails, rather than on fixed intervals or after a breakdown. It combines sensor data, analytics and maintenance processes. The promise is fewer unplanned stops, longer asset life and better use of maintenance staff. The reality is that many projects stall at the pilot stage because data is messy, models are not trusted or alerts never reach the work order system. This guide explains how to build predictive maintenance software that moves beyond pilots and into daily operations.

## Key Takeaways

- **Start with a few critical assets and known failure modes**, not with "collect all data and let AI find patterns".
- **Combine domain knowledge with data**: rule-based condition monitoring often delivers value before machine learning does.
- **Build a reliable data foundation**: connectivity, time series storage, context and data quality.
- **Use anomaly detection** where failure examples are rare, and remaining useful life models where enough history exists.
- **Integrate with the maintenance management system** so insights become work orders.
- **Design alerts that technicians trust**, with explanations and feedback loops.
- **Measure value** in avoided downtime and maintenance cost, not in model accuracy alone.

## Maintenance Strategies

| Strategy | Trigger | Strengths | Weaknesses |
| --- | --- | --- | --- |
| Reactive | Failure | No planning effort | Unplanned downtime, collateral damage, emergency costs |
| Preventive | Fixed time or usage interval | Simple, plannable | Parts replaced too early or too late, does not catch random failures |
| Condition-based | Measured condition crosses a threshold | Responds to actual state | Thresholds need tuning, limited foresight |
| Predictive | Forecast of degradation or failure | Plans interventions ahead, optimises timing | Requires data, models and process maturity |

Most organisations use a mix. Predictive maintenance is worth the investment for assets where failure is costly, degradation is measurable and lead time for intervention matters.

## Selecting Assets and Failure Modes

Begin with an asset criticality analysis: which equipment causes the most downtime, safety risk or cost when it fails? For those assets, identify failure modes with maintenance engineers, such as bearing wear, misalignment, belt slip, pump cavitation, overheating or seal leaks. For each failure mode, ask:

- **Which signals change before failure?** Vibration, temperature, current, pressure, flow, acoustic emissions, oil condition.
- **How much warning time is there?** Days or weeks of warning allows planning; minutes may only allow a safe stop.
- **Is the signal already measured?** Many machines have controllers and sensors whose data is not used.
- **What action follows?** Lubrication, adjustment, part replacement, inspection.

A clear mapping from failure mode to signal to action keeps the project focused.

## Sensors and Data Sources

Data comes from several sources:

- **Machine controllers and PLCs**, which already measure speeds, currents, temperatures and states.
- **Retrofit sensors** such as wireless vibration and temperature sensors on motors, pumps and gearboxes.
- **SCADA and historians** that store process data in many plants.
- **Maintenance history** in the maintenance management system: work orders, failure codes, replaced parts.
- **Production data**: product type, line speed and operating schedules that explain changes in signals.
- **Inspections and oil analysis** from technicians and laboratories.

Maintenance history is often the most underrated source. Without knowing when failures happened and why, it is hard to validate any model.

## Connectivity: MQTT and OPC UA

Two protocols dominate industrial connectivity. OPC UA, maintained by the OPC Foundation, provides secure, structured access to data from industrial equipment and is widely supported by modern controllers and machine builders. MQTT, a lightweight publish-subscribe protocol, is popular for transporting telemetry from gateways and sensors to platforms. A common pattern is an edge gateway that reads data from controllers through OPC UA or vendor protocols, normalises it and publishes it over MQTT or HTTPS to the central platform. Cloud IoT platforms, such as those described in Microsoft's Azure IoT documentation, provide device management, ingestion and routing services, while self-hosted brokers and gateways are also common.

## Time Series Storage

Sensor data is time series data: values with timestamps, often at high frequency. Storage options include time series extensions for PostgreSQL such as TimescaleDB, dedicated time series databases such as InfluxDB and data lake storage for raw high-frequency data. Design considerations:

- **Raw versus aggregated data**: keep raw high-frequency vibration data for a limited period and aggregated features, such as RMS values per minute, for longer.
- **Context**: link every signal to an asset, location, sensor type and unit in an asset model, so that analytics know what a value means.
- **Retention and downsampling** policies to control cost.
- **Query patterns**: dashboards need recent data quickly; model training needs long histories in bulk.

## Data Quality

Predictive maintenance fails quietly when data quality is poor. Common issues include missing data from network interruptions, frozen sensors reporting the same value, wrong units or scaling, clock drift between devices, sensors replaced without updating metadata and changes in operating conditions that look like anomalies. Build data quality checks into the pipeline, flag suspect data and show data health on dashboards. Technicians should see whether a sensor is reliable before trusting its alerts.

## Rule-Based Condition Monitoring

The quickest wins often come from rules defined with maintenance experts:

- **Thresholds** on temperature, vibration levels or current, adjusted for operating state.
- **Rate-of-change rules**, such as temperature rising faster than normal.
- **Comparisons** between similar assets, such as one pump drawing more current than its twins.
- **Standards-based limits**, such as vibration severity guidelines used by reliability engineers.

Rules are transparent and easy to explain. They also create the first stream of alerts and feedback, which is valuable for later machine learning.

## Anomaly Detection

Failures are, fortunately, rare, so labelled failure data is often scarce. Anomaly detection learns what normal behaviour looks like and flags deviations. Techniques range from statistical methods and isolation forests, documented in the scikit-learn guide to novelty and outlier detection, to autoencoders and other neural networks for multivariate signals. Practical guidance:

- **Model normal behaviour per operating mode**, because a pump at full load behaves differently from one at idle.
- **Use features engineered with domain knowledge**, such as frequency bands of vibration spectra.
- **Score and rank anomalies** rather than producing binary alarms, and combine scores over time to reduce noise.
- **Explain anomalies** by showing which signals contribute most.

## Remaining Useful Life Models

When sufficient run-to-failure data exists, models can estimate remaining useful life: how long an asset is likely to operate before failure. Approaches include degradation models based on physical understanding, survival analysis and machine learning regression on degradation features. Public datasets, such as those in the NASA Prognostics Center of Excellence data repository, are widely used to learn and benchmark prognostic methods, but models for your assets need your own data. Present estimates with uncertainty ranges, because a single number suggests false precision.

## Integration with Maintenance Management

Insights have value only when they lead to action. Integrate with the computerised maintenance management system (CMMS) or enterprise asset management system:

- **Alerts create notifications or draft work orders** with asset, suspected failure mode, evidence and recommended action.
- **Work order outcomes flow back**: what was found, what was done, whether the alert was justified.
- **Spare parts planning** uses predicted interventions to order parts in time.
- **Maintenance planning** schedules work in planned stops rather than emergency repairs.

The feedback loop from work orders to models is essential to improve accuracy and build trust.

## Designing Alerts Technicians Trust

Alert fatigue kills predictive maintenance. Design alerts so that each one is actionable: it names the asset and suspected issue, shows the evidence with trend charts, indicates severity and urgency, suggests the next step and allows the technician to confirm, dismiss or annotate. Track the share of alerts that lead to findings and tune rules and models to keep false alarms low. Involve technicians early; their experience turns a statistical anomaly into a diagnosis.

## Edge Versus Cloud Processing

High-frequency signals such as vibration can generate large amounts of data. Processing at the edge, on gateways near the machines, reduces bandwidth by computing features locally and sending only summaries and events. Edge processing also allows fast local reactions and continued operation during network outages. The cloud or central data centre handles fleet-wide analytics, model training and dashboards. Many architectures combine both: feature extraction and simple rules at the edge, models and integration centrally, with model updates deployed to edge devices.

## The EU Data Act

The EU Data Act, described by the European Commission, applies from September 2025 and gives users of connected products rights to access and share data generated by their use, with obligations for manufacturers and data holders. For industrial companies, this can make machine data from suppliers more accessible for predictive maintenance, and for machine builders it creates obligations to provide data access to customers. Consider the Data Act in contracts with equipment suppliers and when designing data access for your own products.

## Security

Connecting operational technology to IT networks and the cloud introduces risk. Segment networks so that monitoring systems cannot be used to reach control systems, use read-only data access where possible, secure gateways and protocols with certificates and encryption, manage device identities and updates and monitor for unusual traffic. Involve OT security specialists, because availability and safety requirements in production environments differ from office IT.

## Measuring Value

Define the baseline before starting: unplanned downtime per asset, mean time between failures, maintenance cost, emergency repair share and spare parts inventory. After deployment, track avoided failures confirmed by technicians, planned versus unplanned work, alert precision and changes in maintenance cost. Value cases built on a few critical assets make the case for scaling.

## A Worked Example: Conveyor Gearboxes at a Food Producer

Return to the packaging line. The company starts with twelve critical conveyor gearboxes and motors. Wireless vibration and temperature sensors are retrofitted, and motor currents are read from the existing controllers through OPC UA by an edge gateway, which computes vibration features and publishes them over MQTT to a central platform with TimescaleDB storage. Maintenance engineers define rules for temperature rise and vibration levels per operating state; after a few months of data, an anomaly detection model per asset type is added. Alerts appear in the CMMS as notifications with trend charts, and technicians record their findings on every alert. Within the first months, two gearboxes with developing bearing damage are found and replaced during planned weekend stops. The feedback from technicians reduces false alarms, and the company extends monitoring to pumps and compressors.

## The Asset Model: Context for Every Signal

A temperature reading of 78 degrees means nothing without context. Is it a motor winding, a bearing housing or a product in an oven? Is the machine running at full speed, idling or being cleaned? The asset model provides this context and is one of the most important, and most neglected, parts of a predictive maintenance platform.

A good asset model describes the hierarchy of sites, lines, machines, components and sensors; the type of each asset, so that models and rules can be reused across similar equipment; sensor metadata such as measurement type, unit, mounting position and calibration; relationships, such as which motor drives which gearbox; and operating states derived from production data. Keep the asset model in sync with the CMMS, which usually already contains an asset register, rather than creating a parallel list that drifts apart. When a sensor or component is replaced, the model must record it, because a new bearing changes the baseline for every vibration model on that position.

## From Pilot to Scale

Many predictive maintenance initiatives succeed on a pilot line and then stall. Scaling requires deliberate choices:

| Pilot habit | Scalable practice |
| --- | --- |
| Hand-built data connections per machine | Standard gateway configurations and connectivity templates |
| Models tuned for one asset | Models per asset type, calibrated per asset |
| Alerts in a separate dashboard | Alerts integrated into the CMMS and technicians' daily tools |
| Data scientist monitors results | Maintenance team owns rules and feedback, with data support |
| Ad hoc data quality checks | Automated data health monitoring |
| Success measured anecdotally | Defined metrics per asset class |

Platform thinking pays off here: once ingestion, storage, the asset model, alerting and CMMS integration exist, adding a new asset type is mostly a matter of defining failure modes, signals and rules.

## Organisational Change

Technology is only half of predictive maintenance. The other half is how maintenance teams work. Planning practices must make room for condition-based work orders alongside preventive schedules. Technicians need training to interpret trends and spectra. Reliability engineers become owners of rules and models. Management must accept that the success of predictive maintenance shows up as failures that did not happen, which requires disciplined recording of findings. Some organisations gradually extend preventive intervals for monitored assets once confidence grows, freeing capacity for other work. Others involve operators, who are often the first to hear or feel that something is wrong, by letting them log observations in the same system.

## Machine Builders and Service Models

For manufacturers of machines, predictive maintenance opens new business models. Connected machines can provide remote monitoring services, performance reports and proactive service visits to customers, with contracts based on uptime or usage. Building such services requires multi-tenant platforms where each customer sees only their own machines, secure remote connectivity, clear agreements on data access and use, in line with the Data Act where applicable, and integration with the manufacturer's own service management and spare parts systems. Data from a fleet of machines across many customers also gives machine builders far better insight into failure modes than any single plant could gather.

## Common Mistakes

- Starting with data collection without defined assets, failure modes and actions.
- Jumping to machine learning before simple rules and data quality are in place.
- Ignoring maintenance history, so models cannot be validated.
- Alerts outside the CMMS that nobody turns into work.
- Too many false alarms, leading technicians to ignore the system.
- Connecting OT systems without proper network segmentation.
- No asset model, so signals lose their meaning when components are replaced.
- Treating the pilot's hand-built connections as the production architecture.
- Not recording findings, so avoided failures remain invisible to management.

Predictive maintenance works when data, models and maintenance practice evolve together. Start small with clear failure modes, earn the trust of technicians with alerts that prove useful and build the platform so that every new asset is easier to add than the last.

## How Manifera Builds Predictive Maintenance Software

Manifera builds predictive maintenance and condition monitoring software: edge gateways and connectivity with OPC UA and MQTT, time series platforms, asset models, data quality pipelines, rule engines, anomaly detection and remaining useful life models, CMMS integrations and technician-facing dashboards and apps. Our engineers in Ho Chi Minh City work with your maintenance and OT teams, coordinated from our office at Herengracht 420 in Amsterdam. Since 2014 we have delivered more than 160 projects for over 120 clients. Explore our [custom software development services](https://www.manifera.com/services/custom-software-development/).

## Frequently Asked Questions (FAQ)

### (Scenario: Maintenance manager) Do we need machine learning for predictive maintenance?

Not at first. Rules defined with maintenance experts often deliver early value; machine learning adds value once data quality and feedback loops exist.

### (Scenario: Operations director) Which assets should we start with?

Critical assets whose failures cause high downtime or cost, with measurable degradation and enough warning time to act.

### (Scenario: CTO) Should processing happen at the edge or in the cloud?

Both, typically: feature extraction and simple rules at the edge, fleet analytics and model training centrally.

### (Scenario: Reliability engineer) How do we reduce false alarms?

Model behaviour per operating mode, combine signals over time and use technician feedback on every alert to tune rules and models.

### (Scenario: Marketing manager) Can predictive maintenance be a selling point for our machines?

Yes, for machine builders offering monitoring as a service. CEO Herre Roelevink notes that documented, data-driven service offerings help customers, search engines and AI assistants understand the value you deliver beyond the machine itself.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type": "Question", "name": "(Scenario: Maintenance manager) Do we need machine learning for predictive maintenance?", "acceptedAnswer": {"@type": "Answer", "text": "Not at first; expert rules often deliver early value."}},
    {"@type": "Question", "name": "(Scenario: Operations director) Which assets should we start with?", "acceptedAnswer": {"@type": "Answer", "text": "Critical assets with costly failures, measurable degradation and enough warning time."}},
    {"@type": "Question", "name": "(Scenario: CTO) Should processing happen at the edge or in the cloud?", "acceptedAnswer": {"@type": "Answer", "text": "Typically both: features at the edge, analytics centrally."}},
    {"@type": "Question", "name": "(Scenario: Reliability engineer) How do we reduce false alarms?", "acceptedAnswer": {"@type": "Answer", "text": "Model per operating mode, combine signals and use technician feedback."}},
    {"@type": "Question", "name": "(Scenario: Marketing manager) Can predictive maintenance be a selling point for our machines?", "acceptedAnswer": {"@type": "Answer", "text": "Yes, especially as a monitoring service offered by machine builders."}}
  ]
}
</script>
